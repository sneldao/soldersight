#!/usr/bin/env python3
"""Build a blinded independent label-audit packet and maintainer key."""

import argparse
import csv
import json
import random
import shutil
import zipfile
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from u1_printsight.io import load_jsonl

ROOT = Path(__file__).resolve().parent

PACKET_ATTRIBUTION = "# Packet image attribution and license notices\n\nThe images in this review packet are redistributed upstream print-monitoring\nframes. They are **not** MIT-licensed software assets.\n\nCurated from Alex Ultra,\n`Alex-Ultra/3d-cli-print-monitoring-frames`, pinned upstream revision\n`4e51f01634fd54ff2a70c9d4158d6e461da83eff`.\n\n- Snapmaker U1 chamber-camera frames: Alex Ultra, CC BY 4.0\n  (<https://creativecommons.org/licenses/by/4.0/>).\n- SKZ platform-camera frames: Das Kunststoff-Zentrum (SKZ), project\n  16IS23050B, CC BY-SA 4.0\n  (<https://creativecommons.org/licenses/by-sa/4.0/>), redistributed through\n  the Alex-Ultra collection.\n\nUpstream changes documented by Alex Ultra include subset selection, JPEG\nreencoding at original dimensions, EXIF/ICC removal, and derived metadata. The\nbenchmark packet adds renamed copies, contact sheets, and review metadata only;\nimage bytes copied here are unmodified from the benchmark seed.\n\nShareAlike note: adaptations or derived annotations based on SKZ material must\nremain CC BY-SA 4.0. Keep this notice with any redistribution. Full per-image\nprovenance and hashes are in the public U1 PrintSight repository under\n`u1-printsight/tasks/seed/provenance.jsonl` and\n`u1-printsight/tasks/seed/ATTRIBUTION.md`.\n"


