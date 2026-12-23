#!/usr/bin/env python3
"""Build a static no-key evidence explorer and shareable scorecard."""

import argparse
import base64
import io
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from u1_printsight.grader import grade_rows
from u1_printsight.io import load_jsonl

ROOT = Path(__file__).resolve().parent


def model_name(path, rows):
    for row in rows:
        if row.get("model"):
            return row["model"]
    return Path(path).stem


def short_model(name):
    if "Nemotron" in name:
        return "Nemotron Super VL"
    if "GLM" in name:
        return "GLM-5.3-Flash"
    return name


def json_script(data):
    return json.dumps(data, sort_keys=True).replace("</", "<\\/")


def image_data_url(path, max_width=420, quality=45):
    """Embed a small review thumbnail so the static explorer is portable."""
    im = Image.open(path).convert("RGB")
    im.thumbnail((max_width, max_width))
    buffer = io.BytesIO()
    im.save(buffer, format="WEBP", quality=quality, method=6)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return "data:image/webp;base64," + encoded


def load_annotations(path):
    if not path:
        return {}
    p = Path(path)
    if not p.exists():
        return {}
    return {row["task_id"]: row for row in load_jsonl(p)}


def build_data(tasks, prediction_specs, annotations, image_dir):
    model_payloads = []
    for path in prediction_specs:
        rows = load_jsonl(path)
        name = model_name(path, rows)
        graded = grade_rows(tasks, rows)["rows"]
        entries = {}
        for row in graded:
            if row.get("invalid"):
                entries[row["task_id"]] = {
                    "invalid": True,
                    "invalid_reason": row.get("invalid_reason", "invalid"),
                }
                continue
            pred = row["prediction"]
            entries[row["task_id"]] = {
                "defect_type": pred["defect_type"],
                "severity": pred["severity"],
                "action": pred["action"],
                "confidence": pred["confidence"],
                "evidence": pred["evidence"],
                "latency_ms": pred.get("latency_ms"),
                "cost_usd": pred.get("cost_usd"),
                "exact_correct": row["exact_correct"],
                "type_correct": row["type_correct"],
                "action_correct": row["action_correct"],
                "false_alarm": row["false_alarm"],
                "missed_defect": row["missed_defect"],
                "missed_print_kill": row["missed_print_kill"],
                "consistent": row["consistent"],
            }
        metrics = grade_rows(tasks, rows)["metrics"]
        model_payloads.append(
            {
                "name": name,
                "short_name": short_model(name),
                "metrics": metrics,
                "rows": entries,
            }
        )

    task_payload = []
    for task in tasks:
        ann = annotations.get(task["task_id"], {})
        task_payload.append(
            {
                "task_id": task["task_id"],
                "group_id": task.get("group_id") or task["task_id"],
                "printer": task.get("telemetry", {}).get("printer", "unknown"),
                "modality": task.get("modality"),
                "image": "../tasks/seed/" + task["image"],
                "thumb": image_data_url(Path(image_dir) / task["image"]),
                "reference_image": "../tasks/seed/" + task["reference_image"]
                if task.get("reference_image")
                else None,
                "reference_thumb": image_data_url(
                    Path(image_dir) / task["reference_image"]
                )
                if task.get("reference_image")
                else None,
                "truth": task["ground_truth"],
                "source": {
                    "license": task["source"].get("license"),
                    "capture_geometry": task["source"].get("capture_geometry"),
                    "upstream_file": task["source"].get("upstream_file"),
                    "upstream_source_url": task["source"].get("upstream_source_url"),
                },
                "scenario_tags": ann.get("scenario_tags", []),
                "hard_negative": bool(ann.get("hard_negative")),
            }
        )
    return {"tasks": task_payload, "models": model_payloads}


def explorer_html(data):
    payload = json_script(data)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>U1 PrintSight evidence explorer</title>
