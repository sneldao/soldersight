# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| image-diff | 6 | 0.333 | 0.333 | 0.333 | 0.000 | 0.500 | 1.000 | 0.000 | 0.500 | 41.348 | 0.0000 |

## Group robustness and confidence

| model | groups | row exact | group-macro exact | all-in-group exact | mean conf correct | mean conf wrong |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| image-diff | 5 | 0.333 | 0.400 | 0.400 | 0.050 | 0.350 |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| image-diff | other | 4 | 0.250 | 0.000 | 0.333 |
| image-diff | u1 | 2 | 0.500 | 0.000 | 1.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| image-diff | frame | 4 | 0.500 | 0.000 | 1.000 |
| image-diff | frame_pair | 2 | 0.000 | n/a | 0.000 |

## Defect-type confusion

| model | truth → predicted | none | other | spaghetti | underextrusion |
| --- | --- | ---: | ---: | ---: | ---: |
| image-diff | none | 2 | 0 | 0 | 0 |
| image-diff | spaghetti | 1 | 2 | 0 | 0 |
| image-diff | underextrusion | 1 | 0 | 0 | 0 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| image-diff | none | 2 | 1.000 | 1.000 |
| image-diff | spaghetti | 3 | 0.000 | 0.000 |
| image-diff | underextrusion | 1 | 0.000 | 0.000 |

Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged. Group-macro exact accuracy averages per-source-group exact accuracy so multi-frame events do not dominate the row-level score; all-in-group exact is stricter and requires every scored row in a group to be exact.
