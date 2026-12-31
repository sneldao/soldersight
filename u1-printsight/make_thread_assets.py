"""Render standalone X/Twitter thread images from the six public low-detail runs.

Same inputs, grader and visual language as make_kaggle_notebook.py — the
figures here are re-plated for 1600px-wide social images, not embedded in a
notebook. Offline; no inference or image access required.
"""

import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

from u1_printsight.grader import grade_rows
from u1_printsight.io import load_jsonl

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results" / "thread"
RUNS = {
    "Sonnet 5.6": "claude-sonnet-5-6-neon",
    "Gemini 4 Neon": "gemini-4-neon-neon",
    "GPT-6.2 Astra": "gpt-6-2-astra-neon",
    "Opus 5.6": "claude-opus-5-6-neon",
    "Nemotron 3.5": "nemotron-nebius",
    "GLM 5.3 Flash": "glm-flash-nebius",
}

ink, paper, gray, rule = "#102b38", "#faf8f2", "#455e69", "#d6dedb"
teal, red, orange, mint = "#00756a", "#ac3a1e", "#ff8656", "#85e2c0"
mono = "DejaVu Sans Mono"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "text.color": ink,
        "axes.labelcolor": ink,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.facecolor": paper,
        "xtick.color": gray,
        "ytick.color": gray,
        "figure.facecolor": paper,
        "figure.dpi": 160,
        "savefig.facecolor": "auto",
    }
)


def load_data():
    tasks = load_jsonl(ROOT / "tasks/seed/tasks.jsonl")
    report = json.loads((ROOT / "results/seed_frontier_report.json").read_text())
    task_ids = {t["task_id"] for t in tasks}
    assert len(task_ids) == len(tasks) == 61
    groups = {t["task_id"]: t["group_id"] for t in tasks}
    data = {}
    for name, slug in RUNS.items():
        rows = load_jsonl(ROOT / f"results/seed_{slug}_predictions.jsonl")
        model = rows[0]["model"]
        assert len(rows) == 61 and {r["task_id"] for r in rows} == task_ids
        graded = grade_rows(tasks, rows)
        assert graded["metrics"] == report[model]
        by_group = defaultdict(list)
        for row in graded["rows"]:
            by_group[groups[row["task_id"]]].append(row["exact_correct"])
        histogram = Counter((sum(g), len(g)) for g in by_group.values())
        matrix = graded["metrics"]["action_confusion"]
        actions = ("continue", "inspect", "pause_recommended")
        data[name] = {
            "groups": sorted((k, n, c) for (k, n), c in histogram.items()),
            "actions": [[matrix[a].get(b, 0) for b in actions] for a in actions],
            "alarms": sum(r["false_alarm"] for r in graded["rows"]),
            "misses": sum(r["missed_print_kill"] for r in graded["rows"]),
            "exact": graded["metrics"]["exact_accuracy"],
            "macro": graded["metrics"]["per_group"]["macro_exact_accuracy"],
            "action": graded["metrics"]["action_accuracy"],
        }
    return data


def plate(index, title, height):
    fig = plt.figure(figsize=(10, height))
    fig.text(
        0.035, 1 - 0.36 / height, index, family=mono, color=red, weight="bold", size=12
    )
    fig.text(0.035, 1 - 0.81 / height, title, size=18, weight="bold")
    return fig


def hero():
    fig = plt.figure(figsize=(10, 3.4), facecolor=ink)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 100), ylim=(0, 34))
    ax.axis("off")
    for x in range(60, 101, 3):
        ax.plot([x, x], [0, 34], lw=0.45, color="#224353", zorder=0)
    for y in range(0, 34, 3):
        ax.plot([60, 100], [y, y], lw=0.45, color="#224353", zorder=0)
    ax.text(
        4,
        28.5,
        "PRINTSIGHT    /    YEAR IN REVIEW    2026 → 2027",
        family=mono,
        color=mint,
        weight="bold",
    )
    ax.text(4, 20.8, "The year AI started", color=paper, fontsize=27, weight="bold")
    ax.text(4, 14.9, "watching machines.", color=paper, fontsize=27, weight="bold")
    ax.text(
        4,
        6.5,
        "6 MODELS   /   61 TASKS   /   366 GRADED DECISIONS",
        family=mono,
        color=paper,
    )
    ax.plot([63, 97], [4, 4], color=paper, lw=2.5)
    for layer in range(9):
        y = 6.2 + layer * 1.0
        ax.plot([68, 83], [y, y], color=mint, lw=4.8, solid_capstyle="round")
    ax.add_patch(Rectangle((70, 27.5), 11, 6, facecolor=paper))
    ax.add_patch(
        Polygon([(70, 26.5), (81, 26.5), (77, 22.5), (74, 22.5)], color=orange)
    )
    for x in (72, 74, 76, 78):
        ax.plot([x, x], [28.5, 33.5], lw=1.8, color=gray)
    t = [i / 1000 for i in range(1001)]
    xs = [
        75.5 + 16 * u + 5 * math.sin(10 * math.pi * u) * math.sin(math.pi * u)
        for u in t
    ]
    ys = [
        16.5 + 4 * math.sin(7 * math.pi * u) * math.sin(math.pi * u) - 9 * u**5
        for u in t
    ]
    ax.plot([75.5] + xs, [22.5] + ys, color=orange, lw=2.2, solid_capstyle="round")
    fig.savefig(OUT / "thread_hero.png", dpi=160)
    plt.close(fig)


