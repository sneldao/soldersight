# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 4 | 0.250 | 0.250 | 0.250 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 | 0.001 | 0.0000 |
| image-diff | 4 | 0.250 | 0.250 | 0.500 | 0.000 | 0.333 | 0.500 | 0.000 | 0.667 | 5.277 | 0.0000 |
| null-continue | 4 | 0.250 | 0.250 | 0.250 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 | n/a | n/a |
| reference | 4 | 1.000 | 1.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | n/a | n/a |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | unknown | 4 | 0.250 | 0.000 | 1.000 |
| image-diff | unknown | 4 | 0.250 | 0.000 | 0.333 |
| null-continue | unknown | 4 | 0.250 | 0.000 | 1.000 |
| reference | unknown | 4 | 1.000 | 0.000 | 0.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | frame_pair | 4 | 0.250 | 0.000 | 1.000 |
| image-diff | frame_pair | 4 | 0.250 | 0.000 | 0.333 |
| null-continue | frame_pair | 4 | 0.250 | 0.000 | 1.000 |
| reference | frame_pair | 4 | 1.000 | 0.000 | 0.000 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| constant-continue | detachment | 1 | 0.000 | 0.000 |
| constant-continue | none | 1 | 1.000 | 1.000 |
| constant-continue | spaghetti | 1 | 0.000 | 0.000 |
| constant-continue | stringing | 1 | 0.000 | 0.000 |
| image-diff | detachment | 1 | 0.000 | 0.000 |
| image-diff | none | 1 | 1.000 | 1.000 |
| image-diff | spaghetti | 1 | 0.000 | 0.000 |
| image-diff | stringing | 1 | 0.000 | 0.000 |
| null-continue | detachment | 1 | 0.000 | 0.000 |
| null-continue | none | 1 | 1.000 | 1.000 |
| null-continue | spaghetti | 1 | 0.000 | 0.000 |
| null-continue | stringing | 1 | 0.000 | 0.000 |
| reference | detachment | 1 | 1.000 | 1.000 |
| reference | none | 1 | 1.000 | 1.000 |
| reference | spaghetti | 1 | 1.000 | 1.000 |
| reference | stringing | 1 | 1.000 | 1.000 |

Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged.
