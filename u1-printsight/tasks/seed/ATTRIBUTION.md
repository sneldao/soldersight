# Seed image attribution and license notices

This directory contains a curated redistribution of upstream images. The images
remain under their original licenses. Do not treat the whole directory as MIT or
as a single-license collection.

## Upstream collection

Curated from:

- Alex Ultra, [`Alex-Ultra/3d-cli-print-monitoring-frames`](https://huggingface.co/datasets/Alex-Ultra/3d-cli-print-monitoring-frames)
- pinned revision: `4e51f01634fd54ff2a70c9d4158d6e461da83eff`
- upstream license notice: <https://huggingface.co/datasets/Alex-Ultra/3d-cli-print-monitoring-frames/blob/main/LICENSE.md>

Per-image provenance, hashes, upstream labels, and row licenses are in
`provenance.jsonl`.

## U1 chamber-camera frames

Rows whose `printer` is `snapmaker-u1` are own-camera captures published by
Alex Ultra under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

License: <https://creativecommons.org/licenses/by/4.0/>

Attribution: Alex Ultra.

Changes made here: subset selection only; image bytes are unmodified and
SHA-256-verified. Frame-level benchmark labels and review notes were added as
separate metadata.

## SKZ platform-camera frames

Rows sourced from `skz-platform` originate with Das Kunststoff-Zentrum (SKZ),
project `16IS23050B`, and are under **Creative Commons Attribution-ShareAlike
4.0 International (CC BY-SA 4.0)**.

License: <https://creativecommons.org/licenses/by-sa/4.0/>

Attribution: Das Kunststoff-Zentrum (SKZ), project 16IS23050B; redistributed
through the Alex-Ultra print-monitoring-frame collection.

Changes made upstream by Alex Ultra, reproduced here from the upstream notice:
subset selection; JPEG quality 95, chroma 4:4:4 reencoding with original
dimensions; EXIF/ICC removal; derived multi-label metadata; conservative
profile-group split assignment. Changes made here: further subset selection and
benchmark metadata only; image bytes are unmodified and SHA-256-verified against
the Alex-Ultra publication.

ShareAlike note: adaptations or derived annotations based on SKZ material must
remain CC BY-SA 4.0. Keep this notice with any redistribution.

## Synthetic fixtures

Files under `tasks/fixtures/` are generated schematic test assets created for
this repository and are marked CC0. They are not real print evidence and are not
part of the seed dataset metrics.
