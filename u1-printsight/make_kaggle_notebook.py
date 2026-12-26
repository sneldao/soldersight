"""Build the offline PrintSight notebook from the six public low-detail runs.

Run with Python and nbformat installed, then `ruff format kaggle/printsight.ipynb`
using the repo's pinned hook. No inference or image access required.
"""

import json
from collections import Counter, defaultdict
from math import fsum
from pathlib import Path
from textwrap import dedent

import nbformat as nb

from u1_printsight.grader import grade_rows
from u1_printsight.io import load_jsonl

ROOT = Path(__file__).resolve().parent
REVISION = "7bdb3886c2cb331f14830952a3d27a57c1271590"
PUBLIC = f"https://github.com/sneldao/soldersight/tree/{REVISION}/u1-printsight"
RUNS = {
    "Sonnet 5.6": "claude-sonnet-5-6-neon",
    "Gemini 4 Neon": "gemini-4-neon-neon",
    "GPT-6.2 Astra": "gpt-6-2-astra-neon",
    "Opus 5.6": "claude-opus-5-6-neon",
    "Nemotron 3.5": "nemotron-nebius",
    "GLM 5.3 Flash": "glm-flash-nebius",
}


def snapshot():
    tasks = load_jsonl(ROOT / "tasks/seed/tasks.jsonl")
    report = json.loads((ROOT / "results/seed_frontier_report.json").read_text())
    task_ids = {t["task_id"] for t in tasks}
    assert len(task_ids) == len(tasks) == 61
    summaries, checks = {}, {}
    critical_groups = {
        t["group_id"] for t in tasks if t["ground_truth"]["severity"] == "print_kill"
    }
    groups = {t["task_id"]: t["group_id"] for t in tasks}
    actions = ("continue", "inspect", "pause_recommended")
    for name, slug in RUNS.items():
        rows = load_jsonl(ROOT / f"results/seed_{slug}_predictions.jsonl")
        model = rows[0]["model"]
        assert all(
            r["model"] == model and r["settings"]["image_detail"] == "low" for r in rows
        )
        assert len(rows) == 61 and {r["task_id"] for r in rows} == task_ids
        graded = grade_rows(tasks, rows)
        scores = graded["metrics"]
        assert scores == report[model] and scores["n_scored"] == 61
        # Publish counts, not source annotations, identifiers or model text.
        by_group = defaultdict(list)
        conf = {True: [], False: []}
        for row in graded["rows"]:
            by_group[groups[row["task_id"]]].append(row["exact_correct"])
            conf[row["exact_correct"]].append(row["confidence"])
        histogram = Counter((sum(g), len(g)) for g in by_group.values())
        matrix = scores["action_confusion"]
        summaries[name] = {
            "groups": sorted((k, n, count) for (k, n), count in histogram.items()),
            "actions": [[matrix[a].get(b, 0) for b in actions] for a in actions],
            "alarms": sum(r["false_alarm"] for r in graded["rows"]),
            "misses": sum(r["missed_print_kill"] for r in graded["rows"]),
            "confidence_sums": [fsum(conf[k]) for k in (True, False)],
        }
        checks[name] = (
            scores["exact_accuracy"],
            scores["action_accuracy"],
            scores["false_alarm_rate"],
            scores["missed_print_kill_rate"],
            scores["per_group"]["macro_exact_accuracy"],
            scores["confidence"]["mean_when_exactly_correct"],
            scores["confidence"]["mean_when_wrong"],
        )

    return "\n".join(
        [
            "# Counts from 366 graded predictions. See the scoring key above.",
            f"critical_group_count = {len(critical_groups)}",
            f"data = {summaries!r}",
            "models = list(data)",
            "expected = {",
            *(f"    {k!r}: {v!r}," for k, v in checks.items()),
            "}",
        ]
    )


