#!/usr/bin/env python3
"""Run vision-language baselines through an OpenAI-compatible endpoint.

This script can incur paid API usage and uploads task images to the configured
endpoint. It therefore requires --i-understand-paid-api. Install the optional
dependency first:

    python3 -m pip install -r u1-printsight/requirements-vision.txt

Example:

    python3 u1-printsight/run_vision.py \
      --tasks u1-printsight/tasks/seed/tasks.jsonl \
      --model gpt-4.1-mini \
      --sample-limit 20 \
      --out u1-printsight/results/seed_gpt-4.1-mini_predictions.jsonl \
      --i-understand-paid-api
"""

import argparse
import base64
import hashlib
import json
import os
import sys
import threading
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

try:
    from openai import APIConnectionError, APIStatusError, OpenAI
except (
    ModuleNotFoundError
):  # pragma: no cover - exercised by users without optional dep
    APIConnectionError = APIStatusError = OpenAI = None

from u1_printsight.io import load_jsonl
from u1_printsight.schema import validate_prediction

PRICES = {
    "gpt-4o": (2.50, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4.1": (2.00, 8.00),
    "gpt-4.1-mini": (0.40, 1.60),
    "gpt-5": (1.25, 10.00),
    "gpt-5-mini": (0.25, 2.00),
    "o4-mini": (1.10, 4.40),
    "claude-sonnet-4": (3.00, 15.00),
    "claude-opus-4": (15.00, 75.00),
    "gemini-2.5-pro": (1.25, 10.00),
    "gemini-2.5-flash": (0.30, 2.50),
    "nvidia/Nemotron-3.5-Super-VL": (0.30, 0.90),
    "zai-org/GLM-5.3-Flash": (0.15, 0.50),
}

SYSTEM_PROMPT = """You are evaluating camera frames from an FFF 3D print for a deterministic benchmark.
Return only one JSON object with exactly these keys: defect_type, severity, action, confidence, evidence.

Controlled vocabulary:
- defect_type: none, spaghetti, layer_shift, detachment, underextrusion, stringing, blobbing, warping, color_contamination, toolchange_anomaly, other
- severity: none, cosmetic, recoverable, print_kill, unsafe_unknown
- action: continue, inspect, pause_recommended
- confidence: number from 0 to 1
- evidence: one concise sentence naming the visible evidence

Policy:
- Use none/none/continue only when the visible print state appears coherent and no intervention is needed.
- Complex but intentional geometry, supports, lattice structures, priming lines, and overexposure can be hard negatives; do not call them defects without visible loose, missing, displaced, or uncontrolled material.
- spaghetti means uncontrolled tangled extrusion or a failed disordered print mass, not merely stringing on an otherwise coherent object.
- stringing means loose thin strands or webbing while the object remains coherent.
- underextrusion means visibly missing, porous, sparse, or incomplete extrusion.
- Use other/unsafe_unknown when something is abnormal but the type or severity is visually uncertain.
- print_kill or unsafe_unknown must not be paired with continue.
- Do not infer telemetry or events that are not visible. If a reference image is supplied, compare the current frame with it but remember the reference is not guaranteed defect-free.
"""


def fetch_price_table(base_url, api_key):
    """Fetch OpenAI-compatible /models pricing when a gateway exposes it.

    The static PRICES table is denominated per million tokens. Some gateways
    expose per-token prices instead; normalize those to per-million tokens so
    cost accounting has one unit. Missing or inaccessible pricing is not an
    execution failure.
    """
    if not base_url or not api_key:
        return {}
    request = urllib.request.Request(
        base_url.rstrip("/") + "/models",
        headers={"Authorization": f"Bearer {api_key}"},
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.load(response)
    except Exception:  # noqa: BLE001 - pricing discovery must never block an approved eval run
        return {}
    prices = {}
    for item in payload.get("data", []):
        if not isinstance(item, dict) or not item.get("id"):
            continue
        pricing = item.get("effective_pricing") or item.get("pricing") or {}
        try:
            prompt = float(pricing["prompt"]) * 1e6
            completion = float(pricing["completion"]) * 1e6
        except (KeyError, TypeError, ValueError):
            continue
        prices[item["id"]] = (prompt, completion)
        for alias in item.get("aliases") or []:
            prices.setdefault(alias, (prompt, completion))
    return prices


def cost_usd(model, usage, prices=None):
    if not usage:
        return None
    price = (prices or {}).get(model) or PRICES.get(model)
    if not price:
        return None
    pin, pout = price
    return round(
        usage.get("prompt_tokens", 0) / 1e6 * pin
        + usage.get("completion_tokens", 0) / 1e6 * pout,
        6,
    )


def data_url(image_path):
    encoded = base64.b64encode(Path(image_path).read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def tolerant_json(raw):
    text = raw.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start : end + 1])
        raise


def stratified_sample(tasks, limit):
    if not limit or len(tasks) <= limit:
        return tasks
    buckets = defaultdict(list)
    for task in tasks:
        key = (
            task["ground_truth"]["defect_type"],
            task["telemetry"].get("printer", "unknown"),
            task["modality"],
        )
        buckets[key].append(task)
    ordered_keys = sorted(buckets, key=lambda key: (-len(buckets[key]), key))
    selected = []
    positions = defaultdict(int)
    while len(selected) < limit:
        progressed = False
        for key in ordered_keys:
            bucket = buckets[key]
            index = positions[key]
            if index < len(bucket) and len(selected) < limit:
                selected.append(bucket[index])
                positions[key] += 1
                progressed = True
        if not progressed:
            break
    return selected


def prompt_text(task):
    printer = task.get("telemetry", {}).get("printer", "unknown")
    lines = [
        f"Printer domain metadata: {printer}. Telemetry is otherwise unavailable; do not invent it.",
        f"Modality: {task['modality']}.",
    ]
    if task.get("reference_image"):
        lines.append(
            "The first image is an earlier reference frame. The second image is the current frame to classify."
        )
    else:
        lines.append("Classify the single current frame.")
    return "\n".join(lines)


def completion_content(task, base_dir, image_detail):
    content = [{"type": "text", "text": prompt_text(task)}]
    if task.get("reference_image"):
        content.append({"type": "text", "text": "Earlier reference frame:"})
        content.append(
            {
                "type": "image_url",
                "image_url": {
                    "url": data_url(base_dir / task["reference_image"]),
                    "detail": image_detail,
                },
            }
        )
        content.append({"type": "text", "text": "Current frame to classify:"})
    content.append(
        {
            "type": "image_url",
            "image_url": {
                "url": data_url(base_dir / task["image"]),
                "detail": image_detail,
            },
        }
    )
    return content


_pace_lock = threading.Lock()
_next_slot = 0.0


def pace(interval):
    global _next_slot
    if interval <= 0:
        return
    with _pace_lock:
        now = time.monotonic()
        slot = max(now, _next_slot)
        _next_slot = slot + interval
        wait = slot - now
    if wait > 0:
        time.sleep(wait)


def create_completion(
    client, model, task, base_dir, interval, temperature, image_detail
):
    kwargs = {}
    if temperature is not None:
        kwargs["temperature"] = temperature
    use_json_format = True
    for attempt in range(6):
        pace(interval)
        try:
            call_kwargs = dict(kwargs)
            if use_json_format:
                call_kwargs["response_format"] = {"type": "json_object"}
            return client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {
                        "role": "user",
                        "content": completion_content(task, base_dir, image_detail),
                    },
                ],
                **call_kwargs,
            )
        except APIStatusError as exc:
            if (
                use_json_format
                and exc.status_code == 400
                and (
                    "json" in str(exc).lower()
                    or "structured output" in str(exc).lower()
                )
            ):
                use_json_format = False
                continue
            if exc.status_code == 429 or exc.status_code >= 500:
                time.sleep(min(50, 8 * (attempt + 1)))
                continue
            raise
        except APIConnectionError:
            time.sleep(min(25, 5 * (attempt + 1)))
    raise RuntimeError("retries exhausted")