<style>
:root {{ color-scheme: dark; --bg:#101318; --panel:#191f27; --panel2:#202836; --text:#eef4ff; --muted:#9facbd; --accent:#71d6ff; --bad:#ff7777; --good:#7fe3a0; --warn:#ffd166; }}
* {{ box-sizing:border-box }}
body {{ margin:0; font-family:Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,sans-serif; background:var(--bg); color:var(--text); }}
header {{ padding:28px clamp(16px,4vw,48px); border-bottom:1px solid #2c3544; background:linear-gradient(135deg,#101318,#172235); }}
h1 {{ margin:0 0 8px; font-size:clamp(26px,4vw,42px); }}
h2 {{ margin:0 0 12px; font-size:20px }}
p {{ line-height:1.45 }}
.sub {{ color:var(--muted); max-width:1050px }}
.controls {{ position:sticky; top:0; z-index:2; display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:10px; padding:12px clamp(12px,3vw,36px); background:rgba(16,19,24,.96); border-bottom:1px solid #2c3544; backdrop-filter:blur(8px); }}
select,input {{ width:100%; padding:9px 10px; color:var(--text); background:var(--panel2); border:1px solid #3a4659; border-radius:8px; }}
main {{ padding:22px clamp(12px,3vw,36px) 44px; }}
.summary {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(270px,1fr)); gap:12px; margin-bottom:20px; }}
.metric {{ padding:14px; background:var(--panel); border:1px solid #2c3544; border-radius:12px; }}
.metric b {{ color:var(--accent) }}
.metric table {{ width:100%; border-collapse:collapse; font-size:13px; color:var(--muted) }}
.metric td {{ padding:3px 0 }} .metric td:last-child {{ text-align:right; color:var(--text) }}
#count {{ color:var(--warn); font-weight:700; margin:8px 0 16px }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(330px,1fr)); gap:16px; }}
.card {{ overflow:hidden; background:var(--panel); border:1px solid #303a4a; border-radius:14px; box-shadow:0 8px 24px rgba(0,0,0,.18) }}
.card.false-alarm {{ border-color:rgba(255,119,119,.7) }} .card.missed-print-kill {{ border-color:rgba(255,209,102,.85) }} .card.exact {{ border-color:rgba(127,227,160,.35) }}
.imgwrap {{ position:relative; background:#000; min-height:190px; display:flex; align-items:center; justify-content:center }}
img {{ max-width:100%; display:block; max-height:320px; object-fit:contain }}
.badge {{ position:absolute; top:8px; left:8px; padding:4px 8px; border-radius:999px; background:rgba(0,0,0,.7); color:var(--warn); font-size:12px; font-weight:700 }}
.body {{ padding:13px 14px 15px }}
.taskid {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; color:var(--accent); font-size:13px }}
.truth,.pred {{ margin-top:9px; padding:9px; border-radius:9px; background:#141a22; font-size:14px }}
.truth b {{ color:var(--good) }} .pred b {{ color:var(--warn) }}
.flags {{ display:flex; flex-wrap:wrap; gap:5px; margin-top:9px }}
.flag {{ font-size:11px; padding:3px 7px; border-radius:999px; background:#2b3442; color:var(--muted) }}
.flag.bad {{ color:#fff; background:#7c2e35 }} .flag.good {{ color:#062313; background:#73d999 }} .flag.warn {{ color:#231800; background:#ffd166 }}
.evidence {{ color:var(--muted); font-size:13px; margin-top:8px }}
details {{ margin-top:8px; color:var(--muted); font-size:12px }}
.refthumb {{ max-width:100%; max-height:180px; margin-top:8px; border:1px solid #3a4659; border-radius:8px }}
a {{ color:var(--accent) }}
footer {{ color:var(--muted); padding:24px clamp(12px,3vw,36px); border-top:1px solid #2c3544; font-size:13px }}
@media (max-width:560px) {{ .grid {{ grid-template-columns:1fr }} header {{ padding-top:20px }} }}
</style>
</head>
<body>
<header>
<h1>U1 PrintSight evidence explorer</h1>
<p class="sub">Click through the actual pilot rows behind the benchmark: clean U1 hard negatives, missed print-kill interventions, false alarms, model confidence, evidence text, cost, latency, licenses, and scenario tags. Static HTML; no API key or server required.</p>
<p class="sub"><b>Interpretation boundary:</b> 61 pilot tasks / 42 groups; agent-assisted labels pending independent audit; all four U1 positives come from one physical event. This explorer is for evidence inspection, not production certification.</p>
</header>
<div class="controls">
<select id="model"></select>
<select id="error"><option value="all">all rows</option><option value="false_alarm">false alarms</option><option value="missed_print_kill">missed print-kill interventions</option><option value="missed_defect">missed defects</option><option value="not_exact">not exact</option><option value="exact">exact only</option></select>
<select id="printer"><option value="all">all printers</option><option value="u1">U1 only</option><option value="other">non-U1/SKZ only</option></select>
<select id="defect"><option value="all">all truth classes</option></select>
<select id="scenario"><option value="all">all scenarios</option></select>
<input id="search" placeholder="search task, group, evidence…">
</div>
<main>
<section class="summary" id="summary"></section>
<div id="count"></div>
<section class="grid" id="grid"></section>
</main>
<footer>Generated from frozen prediction ledgers in the U1 PrintSight repository. Review thumbnails are embedded so this HTML is portable; full-resolution image paths remain relative to the repository. Images remain under their documented licenses; see tasks/seed/ATTRIBUTION.md.</footer>
<script>
const DATA = {payload};
const state = {{model:null,error:'all',printer:'all',defect:'all',scenario:'all',search:''}};
const $ = id => document.getElementById(id);
function esc(s) {{ return String(s ?? '').replace(/[&<>\"]/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}}[c])); }}
function fmtRate(x) {{ return x === null || x === undefined ? 'n/a' : Number(x).toFixed(3); }}
function setup() {{
  for (const m of DATA.models) $('model').insertAdjacentHTML('beforeend',`<option value="${{esc(m.name)}}">${{esc(m.short_name)}}</option>`);
  state.model = DATA.models[0].name;
  const defects=[...new Set(DATA.tasks.map(t=>t.truth.defect_type))].sort();
  for (const d of defects) $('defect').insertAdjacentHTML('beforeend',`<option>${{esc(d)}}</option>`);
  const scenarios=[...new Set(DATA.tasks.flatMap(t=>t.scenario_tags))].sort();
  for (const s of scenarios) $('scenario').insertAdjacentHTML('beforeend',`<option>${{esc(s)}}</option>`);
  for (const id of ['model','error','printer','defect','scenario']) $(id).addEventListener('change',e=>{{state[id]=e.target.value;render();}});
  $('search').addEventListener('input',e=>{{state.search=e.target.value.toLowerCase();render();}});
  renderSummary(); render();
}}
function currentModel() {{ return DATA.models.find(m=>m.name===state.model) || DATA.models[0]; }}
function renderSummary() {{
  $('summary').innerHTML = DATA.models.map(m=>`<div class="metric"><h2>${{esc(m.short_name)}}</h2><table>
  <tr><td>row exact</td><td>${{fmtRate(m.metrics.exact_accuracy)}}</td></tr>
  <tr><td>group-macro exact</td><td>${{fmtRate(m.metrics.per_group?.macro_exact_accuracy)}}</td></tr>
  <tr><td>false alarms</td><td>${{fmtRate(m.metrics.false_alarm_rate)}}</td></tr>
  <tr><td>missed print-kill</td><td>${{fmtRate(m.metrics.missed_print_kill_rate)}}</td></tr>
  <tr><td>mean latency</td><td>${{m.metrics.performance?.mean_latency_ms ?? 'n/a'}} ms</td></tr>
  <tr><td>total cost</td><td>$${{m.metrics.performance?.total_cost_usd ?? 'n/a'}}</td></tr>
  </table></div>`).join('');
}}
function passes(task,p) {{
  if (!p || p.invalid) return state.error==='all' || state.error==='not_exact';
  if (state.error==='false_alarm' && !p.false_alarm) return false;
  if (state.error==='missed_print_kill' && !p.missed_print_kill) return false;
  if (state.error==='missed_defect' && !p.missed_defect) return false;
  if (state.error==='not_exact' && p.exact_correct) return false;
  if (state.error==='exact' && !p.exact_correct) return false;
  if (state.printer!=='all' && task.printer!==state.printer) return false;
  if (state.defect!=='all' && task.truth.defect_type!==state.defect) return false;
  if (state.scenario!=='all' && !task.scenario_tags.includes(state.scenario)) return false;
  if (state.search) {{
    const hay=[task.task_id,task.group_id,task.truth.review_note,p.evidence,task.scenario_tags.join(' ')].join(' ').toLowerCase();
    if (!hay.includes(state.search)) return false;
  }}
  return true;
}}
function card(task,p) {{
  const classes=['card'];
  if (p?.false_alarm) classes.push('false-alarm');
  if (p?.missed_print_kill) classes.push('missed-print-kill');
  if (p?.exact_correct) classes.push('exact');
  const flags=[];
  if (p?.exact_correct) flags.push('<span class="flag good">exact</span>');
  if (p?.false_alarm) flags.push('<span class="flag bad">false alarm</span>');
  if (p?.missed_print_kill) flags.push('<span class="flag warn">missed print-kill</span>');
  if (p?.missed_defect) flags.push('<span class="flag warn">missed defect</span>');
  if (task.hard_negative) flags.push('<span class="flag">hard negative</span>');
  for (const tag of task.scenario_tags) flags.push(`<span class="flag">${{esc(tag)}}</span>`);
  return `<article class="${{classes.join(' ')}}"><div class="imgwrap"><span class="badge">${{esc(task.printer)}} · ${{esc(task.modality)}}</span><img loading="lazy" src="${{esc(task.thumb || task.image)}}" alt="${{esc(task.task_id)}} image"></div><div class="body">
  <div class="taskid">${{esc(task.task_id)}} · group ${{esc(task.group_id)}}</div>
  <div class="truth">Truth: <b>${{esc(task.truth.defect_type)}} / ${{esc(task.truth.severity)}} / ${{esc(task.truth.action)}}</b><br><span class="evidence">${{esc(task.truth.review_note || '')}}</span></div>
  <div class="pred">Prediction: <b>${{esc(p?.defect_type)}} / ${{esc(p?.severity)}} / ${{esc(p?.action)}}</b> · confidence ${{p?.confidence ?? 'n/a'}}<br><span class="evidence">${{esc(p?.evidence || p?.invalid_reason || '')}}</span></div>
  <div class="flags">${{flags.join('')}}</div>
  <details><summary>provenance / inference details</summary>
  license: ${{esc(task.source.license)}}<br>capture: ${{esc(task.source.capture_geometry)}}<br>upstream file: ${{esc(task.source.upstream_file)}}<br>latency: ${{p?.latency_ms ?? 'n/a'}} ms · cost: ${{p?.cost_usd ?? 'n/a'}}<br>${{task.reference_thumb ? `reference frame:<br><img class="refthumb" loading="lazy" src="${{esc(task.reference_thumb)}}" alt="${{esc(task.task_id)}} reference"><br>` : ''}}${{task.reference_image ? `<a href="${{esc(task.reference_image)}}">open full-resolution reference frame</a><br>` : ''}}<a href="${{esc(task.source.upstream_source_url || '#')}}">upstream source</a></details>
  </div></article>`;
}}
function render() {{
  const m=currentModel();
  const rows=DATA.tasks.filter(t=>passes(t,m.rows[t.task_id]));
  $('count').textContent = `${{rows.length}} of ${{DATA.tasks.length}} tasks shown — model: ${{m.short_name}}`;
  $('grid').innerHTML=rows.map(t=>card(t,m.rows[t.task_id])).join('');
}}
setup();
</script>
</body>
</html>
"""


def load_font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                pass
    return ImageFont.load_default()


def paste_cover(canvas, image_path, box):
    x0, y0, x1, y1 = box
    im = Image.open(image_path).convert("RGB")
    im.thumbnail((x1 - x0, y1 - y0))
    x = x0 + ((x1 - x0) - im.width) // 2
    y = y0 + ((y1 - y0) - im.height) // 2
    canvas.paste(im, (x, y))


def build_scorecard(tasks_dir, out_path):
    W, H = 1200, 675
    img = Image.new("RGB", (W, H), (13, 18, 25))
    d = ImageDraw.Draw(img)
    title = load_font(43, True)
    h2 = load_font(26, True)
    body = load_font(20)
    small = load_font(15)
    tiny = load_font(12)

    d.rectangle((0, 0, W, 116), fill=(18, 31, 47))
    d.text(
        (34, 24),
        "Before AI pauses your U1, measure when it is wrong",
        font=title,
        fill=(239, 247, 255),
    )
    d.text(
        (36, 78),
        "U1 PrintSight Eval · deterministic 61-task / 42-group pilot · Snapmaker Innovation Fund #44960",
        font=body,
        fill=(126, 211, 255),
    )

    # Left evidence images.
    panels = [
        (
            34,
            140,
            382,
            400,
            tasks_dir / "images/32e4cbf46cba96aa.jpg",
            "CLEAN HARD NEGATIVE",
            "GLM false alarm: called stringing (0.55)",
        ),
        (
            406,
            140,
            754,
            400,
            tasks_dir / "images/ce783d8af91174f6.jpg",
            "REAL SPAGHETTI EVENT",
            "Nemotron missed pause; GLM recommended pause",
        ),
        (
            778,
            140,
            1166,
            400,
            tasks_dir / "images/202230bd618c1bff.jpg",
            "UNCONTROLLED EXTRUSION",
            "Both models detected this heavier frame",
        ),
    ]
    for x0, y0, x1, y1, path, label, caption in panels:
        d.rounded_rectangle(
            (x0, y0, x1, y1),
            radius=13,
            fill=(22, 29, 39),
            outline=(57, 72, 91),
            width=2,
        )
        paste_cover(img, path, (x0 + 8, y0 + 30, x1 - 8, y1 - 55))
        d.text((x0 + 12, y0 + 7), label, font=small, fill=(255, 209, 102))
        d.text((x0 + 12, y1 - 43), caption, font=tiny, fill=(226, 235, 244))

    d.rounded_rectangle(
        (34, 424, 754, 620), radius=13, fill=(22, 29, 39), outline=(57, 72, 91), width=2
    )
    d.text((54, 444), "Frozen pilot operating points", font=h2, fill=(239, 247, 255))
    rows = [
        ("model", "exact", "false alarms", "missed print-kill"),
        ("Nemotron Super VL", "0.836", "1/34", "5/23"),
        ("GLM-5.3-Flash", "0.754", "6/34", "0/23"),
    ]
    y = 488
    xs = [54, 292, 428, 570]
    for r, row in enumerate(rows):
        for x, value in zip(xs, row):
            color = (160, 173, 190) if r == 0 else (239, 247, 255)
            d.text((x, y), value, font=small if r else body, fill=color)
        y += 38
    d.text(
        (54, 590),
        "Exact = defect type + severity + action. Frozen ledgers; deterministic grading; no LLM judge.",
        font=tiny,
        fill=(160, 173, 190),
    )

    d.rounded_rectangle(
        (778, 424, 1166, 620),
        radius=13,
        fill=(22, 29, 39),
        outline=(57, 72, 91),
        width=2,
    )
    d.text((798, 444), "Why it matters", font=h2, fill=(239, 247, 255))
    lines = [
        "• False alarms waste unattended print time.",
        "• Missed print-kill events waste filament",
        "  and can risk damage.",
        "• Accuracy without scenario, group, cost,",
        "  and latency slices is not evidence.",
        "• Owner-controlled U1 validation is next.",
    ]
    y = 482
    for line in lines:
        d.text((798, y), line, font=tiny, fill=(221, 231, 241))
        y += 21
    d.text(
        (798, 604),
        "Pilot boundary: agent-assisted labels; one U1 failure event.",
        font=tiny,
        fill=(255, 209, 102),
    )

    d.text(
        (34, 642),
        "github.com/sneldao/soldersight/tree/main/u1-printsight",
        font=small,
        fill=(126, 211, 255),
    )
    d.text(
        (820, 642), "U1 images: Alex Ultra / CC BY 4.0", font=tiny, fill=(130, 142, 158)
    )
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, quality=88, optimize=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", default=str(ROOT / "tasks" / "seed" / "tasks.jsonl"))
    parser.add_argument(
        "--predictions",
        nargs="+",
        default=[
            str(ROOT / "results" / "seed_nemotron-nebius_predictions.jsonl"),
            str(ROOT / "results" / "seed_glm-flash-nebius_predictions.jsonl"),
        ],
    )
    parser.add_argument(
        "--annotations",
        default=str(ROOT / "tasks" / "seed" / "scenario_annotations.jsonl"),
    )
    parser.add_argument(
        "--out", default=str(ROOT / "results" / "evidence_explorer.html")
    )
    parser.add_argument(
        "--scorecard", default=str(ROOT / "results" / "shareable_scorecard.jpg")
    )
    args = parser.parse_args()

    tasks_path = Path(args.tasks)
    tasks = load_jsonl(tasks_path)
    data = build_data(
        tasks, args.predictions, load_annotations(args.annotations), tasks_path.parent
    )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(explorer_html(data), encoding="utf-8")
    build_scorecard(tasks_path.parent, args.scorecard)
    print(f"wrote {out}")
    print(f"wrote {args.scorecard}")


if __name__ == "__main__":
    main()