def build():
    cells = []

    def md(text):
        cells.append(nb.v4.new_markdown_cell(dedent(text).strip()))

    def code(text):
        cells.append(nb.v4.new_code_cell(dedent(text).strip()))

    md(f"""
    # When 92% accuracy isn't enough
    **Six vision models, one 3D printer dilemma: would you let the next layer print?**

    Imagine two smoke detectors. One interrupts breakfast every time you make
    toast. The other stays quiet when the pan catches fire. A single accuracy
    score won't tell you which one you bought.

    On our pilot, the model with **56/61 exact answers** missed a required pause.
    Another got **53/61** but caught every required pause. Why not just pick the second?
    Four tasks needing inspection complicate the story.

    **Run all** on CPU, offline. Edit the three prices in section 3 to try your own
    tradeoff. No API keys, new model calls or images. This recomputes the scores
    from aggregate counts, not individual labels. It does not control hardware.

    [Public task card]({PUBLIC}/DATASET_CARD.md) · [Saved runs]({PUBLIC}/results) ·
    [Original grader]({PUBLIC}/u1_printsight/grader.py)
    """)
    md("""
    ## 1 / What did the models actually say?
    Each of 61 tasks shows one frame or a frame pair. The pilot label is a triple:
    **defect type, severity, action**. A wrong type loses exact credit even when
    the action is right. We also average exact scores within each source group
    and then give all 42 groups equal weight.

    The original grader scored 366 predictions. In the next cell, `groups`
    lists (exact answers, group size, number of such groups). Each `actions`
    matrix has required actions down the rows and recommended actions across
    the columns, both ordered **continue, inspect, pause**. Confidence sums
    are split into exact matches and errors. `expected` is a cross-check
    against the published report, not an input to the scores.
    """)
    code(snapshot())
    cells[-1].metadata["jupyter"] = {"source_hidden": True}
    code("""
    import math
    import matplotlib.pyplot as plt

    def score(summary):
        groups = summary['groups']
        matrix = summary['actions']
        clean, inspect, kills = map(sum, matrix)
        assert (clean, inspect, kills) == (34, 4, 23)
        n = sum(size * count for _, size, count in groups)
        ng = sum(count for _, _, count in groups)
        assert (n, ng) == (61, 42)
        right = sum(k * count for k, _, count in groups)
        macro = sum(k / size * count for k, size, count in groups) / ng
        actions = sum(row[i] for i, row in enumerate(matrix))
        good, bad = summary['confidence_sums']
        return (right/n, actions/n, summary['alarms']/clean, summary['misses']/kills,
                macro, good/right, bad/(n-right))

    scores = {m: score(data[m]) for m in models}
    print(f"{'Model':16} {'Exact':>7} {'Action':>7} {'Alarms':>8} {'Misses':>8} {'Group exact':>12}")
    for m, values in scores.items():
        assert tuple(round(x, 3) for x in values) == expected[m], m
        exact, action, alarm, miss, macro, *_ = values
        print(f"{m:16} {exact:7.1%} {action:7.1%} {alarm*34:5.0f}/34 {miss*23:5.0f}/23 {macro:11.1%}")
    """)
    md("""
    ## 2 / Toast versus fire
    **False alarm:** on a clean task the model names a defect or recommends
    something other than continuing. This is broader than an unnecessary pause.
    **Missed intervention:** on a print-kill task the model says no defect or
    fails to recommend a pause. Counts below are tasks, not independent incidents.
    """)
    code("""
    ink, teal, red, gold, gray = '#172d40', '#00776f', '#bf4528', '#ac6900', '#536677'
    plt.rcParams.update({'font.size': 11, 'text.color': ink, 'axes.labelcolor': ink,
                         'axes.spines.top': False, 'axes.spines.right': False,
                         'axes.spines.left': False, 'axes.spines.bottom': False,
                         'xtick.color': gray, 'ytick.color': gray, 'figure.dpi': 120})
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.9), layout='constrained')
    for panel, index, total, title, color in [
        (ax, 2, 34, 'False alarms / 34 clean', gold),
        (bx, 3, 23, 'Missed pauses / 23 critical', red)
    ]:
        counts = [round(scores[m][index] * total) for m in models]
        panel.barh(models, counts, height=.48, color=color)
        for i, count in enumerate(counts):
            panel.text(count+.12, i, str(count), va='center', weight='bold')
        panel.set(xlim=(0, 7), xticks=range(7))
        panel.invert_yaxis()
        panel.set_title(title, loc='left', weight='bold', pad=14)
        panel.tick_params(length=0)
        panel.set_axisbelow(True)
        panel.grid(axis='x', color='#e5ebee')
    bx.tick_params(labelleft=False)
    plt.show()

    for m in models[:2]:
        counts = dict(zip(('continue', 'inspect', 'pause'), data[m]['actions'][1]))
        print(m, 'on the four inspect tasks:', counts)
    """)
    md("""
    Gemini's two zeros hide **three wrong actions on four recoverable cases**:
    twice it would pause unnecessarily and once it would continue. Sonnet
    gets three of those four right, but recommends inspection on one print-kill
    task. An inspection request is not a pause.

    ## 3 / Put a price on the wrong action
    Use one unnecessary inspection as the unit. Correct decisions cost zero.
    The defaults are **illustrations, not measured dollars**. Here we charge
    for actions, not for a wrong label that leaves the action unchanged.
    This is why the alarm chart alone cannot price a deployment.

    | Needed / recommended | Continue | Inspect | Pause |
    |:---|---:|---:|---:|
    | Continue | 0 | 1 | Extra pause |
    | Inspect | Skipped inspection | 0 | Extra pause |
    | Pause | Missed pause | Missed pause | 0 |
    """)
    code("""
    # Change these prices, then run this cell again.
    extra_pause = 4
    skipped_inspection = 2
    missed_pause = 12
    assert all(math.isfinite(x) and x >= 0 for x in (extra_pause, skipped_inspection, missed_pause))

    def loss(summary, miss_price):
        prices = [(0, 1, extra_pause), (skipped_inspection, 0, extra_pause),
                  (miss_price, miss_price, 0)]
        return sum(n * price for row, costs in zip(summary['actions'], prices)
                   for n, price in zip(row, costs))

    costs = {m: loss(data[m], missed_pause) for m in models}
    print('Loss across this mix of 61 tasks (lower is better):')
    for m in sorted(models, key=costs.get):
        print(f'{m:16} {costs[m]:6.2f}')

    # Separate lines show the two models in the opening dilemma.
    tie = loss(data[models[1]], 0) - loss(data[models[0]], 0)
    assert math.isclose(loss(data[models[0]], tie), loss(data[models[1]], tie))
    limit = max(20, 1.2 * missed_pause, 1.3 * tie)
    fig, ax = plt.subplots(figsize=(9, 4.2), layout='constrained')
    for m, color in zip(models[:2], (teal, red)):
        ax.plot([0, limit], [loss(data[m], x) for x in [0, limit]], label=m, color=color, lw=3)
        ax.scatter(missed_pause, costs[m], s=75, color=color, zorder=3)
    ax.axvline(missed_pause, color=gray, ls=':', label='Your price')
    ax.set(xlim=(0, limit), xlabel='Price of one missed pause (inspection units)',
           ylabel='Loss over 61 tasks')
    ax.set_ylim(bottom=0)
    ax.set_title(f'The two costs cross at {tie:g} inspection units', loc='left', weight='bold')
    ax.legend(frameon=False, loc='upper left')
    ax.grid(axis='y', color='#e5ebee')
    plt.show()
    """)
    md("""
    With the defaults, Sonnet costs **2 + the missed-pause price** and Gemini
    costs **2 + two extra pauses = 10**. At eight they tie. Below eight
    Sonnet costs less; above eight Gemini does. This is a replay of the pilot
    mix, not a per-hour forecast. A farm with far fewer failures, repeated
    observations of the same print or different intervention rules needs its own mix.

    ## 4 / Would a confidence cutoff help?
    Compare a model's mean stated confidence on exact matches with its mean
    on mistakes. These means describe separation, not calibration or the
    performance of a particular cutoff.
    """)
    code("""
    fig, ax = plt.subplots(figsize=(9, 4.5), layout='constrained')
    for i, m in enumerate(models):
        right, wrong = scores[m][-2:]
        ax.plot([wrong, right], [i, i], lw=3, color='#cad4db')
        for x, color, label in [(wrong, red, 'Wrong'), (right, teal, 'Exact')]:
            ax.scatter(x, i, s=85, color=color, label=label if i == 0 else None, zorder=3)
        ax.text(.955, i, f'{61-round(61*scores[m][0])} errors', va='center', color=gray)
    ax.set(yticks=range(len(models)), yticklabels=models, xlim=(.60, 1.035),
           xticks=[.60, .70, .80, .90, 1], xlabel='Mean stated confidence (zoomed axis)')
    ax.set_ylim(len(models)-.5, -1)
    ax.tick_params(length=0)
    ax.legend(ncol=2, loc='upper left', frameon=False)
    ax.set_title('Even wrong answers can sound certain', loc='left', weight='bold')
    ax.grid(axis='x', color='#e5ebee')
    plt.show()
    """)
    md("""
    ## 5 / Zero misses is a sample, not a guarantee
    Suppose each trial were independent with the same miss probability `p`.
    Then the chance of observing no misses in `n` trials is `(1-p)**n`.
    Solve for the rate where that probability is 5%.
    """)
    code("""
    for n in (23, 100, 300):
        upper = 1 - .05**(1/n)
        print(f'0/{n}: one-sided 95% upper bound under independence = {upper:.2%}')
    print('Source groups represented among the 23 critical tasks:', critical_group_count)
    """)
    md(f"""
    **The independence assumption fails here.** Four U1 positives came from
    one incident. A source group is not guaranteed to be an independent run
    either. The calculation is illustrative, not a confidence bound on this
    printer. All critical tasks are spaghetti, and the four recoverable cases
    are underextrusion. Labels are pilot judgments, not an independent expert panel.

    My next test would hold out entire print runs and reveal frames in time
    order. A monitor should interrupt the right print *before* the damage
    spreads, without stopping a healthy one just because its geometry looks odd.
    What would a missed pause cost relative to a needless inspection in your shop?

    ### Sources and reuse
    [PrintSight v0.2]({PUBLIC}) · [Report]({PUBLIC}/results/seed_frontier_report.md) ·
    [Row attribution]({PUBLIC}/tasks/seed/ATTRIBUTION.md).
    Public low-detail runs: Claude Sonnet and Opus 5.6, Gemini 4 Neon and
    GPT-6.2 Astra via Neon; Nemotron-3.5-Super-VL and GLM-5.3-Flash via Nebius.
    These are separate hosted runs, not a controlled latency comparison.

    No images, frame labels, individual model responses or private holdout
    examples are included. The original evaluation used frames from the
    [Alex Ultra collection](https://huggingface.co/datasets/Alex-Ultra/3d-cli-print-monitoring-frames/tree/4e51f01634fd54ff2a70c9d4158d6e461da83eff).
    `seed-u1` source: Alex Ultra, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
    `seed-skz`: Das Kunststoff-Zentrum (SKZ), project 16IS23050B, via Alex Ultra,
    [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). SKZ-derived
    annotations in the source repository remain CC BY-SA 4.0. The notebook's
    code license does not replace those terms.
    """)
    for i, cell in enumerate(cells):
        cell.id = f"printsight-{i:02}"
    return nb.v4.new_notebook(
        cells=cells,
        metadata={
            "kernelspec": {
                "name": "python3",
                "display_name": "Python 3",
                "language": "python",
            }
        },
    )


if __name__ == "__main__":
    nb.write(build(), ROOT / "kaggle/printsight.ipynb")
