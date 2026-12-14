# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 61 | 0.557 | 0.557 | 0.557 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0000 |
| image-diff | 61 | 0.557 | 0.557 | 0.574 | 0.000 | 0.815 | 0.947 | 0.000 | 0.185 | 4.672 | 0.0000 |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | other | 39 | 0.410 | 0.000 | 1.000 |
| constant-continue | u1 | 22 | 0.818 | 0.000 | 1.000 |
| image-diff | other | 39 | 0.410 | 0.000 | 0.783 |
| image-diff | u1 | 22 | 0.818 | 0.000 | 1.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | frame | 56 | 0.607 | 0.000 | 1.000 |
| constant-continue | frame_pair | 5 | 0.000 | n/a | 1.000 |
| image-diff | frame | 56 | 0.607 | 0.000 | 1.000 |
| image-diff | frame_pair | 5 | 0.000 | n/a | 0.000 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| constant-continue | none | 34 | 1.000 | 1.000 |
| constant-continue | spaghetti | 19 | 0.000 | 0.000 |
| constant-continue | stringing | 4 | 0.000 | 0.000 |
| constant-continue | underextrusion | 4 | 0.000 | 0.000 |
| image-diff | none | 34 | 1.000 | 1.000 |
| image-diff | spaghetti | 19 | 0.000 | 0.000 |
| image-diff | stringing | 4 | 0.000 | 0.000 |
| image-diff | underextrusion | 4 | 0.000 | 0.000 |

Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged.
