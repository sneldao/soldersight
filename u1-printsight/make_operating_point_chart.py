#!/usr/bin/env python3
"""Generate the operating-point chart for articles/sharing.

Scatter of false-alarm rate (x) vs missed print-kill rate (y) per model,
from a graded report JSON. Bottom-left is the deployable zone.

Usage:
    .venv/bin/python make_operating_point_chart.py \
        --report results/seed_frontier_report.json \
        --out results/operating_point_chart.png
"""

import argparse
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY = "#1b2a4a"
ORANGE = "#e8762d"
OFFWHITE = "#faf6ef"
GREY = "#8a8f98"

LABELS = {
    "nvidia/Nemotron-3.5-Super-VL": "Nemotron Super-VL",
    "zai-org/GLM-5.3-Flash": "GLM-5.3-Flash",
    "claude-opus-5-6": "Claude Opus 5.6",
    "claude-sonnet-5-6": "Claude Sonnet 5.6",
    "gemini-4-neon": "Gemini 4 Neon",
    "gpt-6-2-astra": "GPT-6.2 Astra",
}

TIER = {
    "nvidia/Nemotron-3.5-Super-VL": "mid",
    "zai-org/GLM-5.3-Flash": "mid",
    "claude-opus-5-6": "frontier",
    "claude-sonnet-5-6": "frontier",
    "gemini-4-neon": "frontier",
    "gpt-6-2-astra": "frontier",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    data = json.load(open(args.report))
    if isinstance(data, dict) and "models" in data:
        rows = data["models"]
    elif isinstance(data, dict):
        rows = [dict(v, model=k) for k, v in data.items()]
    else:
        rows = data

    points = []
    for r in rows:
        model = r.get("model")
        if model not in LABELS:
            continue
        metrics = r.get("metrics", r)
        fa = metrics.get("false_alarm_rate", metrics.get("false_alarm"))
        mk = metrics.get("missed_print_kill_rate", metrics.get("missed_print_kill"))
        acc = metrics.get("exact_accuracy", metrics.get("exact_acc"))
        if fa is None or mk is None:
            continue
        points.append({"model": model, "fa": float(fa), "mk": float(mk), "acc": acc})

    if not points:
        raise SystemExit("no plottable models found in report json")

    fig, ax = plt.subplots(figsize=(9.5, 6.2), facecolor=OFFWHITE)
    ax.set_facecolor(OFFWHITE)

    # deployable zone shading (bottom-left)
    ax.axvspan(-0.01, 0.05, color="#dfe9dd", alpha=0.6, zorder=0)
    ax.axhspan(-0.01, 0.05, color="#dfe9dd", alpha=0.3, zorder=0)

    for p in points:
        frontier = TIER[p["model"]] == "frontier"
        color = NAVY if frontier else ORANGE
        ax.scatter(
            p["fa"],
            p["mk"],
            s=340,
            color=color,
            alpha=0.88 if frontier else 0.75,
            edgecolors="white",
            linewidths=1.6,
            zorder=3,
        )

    # labels: manual placements, leader lines where points cluster tightly
    # value = (label_x, label_y, use_leader_line)
    placements = {
        "claude-opus-5-6": (0.075, 0.058, True),
        "claude-sonnet-5-6": (0.008, 0.088, True),
        "gpt-6-2-astra": (0.045, 0.012, True),
        "gemini-4-neon": (0.006, -0.014, False),
        "nvidia/Nemotron-3.5-Super-VL": (0.004, 0.008, False),
        "zai-org/GLM-5.3-Flash": (-0.052, 0.012, False),
    }
    for p in points:
        dx, dy, leader = placements.get(p["model"], (0.005, 0.008, False))
        if leader:
            ax.annotate(
                LABELS[p["model"]],
                xy=(p["fa"], p["mk"]),
                xytext=(p["fa"] + dx, p["mk"] + dy),
                fontsize=10.5,
                color=NAVY,
                fontweight="bold" if TIER[p["model"]] == "frontier" else "normal",
                arrowprops=dict(arrowstyle="-", color=GREY, linewidth=0.9),
                zorder=4,
            )
        else:
            ax.annotate(
                LABELS[p["model"]],
                (p["fa"] + dx, p["mk"] + dy),
                fontsize=10.5,
                color=NAVY,
                fontweight="bold" if TIER[p["model"]] == "frontier" else "normal",
                zorder=4,
            )

    ax.set_xlabel(
        "False alarm rate — healthy prints paused (lower is better)",
        fontsize=11.5,
        color=NAVY,
    )
    ax.set_ylabel(
        "Missed print-kill rate — real failures passed as fine (lower is better)",
        fontsize=11.5,
        color=NAVY,
    )
    ax.set_title(
        "The operating point is the product\n61-task deterministic pilot, low-detail frames, temperature 0",
        fontsize=13.5,
        color=NAVY,
        fontweight="bold",
        loc="left",
    )

    ax.set_xlim(-0.015, max(0.22, max(p["fa"] for p in points) + 0.06))
    ax.set_ylim(-0.02, max(0.26, max(p["mk"] for p in points) + 0.04))
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0%}")
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0%}")
    ax.grid(True, color="#e2ddd2", linewidth=0.8, zorder=1)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax.spines[spine].set_color(GREY)
    ax.tick_params(colors=GREY)

    # tier legend
    ax.scatter([], [], s=200, color=NAVY, label="frontier (2026 flagship)")
    ax.scatter([], [], s=200, color=ORANGE, alpha=0.75, label="mid-tier open VLMs")
    ax.legend(loc="upper right", frameon=False, fontsize=10)

    ax.annotate(
        "deployable zone",
        xy=(0.002, 0.235),
        fontsize=9,
        color="#4a7a4f",
        style="italic",
    )

    plt.tight_layout()
    plt.savefig(args.out, dpi=170, facecolor=OFFWHITE)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
