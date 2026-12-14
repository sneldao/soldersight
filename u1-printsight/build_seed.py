#!/usr/bin/env python3
"""Fetch and build the small licensed real-image seed corpus.

The script deliberately downloads only the curated images in seed_manifest.json,
not the upstream dataset archives. At the time of writing the pilot image payload
is about 18 MiB, plus a roughly 1 MiB upstream label-metadata cache that is not
committed to the repository.
"""

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

from u1_printsight.io import load_jsonl, write_jsonl
from u1_printsight.schema import ACTIONS, DEFECT_TYPES, SEVERITIES

ROOT = Path(__file__).resolve().parent

UPSTREAM = "Alex-Ultra/3d-cli-print-monitoring-frames"


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url, dest):
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    with urllib.request.urlopen(url, timeout=60) as response, tmp.open("wb") as handle:
        while True:
            chunk = response.read(1024 * 256)
            if not chunk:
                break
            handle.write(chunk)
    tmp.replace(dest)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=str(ROOT / "seed_manifest.json"))
    parser.add_argument("--out", default=str(ROOT / "tasks" / "seed"))
    parser.add_argument("--refresh-metadata", action="store_true")
    args = parser.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    revision = manifest["upstream_revision"]
    base = f"https://huggingface.co/datasets/{UPSTREAM}/resolve/{revision}/"
    out_dir = Path(args.out)
    image_dir = out_dir / "images"
    cache_dir = ROOT / "data" / "source_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    labels_path = cache_dir / f"alex-ultra-labels-{revision[:8]}.jsonl"
    if args.refresh_metadata or not labels_path.exists():
        print(f"downloading upstream labels metadata to {labels_path}")
        download(base + "labels.jsonl", labels_path)

    rows = {row["id"]: row for row in load_jsonl(labels_path)}
    entries = manifest["entries"]
    tasks = []
    provenance = []
    errors = []

    for index, entry in enumerate(entries):
        image_id = entry["id"]
        row = rows.get(image_id)
        if row is None:
            errors.append(
                f"entry[{index}] id {image_id} not present in upstream labels"
            )
            continue
        for key, allowed in (
            ("defect_type", DEFECT_TYPES),
            ("severity", SEVERITIES),
            ("action", ACTIONS),
        ):
            if entry[key] not in allowed:
                errors.append(f"entry[{index}] invalid {key}: {entry[key]}")

        dest = image_dir / f"{image_id}.jpg"
        if not dest.exists():
            print(f"fetch {row['file']}")
            download(base + row["file"], dest)
        digest = sha256_file(dest)
        if digest != row["sha256"]:
            errors.append(
                f"{image_id}: sha256 mismatch: got {digest}, expected {row['sha256']}"
            )

        reference_id = entry.get("reference_id")
        reference_row = None
        if reference_id:
            reference_row = rows.get(reference_id)
            if reference_row is None:
                errors.append(
                    f"entry[{index}] reference id {reference_id} not present in upstream labels"
                )
            else:
                reference_dest = image_dir / f"{reference_id}.jpg"
                if not reference_dest.exists():
                    print(f"fetch reference {reference_row['file']}")
                    download(base + reference_row["file"], reference_dest)
                reference_digest = sha256_file(reference_dest)
                if reference_digest != reference_row["sha256"]:
                    errors.append(
                        f"{reference_id}: sha256 mismatch: got {reference_digest}, expected {reference_row['sha256']}"
                    )

        printer = "u1" if row.get("printer") == "snapmaker-u1" else "other"
        source_tag = "u1" if printer == "u1" else "skz"
        task_id = f"seed-{source_tag}-{image_id[:8]}"
        upstream_label = row.get("label")
        upstream_failures = row.get("failure_types") or []
        tasks.append(
            {
                "task_id": task_id,
                "modality": "frame_pair" if reference_row else "frame",
                "image": f"images/{image_id}.jpg",
                "reference_image": f"images/{reference_id}.jpg"
                if reference_row
                else None,
                "group_id": row.get("group"),
                "telemetry": {
                    "printer": printer,
                    "layer": None,
                    "active_toolhead": None,
                    "seconds_since_toolchange": None,
                    "print_state": "unknown",
                },
                "source": {
                    "dataset": f"{UPSTREAM}@{revision}",
                    "license": row["license"],
                    "url": f"https://huggingface.co/datasets/{UPSTREAM}/tree/{revision}",
                    "upstream_file": row["file"],
                    "upstream_source": row.get("source"),
                    "upstream_source_url": row.get("source_url"),
                    "capture_geometry": "Snapmaker U1 chamber-camera crop"
                    if printer == "u1"
                    else "SKZ platform camera; non-U1 printer/camera domain",
                    "labeling_method": "agent-assisted pilot visual review; upstream annotations preserved in provenance; not expert human confirmation",
                    "upstream_label": upstream_label,
                    "upstream_failure_types": upstream_failures,
                    "upstream_review_verdict": row.get("review_verdict"),
                    "synthetic": bool(row.get("synthetic")),
                },
                "ground_truth": {
                    "defect_type": entry["defect_type"],
                    "severity": entry["severity"],
                    "action": entry["action"],
                    "review_note": entry["review_note"],
                },
            }
        )
        provenance.append(
            {
                "task_id": task_id,
                "image_id": image_id,
                "file": row["file"],
                "sha256": row["sha256"],
                "license": row["license"],
                "attribution": "Alex Ultra / CC BY 4.0"
                if printer == "u1"
                else "Das Kunststoff-Zentrum (SKZ), project 16IS23050B / CC BY-SA 4.0; redistributed through Alex-Ultra collection",
                "upstream_label": upstream_label,
                "upstream_failure_types": upstream_failures,
                "upstream_review_verdict": row.get("review_verdict"),
                "reference": None
                if not reference_row
                else {
                    "image_id": reference_id,
                    "file": reference_row["file"],
                    "sha256": reference_row["sha256"],
                    "license": reference_row["license"],
                    "upstream_label": reference_row.get("label"),
                    "note": "earlier frame from the same source print profile; used as a visual reference, not as independent proof the earlier print state was defect-free",
                },
                "review_note": entry["review_note"],
            }
        )

    if errors:
        for error in errors:
            print(f"ERROR {error}")
        sys.exit(1)

    write_jsonl(out_dir / "tasks.jsonl", tasks)
    write_jsonl(out_dir / "provenance.jsonl", provenance)
    used_images = {task["image"] for task in tasks} | {
        task["reference_image"] for task in tasks if task.get("reference_image")
    }
    upstream_ids = set(rows)
    stale_images = []
    for image_path in image_dir.glob("*.jpg"):
        relative = f"images/{image_path.name}"
        if relative not in used_images and image_path.stem in upstream_ids:
            stale_images.append(image_path)
    for image_path in stale_images:
        image_path.unlink()
    total_bytes = sum((out_dir / rel).stat().st_size for rel in used_images)
    print(f"wrote {len(tasks)} seed tasks to {out_dir / 'tasks.jsonl'}")
    print(
        f"image payload: {total_bytes / (1024 * 1024):.1f} MiB across {len(used_images)} images"
    )
    if stale_images:
        print(f"removed {len(stale_images)} stale upstream images no longer selected")


if __name__ == "__main__":
    main()
