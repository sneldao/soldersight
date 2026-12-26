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

    def code(text, *, visible=False):
        metadata = (
            {}
            if visible
            else {
                "_kg_hide-input": True,
                "jupyter": {"source_hidden": True},
            }
        )
        cells.append(nb.v4.new_code_cell(dedent(text).strip(), metadata=metadata))

    code("""
    import math
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Rectangle

    ink, paper, gray, rule = '#102b38', '#faf8f2', '#455e69', '#d6dedb'
    teal, red, orange, mint = '#00756a', '#ac3a1e', '#ff8656', '#85e2c0'
    mono = 'DejaVu Sans Mono'
    plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':12, 'text.color':ink,
                         'axes.labelcolor':ink, 'axes.spines.top':False, 'axes.spines.right':False,
                         'axes.spines.left':False, 'axes.spines.bottom':False, 'axes.facecolor':paper,
                         'xtick.color':gray, 'ytick.color':gray, 'figure.facecolor':paper,
                         'figure.dpi':130, 'savefig.facecolor':'auto'})

    # A schematic, not a camera frame: one strand escaping a printed stack.
    fig = plt.figure(figsize=(10, 3.15), facecolor=ink)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 100), ylim=(0, 31.5))
    ax.axis('off')
    for x in range(60, 101, 3):
        ax.plot([x,x], [0,32], lw=.45, color='#224353', zorder=0)
    for y in range(0, 32, 3):
        ax.plot([60,100], [y,y], lw=.45, color='#224353', zorder=0)
    ax.text(4,26,'PRINTSIGHT    /    FIELD NOTES     01', family=mono, color=mint, weight='bold')
    ax.text(4,18.3,'Would you let the', color=paper, fontsize=28, weight='bold')
    ax.text(4,12.6,'next layer print?', color=paper, fontsize=28, weight='bold')
    ax.text(4,4.5,'6 MODELS   /   61 TASKS   /   42 GROUPS', family=mono, color=paper)
    ax.plot([63,97],[4,4], color=paper, lw=2.5)
    for layer in range(9):
        y = 4.95 + layer * .94
        ax.plot([68,83], [y,y], color=mint, lw=4.8, solid_capstyle='round')
    ax.add_patch(Rectangle((70,26),11,6,facecolor=paper))
    ax.add_patch(Polygon([(70,25),(81,25),(77,21),(74,21)], color=orange))
    for x in (72,74,76,78):
        ax.plot([x,x], [27,31.5], lw=1.8, color=gray)
    t = [i/1000 for i in range(1001)]
    xs = [75.5 + 16*u + 5*math.sin(10*math.pi*u)*math.sin(math.pi*u) for u in t]
    ys = [15 + 4*math.sin(7*math.pi*u)*math.sin(math.pi*u) - 9*u**5 for u in t]
    ax.plot([75.5]+xs,[21]+ys, color=orange, lw=2.2, solid_capstyle='round')
    plt.show()
    """)
    md(f"""
    # When 92% accuracy isn't enough
    Imagine a smoke detector that wakes you up for burnt toast and another that
    sleeps through a fire. Which one would you trust overnight?

    **Sonnet 5.6** got 56 of 61 answers exactly right but missed a required pause.
    **Gemini 4 Neon** got 53 right and caught every required pause. The twist:
    when the printer needed a human to take a look, Gemini chose the wrong
    action three times out of four.

    > **Try it yourself.** Copy & Edit, then Run All. In section 3, change
    > `missed_pause` from 12 to 4 and rerun the price cell. Watch which model
    > costs less. The numbers are illustrative, not a printer-control policy.

    CPU only, offline. No API keys, inference calls or source images. Expand
    the folded code for the calculations. The inputs are aggregate counts.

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
    code("""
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
    assert critical_group_count == 17
    for m, values in scores.items():
        assert tuple(round(x, 3) for x in values) == expected[m], m

    def plate(index, title, height):
        fig = plt.figure(figsize=(10, height))
        fig.text(.035, 1-.36/height, index, family=mono, color=red, weight='bold', size=12)
        fig.text(.035, 1-.81/height, title, size=18, weight='bold')
        return fig

    fig = plate('01   /   SCORECARD', 'Right action, wrong diagnosis', 4.45)
    ax = fig.add_axes([.035,.045,.93,.72], xlim=(0,100), ylim=(-.55,6.55))
    ax.axis('off')
    for x, field in zip((0,45,60,78,99), ('MODEL','EXACT','ACTION','GROUP EXACT','EXACT COUNT')):
        ax.text(x,6,field,ha='left' if x==0 else 'right', family=mono, color=gray, size=11)
    for i,m in enumerate(models):
        y = 5-i
        exact, action, _, _, macro, *_ = scores[m]
        ax.axhline(y+.6,color=rule,lw=1)
        ax.text(0,y,m,va='center',weight='bold')
        ax.barh(y, 13, left=23, height=.29, color=rule)
        ax.barh(y, 13*exact, left=23, height=.29, color=teal)
        for x, value in zip((45,60,78,99),
                            (f'{exact:.1%}',f'{action:.1%}',f'{macro:.1%}',f'{round(exact*61)}/61')):
            ax.text(x,y,value,va='center',ha='right',family=mono,color=teal if x==45 else ink)
    plt.show()
    """)
    md("""
    ## 2 / Toast versus fire
    **False alarm:** on a clean task the model names a defect or recommends
    something other than continuing. This is broader than an unnecessary pause.
    **Missed intervention:** on a print-kill task the model says no defect or
    fails to recommend a pause. Counts below are tasks, not independent incidents.
    """)
    code("""
    fig = plate('02   /   INTERVENTIONS', 'Two ways to be wrong', 5.6)
    ax = fig.add_axes([.035,.06,.93,.75], xlim=(0,100), ylim=(-1.75,7))
    ax.axis('off')
    for x,key,n,title,color in [(24,'alarms',34,'False alarms',teal),(69,'misses',23,'Missed pauses',red)]:
        ax.text(x,6.35,title,weight='bold',color=color,size=14)
        for i,m in enumerate(models):
            y, count = 5.3-i, data[m][key]
            if x==24:
                ax.text(0,y,m,weight='bold',va='center')
            ax.text(x,y,f'{count}/{n}',family=mono,va='center')
            for j in range(n):
                ax.add_patch(Rectangle((x+7+j*.92,y-.23),.64,.46,
                                       color=color if j<count else rule,lw=0))
    ax.axhline(-.45,color=ink,lw=1)
    ax.text(0,-1.32,'EACH MARK = ONE TASK   /   FILLED = ERROR   /   ORDER NOT TEMPORAL',family=mono,color=gray,size=11)
    plt.show()

    fig = plate('02B  /   THE FOUR RECOVERABLE CASES', 'When the right call was to inspect', 3.15)
    ax = fig.add_axes([.035,.09,.93,.58], xlim=(0,100), ylim=(-.6,2.4))
    ax.axis('off')
    for j, label in enumerate(['CONTINUE','INSPECT','PAUSE']):
        x = 36+24*j
        ax.text(x,1.94,label,ha='center',family=mono,weight='bold',color=teal if j==1 else gray)
        for i,m in enumerate(models[:2]):
            if not j:
                ax.text(0,1-i,m,weight='bold',va='center')
            count = data[m]['actions'][1][j]
            fill = (teal if j==1 else red) if count else rule
            ax.add_patch(Rectangle((x-11,.56-i),22,.88,facecolor=fill))
            ax.text(x,1-i,str(count),va='center',ha='center',size=16,
                    weight='bold',color=paper if count else gray)
    plt.show()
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
    def loss(summary, miss_price, extra_pause, skipped_inspection):
        prices = [(0, 1, extra_pause), (skipped_inspection, 0, extra_pause),
                  (miss_price, miss_price, 0)]
        return sum(n * price for row, costs in zip(summary['actions'], prices)
                   for n, price in zip(row, costs))

    def compare(extra_pause, skipped_inspection, missed_pause):
        if not all(math.isfinite(x) and x >= 0 for x in (extra_pause, skipped_inspection, missed_pause)):
            raise ValueError('Use finite, nonnegative costs in inspection units.')

        def price(m, x):
            return loss(data[m], x, extra_pause, skipped_inspection)

        costs = {m: price(m, missed_pause) for m in models}
        # Sonnet missed one pause to Gemini's zero, so the slopes differ by one.
        a,b = models[:2]
        tie = price(b,0) - price(a,0)
        assert math.isclose(price(a,tie), price(b,tie))
        limit = max(20, 1.2 * missed_pause, 1.3 * tie)
        fig = plate('03   /   COST LAB', f'Sonnet and Gemini tie at {tie:g} inspection units per miss', 5.45)
        ax = fig.add_axes([.09,.20,.52,.50])
        for m, color, marker in [(a,teal,'o'), (b,red,'s')]:
            ax.plot([0,limit],[price(m,x) for x in [0,limit]],label=m,color=color,lw=3)
            ax.scatter(missed_pause,costs[m],marker=marker,s=86,color=color,zorder=4)
        ax.axvline(missed_pause,color=gray,ls=':',lw=1.5)
        ax.scatter(tie,price(b,tie),s=170,facecolors='none',edgecolors=ink,lw=1.7,zorder=5)
        ax.set(xlim=(0,limit),ylabel='Loss over 61 tasks',
               xlabel='Missed pause price (inspection units)')
        ax.set_ylim(bottom=0)
        ax.legend(ncol=2, frameon=False, loc='lower left', bbox_to_anchor=(-.03,1),fontsize=11)
        ax.grid(axis='y',color=rule)
        ax.tick_params(length=0,pad=6)
        ax = fig.add_axes([.65,.125,.32,.64],xlim=(0,1),ylim=(-.6,7))
        ax.axis('off')
        ax.add_patch(Rectangle((0,-.6),1,7.6,facecolor=ink))
        ax.text(.07,6.25,f'YOUR PRICE  /  {missed_pause:g}',family=mono,color=mint,weight='bold')
        ax.text(.07,5.55,'Loss, lowest first',color=paper,size=11)
        for i,m in enumerate(sorted(models,key=costs.get)):
            color = mint if m==a else orange if m==b else paper
            ax.text(.07,4.5-i*.9,m,color=color,size=11.5)
            ax.text(.93,4.5-i*.9,f'{costs[m]:.5g}',ha='right',color=color,family=mono,weight='bold')
        plt.show()
        return costs
    """)
    code(
        """
    # In units of one unnecessary inspection. Try missed_pause = 4, 8 or 12.
    costs = compare(extra_pause=4, skipped_inspection=2, missed_pause=12)
    """,
        visible=True,
    )
    md("""
    The hollow circle marks the tie; the dotted line marks your price.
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
    fig = plate('04   /   CONFIDENCE', 'Even wrong answers can sound certain', 5.2)
    ax = fig.add_axes([.215,.18,.54,.53])
    for i, m in enumerate(models):
        right, wrong = scores[m][-2:]
        ax.plot([wrong, right], [i, i], lw=3, color='#afbfbe')
        for x, color, marker, label, xpos in [(wrong, red, 's','Wrong',1.13), (right, teal, 'o','Exact',1.34)]:
            ax.scatter(x, i, s=75, marker=marker, color=color, zorder=3)
            ax.text(xpos, i, f'{x:.3f}', transform=ax.get_yaxis_transform(), va='center',
                    ha='center', family=mono, color=color, size=11)
            if not i:
                ax.text(xpos,1.06,label.upper(), transform=ax.transAxes, ha='center',
                        family=mono, weight='bold', color=color, size=11)
    ax.set(yticks=range(len(models)), yticklabels=models, xlim=(.60, 1),
           xticks=[.60, .70, .80, .90, 1], xlabel='Mean stated confidence (zoomed axis)')
    ax.set_ylim(len(models)-.5, -.5)
    ax.tick_params(length=0)
    ax.grid(axis='x', color=rule)
    ax.text(0, 1.06, 'SQUARE = WRONG    /    CIRCLE = EXACT',transform=ax.transAxes, family=mono,size=11,color=gray)
    plt.show()
    """)
    md("""
    ## 5 / Zero misses is a sample, not a guarantee
    Suppose each trial were independent with the same miss probability `p`.
    Then the chance of observing no misses in `n` trials is `(1-p)**n`.
    Solve for the rate where that probability is 5%.
    """)
    code(
        """
    for n in (23, 100, 300):
        upper = 1 - .05**(1/n)
        print(f'0/{n:<3}   {upper:6.2%}   one-sided 95% upper bound if independent')
    """,
        visible=True,
    )
    md(f"""
    **The independence assumption fails here.** The 23 critical tasks span
    only 17 source groups. Four U1 positives came from
    one incident. A source group is not guaranteed to be an independent run
    either. The calculation is illustrative, not a confidence bound on this
    printer. All critical tasks are spaghetti, and the four recoverable cases
    are underextrusion. Labels are pilot judgments, not an independent expert panel.

    My next test would hold out entire print runs and reveal frames in time
    order. A monitor should interrupt the right print *before* the damage
    spreads, without stopping a healthy one just because its geometry looks odd.

    > **Challenge one assumption.** In the comments, give one case where you
    > would inspect instead of pausing, or share the three relative costs you
    > tried and what changed. No customer data or private images needed.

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