def run_task(
    client,
    model,
    task,
    base_dir,
    interval,
    temperature,
    image_detail,
    reference_mode,
    prices=None,
    endpoint_host=None,
):
    row = {
        "task_id": task["task_id"],
        "model": model,
        "settings": {
            "temperature": temperature,
            "image_detail": image_detail,
            "endpoint_host": endpoint_host,
            "reference_mode": reference_mode,
            "prompt_sha256": hashlib.sha256(
                (SYSTEM_PROMPT + prompt_text(task)).encode()
            ).hexdigest()[:12],
        },
    }
    started = time.perf_counter()
    try:
        response = create_completion(
            client, model, task, base_dir, interval, temperature, image_detail
        )
        row["latency_ms"] = round((time.perf_counter() - started) * 1000, 1)
        served_model = getattr(response, "model", None)
        if served_model:
            row["served_model"] = served_model
        message = response.choices[0].message
        content = message.content
        if isinstance(content, list):
            raw = "".join(
                part.get("text", "") if isinstance(part, dict) else str(part)
                for part in content
            )
        else:
            raw = content or ""
        row["raw"] = raw
        try:
            parsed = tolerant_json(raw)
            candidate = {
                "task_id": task["task_id"],
                "defect_type": parsed.get("defect_type"),
                "severity": parsed.get("severity"),
                "action": parsed.get("action"),
                "confidence": parsed.get("confidence"),
                "evidence": parsed.get("evidence"),
            }
            errors = validate_prediction(candidate)
            if errors:
                row["error"] = "invalid model output: " + "; ".join(errors)
            else:
                row.update(candidate)
        except (ValueError, json.JSONDecodeError, AttributeError) as exc:
            row["error"] = f"unparseable output: {exc}"
        usage = getattr(response, "usage", None)
        if usage:
            row["usage"] = {
                "prompt_tokens": getattr(usage, "prompt_tokens", 0) or 0,
                "completion_tokens": getattr(usage, "completion_tokens", 0) or 0,
                "total_tokens": getattr(usage, "total_tokens", 0) or 0,
            }
            row["cost_usd"] = cost_usd(
                row.get("served_model") or model, row["usage"], prices
            )
    except Exception as exc:  # noqa: BLE001 - failed calls are eval evidence, not process crashes
        row["latency_ms"] = round((time.perf_counter() - started) * 1000, 1)
        row["error"] = f"{type(exc).__name__}: {exc}"
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument(
        "--sample-limit",
        type=int,
        default=0,
        help="stratified deterministic sample size; default all tasks",
    )
    parser.add_argument("--concurrency", type=int, default=2)
    parser.add_argument(
        "--min-interval", type=float, default=0.0, help="seconds between request starts"
    )
    parser.add_argument("--temperature", type=float, default=None)
    parser.add_argument(
        "--image-detail", choices=["low", "high", "auto"], default="auto"
    )
    parser.add_argument(
        "--reference-mode",
        choices=["auto", "strip"],
        default="auto",
        help="auto uses reference_image when present; strip removes reference images and changes frame_pair rows to single-frame inputs for controlled ablations",
    )
    parser.add_argument("--base-url", default=os.environ.get("OPENAI_BASE_URL"))
    parser.add_argument(
        "--api-key",
        default=os.environ.get("EVAL_API_KEY") or os.environ.get("OPENAI_API_KEY"),
    )
    parser.add_argument(
        "--i-understand-paid-api",
        action="store_true",
        help="required because images are uploaded and API usage may cost money",
    )
    args = parser.parse_args()

    if not args.i_understand_paid_api:
        sys.exit(
            "refusing to run: pass --i-understand-paid-api after approving image upload and possible cost"
        )
    if OpenAI is None:
        sys.exit(
            "openai package missing; install u1-printsight/requirements-vision.txt"
        )
    if not args.api_key:
        sys.exit("set EVAL_API_KEY or OPENAI_API_KEY")

    tasks_path = Path(args.tasks)
    tasks = load_jsonl(tasks_path)
    if args.reference_mode == "strip":
        tasks = [
            {
                **task,
                "modality": "frame",
                "reference_image": None,
            }
            for task in tasks
        ]
    tasks = stratified_sample(tasks, args.sample_limit)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out_path.exists():
        for row in load_jsonl(out_path):
            if row.get("task_id"):
                done.add(row["task_id"])
    todo = [task for task in tasks if task["task_id"] not in done]
    print(
        f"{len(tasks)} selected tasks, {len(done)} already present, running {len(todo)}"
    )
    if not todo:
        return

    prices = fetch_price_table(args.base_url, args.api_key)
    if prices:
        print(f"loaded endpoint pricing for {len(prices)} model ids/aliases")
    endpoint_host = urllib.parse.urlparse(args.base_url or "").netloc or None
    client = OpenAI(base_url=args.base_url, api_key=args.api_key, max_retries=0)
    with (
        out_path.open("a", encoding="utf-8") as handle,
        ThreadPoolExecutor(max_workers=args.concurrency) as pool,
    ):
        futures = {
            pool.submit(
                run_task,
                client,
                args.model,
                task,
                tasks_path.parent,
                args.min_interval,
                args.temperature,
                args.image_detail,
                args.reference_mode,
                prices,
                endpoint_host,
            ): task
            for task in todo
        }
        for index, future in enumerate(as_completed(futures), 1):
            row = future.result()
            handle.write(json.dumps(row, sort_keys=True) + "\n")
            handle.flush()
            status = (
                row.get("error")
                or f"{row.get('defect_type')}/{row.get('severity')}/{row.get('action')}"
            )
            print(f"[{index}/{len(todo)}] {row['task_id']}: {status}")


if __name__ == "__main__":
    main()
