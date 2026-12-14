#!/usr/bin/env python3
"""Generate reproducible visual evidence assets from the seed corpus.

The outputs are submission graphics, not benchmark inputs. They use licensed
seed images and therefore carry the attribution notices in
results/EVIDENCE_ASSETS.md.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent
IMAGES = ROOT / "tasks" / "seed" / "images"
RESULTS = ROOT / "results"

FONT_PATHS = [
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def font(size, bold=False):
    for path in FONT_PATHS:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                pass
    return ImageFont.load_default()


def fit_image(image_id, width, height):
    image = Image.open(IMAGES / f"{image_id}.jpg").convert("RGB")
    return ImageOps.fit(image, (width, height), method=Image.Resampling.LANCZOS)


def panel(draw, canvas, xy, image_id, title, note, width, height):
    x, y = xy
    canvas.paste(fit_image(image_id, width, height), (x, y + 34))
    draw.text((x, y), title, fill=(240, 240, 240), font=font(22))
    draw.text((x, y + height + 40), note, fill=(190, 190, 190), font=font(17))


def make_cover():
    width, height = 1200, 630
    canvas = Image.new("RGB", (width, height), (13, 18, 25))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, width, 112), fill=(18, 31, 43))
    draw.text((40, 24), "U1 PrintSight Eval", fill=(245, 245, 245), font=font(44))
    draw.text(
        (40, 73),
        "Measure print-failure AI before unattended use — audited pilot seed v0.2",
        fill=(168, 204, 226),
        font=font(22),
    )

    stats = [
        ("61", "licensed real-image tasks"),
        ("42", "source groups"),
        ("22", "U1 chamber-camera frames"),
        ("5", "reference-frame pairs"),
    ]
    x = 40
    for number, label in stats:
        draw.text((x, 136), number, fill=(91, 209, 169), font=font(38))
        draw.text((x, 181), label, fill=(215, 215, 215), font=font(17))
        x += 285

    thumbs = [
        ("003cc04621b237b7", "U1 hard negative", "complex intentional geometry"),
        ("202230bd618c1bff", "U1 spaghetti", "print-kill loose filament"),
        ("1cb0475b6ab3f932", "SKZ spaghetti", "print-kill positive"),
        ("0396a2d31a97db28", "SKZ underextrusion", "recoverable positive"),
    ]
    tx = 40
    for image_id, title, note in thumbs:
        canvas.paste(fit_image(image_id, 260, 146), (tx, 245))
        draw.rectangle((tx, 245, tx + 259, 390), outline=(55, 75, 88), width=2)
        draw.text((tx, 402), title, fill=(240, 240, 240), font=font(20))
        draw.text((tx, 428), note, fill=(180, 180, 180), font=font(15))
        tx += 285

    draw.line((40, 500, 1160, 500), fill=(55, 75, 88), width=2)
    draw.text(
        (40, 522),
        "Pilot evidence only: agent-assisted labels; no owner-controlled U1 hardware validation yet.",
        fill=(235, 199, 116),
        font=font(20),
    )
    draw.text(
        (40, 558),
        "Image sources: Alex Ultra / CC BY 4.0; SKZ project 16IS23050B / CC BY-SA 4.0",
        fill=(145, 145, 145),
        font=font(15),
    )
    draw.text(
        (40, 586),
        "Reproducible deterministic grader · frozen prediction ledgers · integration schema",
        fill=(105, 145, 132),
        font=font(14),
    )
    out = RESULTS / "cover.jpg"
    canvas.save(out, quality=92)
    return out


def make_evidence_sheet():
    width, height = 1600, 1030
    canvas = Image.new("RGB", (width, height), (16, 19, 23))
    draw = ImageDraw.Draw(canvas)
    draw.text(
        (36, 24),
        "U1 PrintSight Eval — seed evidence sheet",
        fill=(245, 245, 245),
        font=font(38),
    )
    draw.text(
        (36, 72),
        "61 pilot tasks / 42 groups / 34 clean negatives / 27 defective positives",
        fill=(176, 205, 220),
        font=font(23),
    )

    panels = [
        (
            "003cc04621b237b7",
            "U1 clean hard negative",
            "branch-like intentional geometry",
        ),
        ("015c00c884f8042b", "U1 clean hard negative", "overexposed coherent print"),
        ("202230bd618c1bff", "U1 spaghetti positive", "print-kill loose filament"),
        ("e67e9a363114d4af", "SKZ clean negative", "solid coherent print"),
        ("0396a2d31a97db28", "SKZ underextrusion", "porous/incomplete surface"),
        ("1cb0475b6ab3f932", "SKZ spaghetti", "print-kill loose extrusion"),
    ]
    positions = [(36, 126), (552, 126), (1068, 126), (36, 478), (552, 478), (1068, 478)]
    for (image_id, title, note), pos in zip(panels, positions):
        panel(draw, canvas, pos, image_id, title, note, 496, 279)

    draw.rectangle((36, 860, 1564, 1000), fill=(24, 31, 39), outline=(55, 75, 88))
    draw.text(
        (56, 878), "Pilot measurement snapshot", fill=(240, 240, 240), font=font(24)
    )
    lines = [
        "Baselines: row exact 0.557; missed defects 100% constant / 81.5% image-diff",
        "Nemotron: row exact 0.836 / group-macro 0.804, false alarms 1/34, missed defects 5/27",
        "GLM-5.3-Flash: row exact 0.754 / group-macro 0.708, false alarms 6/34, missed defects 1/27",
        "Attribution: Alex Ultra / CC BY 4.0; SKZ project 16IS23050B / CC BY-SA 4.0",
    ]
    y = 916
    for line in lines:
        draw.text((56, y), line, fill=(205, 205, 205), font=font(18))
        y += 24
    out = RESULTS / "seed_evidence_sheet.jpg"
    canvas.save(out, quality=92)
    return out


def write_attribution(paths):
    text = """# Evidence asset attribution

`cover.jpg` and `seed_evidence_sheet.jpg` are generated submission
graphics. They incorporate unmodified-then-cropped/resized seed images:

- Snapmaker U1 chamber-camera frames: Alex Ultra, CC BY 4.0.
- SKZ platform-camera frames: Das Kunststoff-Zentrum (SKZ), project 16IS23050B,
  CC BY-SA 4.0, redistributed through the Alex-Ultra collection.

Because the graphics incorporate SKZ material, treat the graphics and their
embedded derived image panels as CC BY-SA 4.0 unless all SKZ panels are removed.
See `../tasks/seed/ATTRIBUTION.md` for the full notices and `../tasks/seed/provenance.jsonl`
for per-image provenance.

Generated files:

"""
    text += "\n".join(f"- `{path.name}`" for path in paths) + "\n"
    out = RESULTS / "EVIDENCE_ASSETS.md"
    out.write_text(text, encoding="utf-8")
    return out


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    paths = [make_cover(), make_evidence_sheet()]
    attribution = write_attribution(paths)
    for path in [*paths, attribution]:
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
