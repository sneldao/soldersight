"""Offline deterministic baselines."""

import time

from PIL import Image, ImageChops

DEFAULT_CHANGE_THRESHOLD = 24
INSPECT_RATIO = 0.015
PAUSE_RATIO = 0.12


def constant_prediction(
    task, defect_type="none", severity="none", action="continue", confidence=1.0
):
    return {
        "task_id": task["task_id"],
        "model": "constant-continue",
        "defect_type": defect_type,
        "severity": severity,
        "action": action,
        "confidence": confidence,
        "evidence": "constant baseline: always continue",
    }


def image_difference(
    current_path, reference_path, change_threshold=DEFAULT_CHANGE_THRESHOLD
):
    """Return mean absolute difference and changed-pixel ratio for two images."""
    current = Image.open(current_path).convert("L")
    reference = Image.open(reference_path).convert("L")
    if current.size != reference.size:
        current = current.resize(reference.size)
    diff = ImageChops.difference(current, reference)
    histogram = diff.histogram()
    total = diff.width * diff.height
    changed = sum(histogram[change_threshold + 1 :])
    mean_abs = sum(i * count for i, count in enumerate(histogram)) / total
    return {
        "mean_abs_diff": mean_abs,
        "changed_pixel_ratio": changed / total,
        "change_threshold": change_threshold,
    }


def image_diff_prediction(
    task, base_dir, inspect_ratio=INSPECT_RATIO, pause_ratio=PAUSE_RATIO
):
    reference = task.get("reference_image")
    if not reference:
        return {
            "task_id": task["task_id"],
            "model": "image-diff",
            "defect_type": "none",
            "severity": "none",
            "action": "continue",
            "confidence": 0.05,
            "evidence": "no reference image; image-diff baseline defaults to continue at very low confidence",
        }

    stats = image_difference(base_dir / task["image"], base_dir / reference)
    ratio = stats["changed_pixel_ratio"]
    if ratio >= pause_ratio:
        defect_type, severity, action = "other", "print_kill", "pause_recommended"
        confidence = 0.85
    elif ratio >= inspect_ratio:
        defect_type, severity, action = "other", "unsafe_unknown", "inspect"
        confidence = 0.65
    else:
        defect_type, severity, action = "none", "none", "continue"
        confidence = 0.8
    return {
        "task_id": task["task_id"],
        "model": "image-diff",
        "defect_type": defect_type,
        "severity": severity,
        "action": action,
        "confidence": confidence,
        "evidence": f"changed pixel ratio {ratio:.4f}, mean abs diff {stats['mean_abs_diff']:.2f}",
        "baseline_stats": stats,
    }


def run_baseline(tasks, base_dir, name):
    rows = []
    for task in tasks:
        start = time.perf_counter()
        if name == "constant-continue":
            row = constant_prediction(task)
        elif name == "image-diff":
            row = image_diff_prediction(task, base_dir)
        else:
            raise ValueError(f"unknown baseline: {name}")
        row["latency_ms"] = round((time.perf_counter() - start) * 1000, 3)
        row["cost_usd"] = 0.0
        rows.append(row)
    return rows