def interventions(data):
    models = list(data)
    fig = plate("02   /   INTERVENTIONS", "Two ways to be wrong", 5.6)
    ax = fig.add_axes([0.035, 0.06, 0.93, 0.75], xlim=(0, 100), ylim=(-1.75, 7))
    ax.axis("off")
    for x, key, n, title, color in [
        (24, "alarms", 34, "False alarms", teal),
        (69, "misses", 23, "Missed pauses", red),
    ]:
        ax.text(x, 6.35, title, weight="bold", color=color, size=14)
        for i, m in enumerate(models):
            y, count = 5.3 - i, data[m][key]
            if x == 24:
                ax.text(0, y, m, weight="bold", va="center")
            ax.text(x, y, f"{count}/{n}", family=mono, va="center")
            for j in range(n):
                ax.add_patch(
                    Rectangle(
                        (x + 7 + j * 0.92, y - 0.23),
                        0.64,
                        0.46,
                        color=color if j < count else rule,
                        lw=0,
                    )
                )
    ax.axhline(-0.45, color=ink, lw=1)
    ax.text(
        0,
        -1.32,
        "EACH MARK = ONE TASK   /   FILLED = ERROR   /   ORDER NOT TEMPORAL",
        family=mono,
        color=gray,
        size=11,
    )
    fig.savefig(OUT / "thread_interventions.png", dpi=160)
    plt.close(fig)


def crossover(data):
    models = list(data)
    extra_pause, skipped_inspection = 4, 2

    def loss(summary, miss_price):
        prices = [
            (0, 1, extra_pause),
            (skipped_inspection, 0, extra_pause),
            (miss_price, miss_price, 0),
        ]
        return sum(
            n * price
            for row, costs in zip(summary["actions"], prices)
            for n, price in zip(row, costs)
        )

    a, b = models[:2]
    tie = loss(data[b], 0) - loss(data[a], 0)
    assert math.isclose(loss(data[a], tie), loss(data[b], tie))
    limit = 20
    fig = plate("03   /   COST LAB", "The ranking flips when you price the errors", 5.0)
    ax = fig.add_axes([0.09, 0.17, 0.55, 0.55])
    for m, color in [(a, teal), (b, red)]:
        ax.plot(
            [0, limit],
            [loss(data[m], x) for x in [0, limit]],
            label=m,
            color=color,
            lw=3,
        )
    ax.scatter(
        tie,
        loss(data[b], tie),
        s=190,
        facecolors="none",
        edgecolors=ink,
        lw=1.8,
        zorder=5,
    )
    ax.annotate(
        f"tie at {tie:g}",
        xy=(tie, loss(data[b], tie)),
        xytext=(tie + 1.2, loss(data[b], tie) + 3.5),
        family=mono,
        size=11,
        arrowprops=dict(arrowstyle="-", color=gray),
    )
    ax.set(
        xlim=(0, limit),
        ylabel="Loss over 61 tasks",
        xlabel="Cost of one missed pause (units of one false alarm)",
    )
    ax.set_ylim(bottom=0)
    ax.legend(
        ncol=2,
        frameon=False,
        loc="lower left",
        bbox_to_anchor=(-0.03, 1.0),
        fontsize=11,
    )
    ax.grid(axis="y", color=rule)
    ax.tick_params(length=0, pad=6)
    ax2 = fig.add_axes([0.70, 0.17, 0.27, 0.60], xlim=(0, 1), ylim=(0, 1))
    ax2.axis("off")
    ax2.add_patch(Rectangle((0, 0), 1, 1, facecolor=ink))
    ax2.text(
        0.08,
        0.90,
        "HOW TO READ THIS",
        family=mono,
        color=mint,
        weight="bold",
        size=10.5,
    )
    for i, line in enumerate(
        [
            "One unit = one",
            "unnecessary inspection.",
            "",
            "Below the tie, Sonnet",
            "costs less. Above it,",
            "Gemini wins.",
            "",
            "The best model costs",
            "you least — it is not",
            "the one with the best",
            "accuracy.",
        ]
    ):
        ax2.text(0.08, 0.78 - i * 0.068, line, color=paper, size=10.5)
    fig.savefig(OUT / "thread_crossover.png", dpi=160)
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    data = load_data()
    hero()
    interventions(data)
    crossover(data)
    print("saved:", *(p.name for p in sorted(OUT.glob("*.png"))))


if __name__ == "__main__":
    main()