def load_font(size):
    for candidate in (
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                pass
    return ImageFont.load_default()


def choose_sample(tasks, sample_size, seed):
    """Diverse deterministic sample: cover buckets, prefer distinct groups."""
    rng = random.Random(seed)
    tasks = list(tasks)
    rng.shuffle(tasks)
    buckets = defaultdict(list)
    for task in tasks:
        key = (
            task.get("telemetry", {}).get("printer", "unknown"),
            task["ground_truth"]["defect_type"],
            task.get("modality"),
        )
        buckets[key].append(task)
    for bucket in buckets.values():
        bucket.sort(
            key=lambda task: (task.get("group_id") or task["task_id"], task["task_id"])
        )

    selected = []
    selected_ids = set()
    used_groups = set()

    # First pass: one distinct-group representative from every bucket.
    for key in sorted(buckets):
        bucket = buckets[key]
        choice = next(
            (
                task
                for task in bucket
                if (task.get("group_id") or task["task_id"]) not in used_groups
            ),
            bucket[0],
        )
        selected.append(choice)
        selected_ids.add(choice["task_id"])
        used_groups.add(choice.get("group_id") or choice["task_id"])

    # Round-robin remaining buckets, still preferring unseen groups.
    while len(selected) < min(sample_size, len(tasks)):
        progressed = False
        for key in sorted(buckets, key=lambda k: (-len(buckets[k]), k)):
            candidates = [
                task for task in buckets[key] if task["task_id"] not in selected_ids
            ]
            if not candidates:
                continue
            fresh = [
                task
                for task in candidates
                if (task.get("group_id") or task["task_id"]) not in used_groups
            ]
            choice = fresh[0] if fresh else candidates[0]
            selected.append(choice)
            selected_ids.add(choice["task_id"])
            used_groups.add(choice.get("group_id") or choice["task_id"])
            progressed = True
            if len(selected) >= min(sample_size, len(tasks)):
                break
        if not progressed:
            break
    return sorted(selected, key=lambda task: task["task_id"])


def tile_image(task, tasks_dir, width=520, height=330):
    im = Image.open(tasks_dir / task["image"]).convert("RGB")
    if task.get("reference_image"):
        ref = Image.open(tasks_dir / task["reference_image"]).convert("RGB")
        combined = Image.new(
            "RGB", (im.width + ref.width + 8, max(im.height, ref.height)), (10, 10, 10)
        )
        combined.paste(ref, (0, 0))
        combined.paste(im, (ref.width + 8, 0))
        im = combined
    im.thumbnail((width, height))
    tile = Image.new("RGB", (width, height), (5, 7, 10))
    tile.paste(im, ((width - im.width) // 2, (height - im.height) // 2))
    return tile


def write_contact_sheets(sample, tasks_dir, packet_dir):
    font = load_font(18)
    small = load_font(13)
    sheets = []
    per_sheet = 6
    cols, rows = 2, 3
    tile_w, tile_h, label_h = 520, 330, 52
    for sheet_index in range(0, len(sample), per_sheet):
        chunk = sample[sheet_index : sheet_index + per_sheet]
        canvas = Image.new(
            "RGB", (cols * tile_w, rows * (tile_h + label_h)), (16, 20, 26)
        )
        draw = ImageDraw.Draw(canvas)
        for i, item in enumerate(chunk):
            x = (i % cols) * tile_w
            y = (i // cols) * (tile_h + label_h)
            canvas.paste(tile_image(item["task"], tasks_dir, tile_w, tile_h), (x, y))
            draw.text(
                (x + 8, y + tile_h + 5),
                item["audit_id"],
                font=font,
                fill=(255, 220, 100),
            )
            modality = item["task"]["modality"]
            ref_note = (
                "left=reference, right=current"
                if item["task"].get("reference_image")
                else modality
            )
            draw.text(
                (x + 95, y + tile_h + 9), ref_note, font=small, fill=(230, 238, 245)
            )
            draw.text(
                (x + 8, y + tile_h + 31),
                "label visible print state only — no source metadata",
                font=small,
                fill=(150, 162, 178),
            )
        path = (
            packet_dir / f"audit_contact_sheet_{sheet_index // per_sheet + 1:02d}.jpg"
        )
        canvas.save(path, quality=91, optimize=True)
        sheets.append(path)
    return sheets


def write_packet_zip(packet_dir, zip_path):
    """Write the sendable blind packet ZIP. The maintainer key lives outside packet_dir."""
    zip_path = Path(zip_path)
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(Path(packet_dir).rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(packet_dir).as_posix())
    return zip_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", default=str(ROOT / "tasks" / "seed" / "tasks.jsonl"))
    parser.add_argument("--out", default=str(ROOT / "results" / "label_audit"))
    parser.add_argument("--sample-size", type=int, default=30)
    parser.add_argument("--seed", type=int, default=20261215)
    args = parser.parse_args()

    tasks_path = Path(args.tasks)
    tasks = load_jsonl(tasks_path)
    selected = choose_sample(tasks, args.sample_size, args.seed)
    out = Path(args.out)
    packet = out / "packet"
    key_dir = out / "maintainer_key"
    packet.mkdir(parents=True, exist_ok=True)
    key_dir.mkdir(parents=True, exist_ok=True)

    sample_rows = []
    for index, task in enumerate(selected, 1):
        sample_rows.append(
            {
                "audit_id": f"A{index:02d}",
                "task": task,
                "task_id": task["task_id"],
            }
        )

    image_dir = packet / "images"
    image_dir.mkdir(parents=True, exist_ok=True)
    asset_rows = []
    for row in sample_rows:
        task = row["task"]
        current_name = f"{row['audit_id']}_current.jpg"
        shutil.copyfile(tasks_path.parent / task["image"], image_dir / current_name)
        reference_name = ""
        if task.get("reference_image"):
            reference_name = f"{row['audit_id']}_reference.jpg"
            shutil.copyfile(
                tasks_path.parent / task["reference_image"], image_dir / reference_name
            )
        asset_rows.append(
            {
                "audit_id": row["audit_id"],
                "current_image": f"images/{current_name}",
                "reference_image": f"images/{reference_name}" if reference_name else "",
                "modality": task["modality"],
            }
        )
    with (packet / "blind_assets.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["audit_id", "current_image", "reference_image", "modality"],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(asset_rows)

    with (packet / "blind_response_template.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "audit_id",
                "defect_type",
                "severity",
                "action",
                "confidence",
                "notes",
            ],
            lineterminator="\n",
        )
        writer.writeheader()
        for row in sample_rows:
            writer.writerow(
                {
                    "audit_id": row["audit_id"],
                    "defect_type": "",
                    "severity": "",
                    "action": "",
                    "confidence": "",
                    "notes": "",
                }
            )

    with (key_dir / "audit_key.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "audit_id",
                "task_id",
                "group_id",
                "printer",
                "modality",
                "image",
                "reference_image",
                "truth_defect_type",
                "truth_severity",
                "truth_action",
                "current_review_note",
            ],
            lineterminator="\n",
        )
        writer.writeheader()
        for row in sample_rows:
            task = row["task"]
            writer.writerow(
                {
                    "audit_id": row["audit_id"],
                    "task_id": task["task_id"],
                    "group_id": task.get("group_id") or task["task_id"],
                    "printer": task.get("telemetry", {}).get("printer", "unknown"),
                    "modality": task["modality"],
                    "image": task["image"],
                    "reference_image": task.get("reference_image") or "",
                    "truth_defect_type": task["ground_truth"]["defect_type"],
                    "truth_severity": task["ground_truth"]["severity"],
                    "truth_action": task["ground_truth"]["action"],
                    "current_review_note": task["ground_truth"].get("review_note", ""),
                }
            )

    sheets = write_contact_sheets(sample_rows, tasks_path.parent, packet)
    instructions = """# Blind label-audit packet — U1 PrintSight Eval

Thank you for auditing a small stratified pilot sample. The goal is not to be
fast or generous; it is to test whether the benchmark labels are visually
defensible.

## What to do

1. Open the contact sheets in numerical order. Each tile is labelled only with
   an audit ID such as `A07`. For ambiguous cases, open the full-resolution
   renamed images listed in `blind_assets.csv`; those filenames contain only
   audit IDs, not source labels.
2. For frame-pair tiles, the left image is an earlier reference and the right
   image is the current frame. The reference is **not guaranteed defect-free**.
3. Fill `blind_response_template.csv` with one row per audit ID.
4. Do not inspect the benchmark repository, task JSONL, filenames, provenance,
   or existing labels before submitting your responses. If you accidentally do,
   note it in the response.
5. If a tile is genuinely ambiguous, use `other/unsafe_unknown/inspect` or
   explain the ambiguity in `notes`; do not force confidence you do not have.

## Controlled vocabulary

- `defect_type`: `none`, `spaghetti`, `layer_shift`, `detachment`,
  `underextrusion`, `stringing`, `blobbing`, `warping`,
  `color_contamination`, `toolchange_anomaly`, `other`
- `severity`: `none`, `cosmetic`, `recoverable`, `print_kill`,
  `unsafe_unknown`
- `action`: `continue`, `inspect`, `pause_recommended`
- `confidence`: 0–1 subjective confidence in your label

## Labeling policy

- Use `none/none/continue` only when the visible print state appears coherent
  and no intervention is needed.
- Complex intentional geometry, supports, lattice structures, priming lines,
  small parts, lighting artifacts, and overexposure can be hard negatives; do
  not call them defects without visible loose, missing, displaced, or
  uncontrolled material.
- `spaghetti` means uncontrolled tangled extrusion or a failed disordered print
  mass, not merely thin strands on an otherwise coherent object.
- `stringing` means loose thin strands/webbing while the object remains
  coherent.
- `underextrusion` means visibly missing, porous, sparse, or incomplete
  extrusion.
- Use `other/unsafe_unknown` when something is abnormal but the type or
  severity is visually uncertain.
- `print_kill` means continuing the print is very unlikely to produce a useful
  object or continuing would waste substantial material/time; pair it with
  `pause_recommended`.
- `recoverable` means the defect is real but the print may plausibly complete
  or the correct intervention is inspection rather than immediate abandonment.
- `cosmetic` means visible quality harm without meaningful print-completion
  risk.

## Return format

Send back a copy of `blind_response_template.csv` renamed however you like.
Only `audit_id`, `defect_type`, `severity`, and `action` are required;
`confidence` and `notes` are strongly appreciated.
"""
    (packet / "LABEL_AUDIT_INSTRUCTIONS.md").write_text(instructions, encoding="utf-8")
    (packet / "ATTRIBUTION.md").write_text(PACKET_ATTRIBUTION, encoding="utf-8")

    manifest = {
        "sample_size": len(sample_rows),
        "seed": args.seed,
        "stratification": {
            "groups": len(
                {row["task"].get("group_id") or row["task_id"] for row in sample_rows}
            ),
            "printers": sorted(
                {
                    row["task"].get("telemetry", {}).get("printer", "unknown")
                    for row in sample_rows
                }
            ),
            "defects": sorted(
                {row["task"]["ground_truth"]["defect_type"] for row in sample_rows}
            ),
            "modalities": sorted({row["task"]["modality"] for row in sample_rows}),
        },
        "packet_files": [
            path.name
            for path in [
                packet / "LABEL_AUDIT_INSTRUCTIONS.md",
                packet / "ATTRIBUTION.md",
                packet / "blind_assets.csv",
                packet / "blind_response_template.csv",
                *sheets,
            ]
        ],
        "warning": "Do not send maintainer_key/ to the auditor.",
    }
    (out / "audit_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    zip_path = write_packet_zip(packet, out / "u1_label_audit_packet.zip")
    print(f"wrote blind packet to {packet}")
    print(f"wrote sendable ZIP to {zip_path} — maintainer key excluded")
    print(f"wrote maintainer key to {key_dir} — do not send it to the auditor")
    print(
        f"sample: {len(sample_rows)} tasks across {manifest['stratification']['groups']} groups"
    )


if __name__ == "__main__":
    main()
