#!/usr/bin/env python3
"""Generate labelled contact sheets for human audit of the seed corpus."""

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from u1_printsight.io import load_jsonl

ROOT = Path(__file__).resolve().parent
TASKS = ROOT / "tasks/seed/tasks.jsonl"
OUT = ROOT / "results/audit_sheets"
THUMB_W = 320
THUMB_H = 180
COLS = 4
PER_SHEET = 16
COLORS = {
    "none": (120, 220, 120),
    "recoverable": (255, 210, 80),
    "print_kill": (255, 100, 100),
    "unsafe_unknown": (255, 130, 220),
}


def make_sheets(tasks):
    OUT.mkdir(parents=True, exist_ok=True)
    font = ImageFont.load_default()
    files = []
    for sheet_index in range(math.ceil(len(tasks) / PER_SHEET)):
        batch = tasks[sheet_index * PER_SHEET : (sheet_index + 1) * PER_SHEET]
        rows = math.ceil(len(batch) / COLS)
        cell_h = THUMB_H + 34
        sheet = Image.new("RGB", (COLS * THUMB_W, rows * cell_h), (22, 22, 22))
        draw = ImageDraw.Draw(sheet)
        for index, task in enumerate(batch):
            image_path = ROOT / "tasks/seed" / task["image"]
            image = Image.open(image_path).convert("RGB")
            image.thumbnail((THUMB_W, THUMB_H))
            x = (index % COLS) * THUMB_W
            y = (index // COLS) * cell_h
            sheet.paste(
                image,
                (x + (THUMB_W - image.width) // 2, y + (THUMB_H - image.height) // 2),
            )
            truth = task["ground_truth"]
            color = COLORS.get(truth["severity"], (255, 255, 100))
            label = f"{task['task_id']}  {truth['defect_type']} / {truth['severity']} / {truth['action']}"
            detail = f"{Path(task['image']).name}  group={task['group_id']}  printer={task['telemetry'].get('printer')}"
            draw.rectangle(
                (x, y + THUMB_H, x + THUMB_W - 1, y + cell_h - 1), fill=(28, 28, 28)
            )
            draw.rectangle((x, y + THUMB_H, x + 5, y + cell_h - 1), fill=color)
            draw.text((x + 9, y + THUMB_H + 4), label, fill=color, font=font)
            draw.text(
                (x + 9, y + THUMB_H + 18), detail, fill=(190, 190, 190), font=font
            )
        filename = f"audit_sheet_{sheet_index + 1:02d}.jpg"
        dest = OUT / filename
        sheet.save(dest, quality=88)
        files.append(
            {
                "file": f"results/audit_sheets/{filename}",
                "tasks": [task["task_id"] for task in batch],
                "width": sheet.width,
                "height": sheet.height,
            }
        )
    manifest = {
        "task_file": "tasks/seed/tasks.jsonl",
        "purpose": "human review of current pilot labels; labels are shown intentionally",
        "sheets": files,
    }
    (OUT / "audit_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return files


def main():
    tasks = load_jsonl(TASKS)
    files = make_sheets(tasks)
    print(f"wrote {len(files)} audit sheets to {OUT}")


if __name__ == "__main__":
    main()
