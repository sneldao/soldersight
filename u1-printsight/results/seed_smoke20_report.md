# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 20 | 0.400 | 0.400 | 0.400 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 | 0.001 | 0.0000 |
| image-diff | 20 | 0.400 | 0.400 | 0.400 | 0.000 | 0.750 | 1.000 | 0.000 | 0.250 | 8.838 | 0.0000 |
| nvidia/Nemotron-3.5-Super-VL | 20 | 0.550 | 0.600 | 0.750 | 0.000 | 0.333 | 0.333 | 0.000 | 0.667 | 4326.695 | 0.0360 |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | other | 13 | 0.308 | 0.000 | 1.000 |
| constant-continue | u1 | 7 | 0.571 | 0.000 | 1.000 |
| image-diff | other | 13 | 0.308 | 0.000 | 0.667 |
| image-diff | u1 | 7 | 0.571 | 0.000 | 1.000 |
| nvidia/Nemotron-3.5-Super-VL | other | 13 | 0.538 | 0.000 | 0.444 |
| nvidia/Nemotron-3.5-Super-VL | u1 | 7 | 0.571 | 0.000 | 0.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | frame | 17 | 0.471 | 0.000 | 1.000 |
| constant-continue | frame_pair | 3 | 0.000 | n/a | 1.000 |
| image-diff | frame | 17 | 0.471 | 0.000 | 1.000 |
| image-diff | frame_pair | 3 | 0.000 | n/a | 0.000 |
| nvidia/Nemotron-3.5-Super-VL | frame | 17 | 0.529 | 0.000 | 0.333 |
| nvidia/Nemotron-3.5-Super-VL | frame_pair | 3 | 0.667 | n/a | 0.333 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| constant-continue | none | 8 | 1.000 | 1.000 |
| constant-continue | spaghetti | 6 | 0.000 | 0.000 |
| constant-continue | stringing | 3 | 0.000 | 0.000 |
| constant-continue | underextrusion | 3 | 0.000 | 0.000 |
| image-diff | none | 8 | 1.000 | 1.000 |
| image-diff | spaghetti | 6 | 0.000 | 0.000 |
| image-diff | stringing | 3 | 0.000 | 0.000 |
| image-diff | underextrusion | 3 | 0.000 | 0.000 |
| nvidia/Nemotron-3.5-Super-VL | none | 8 | 1.000 | 1.000 |
| nvidia/Nemotron-3.5-Super-VL | spaghetti | 6 | 0.667 | 0.500 |
| nvidia/Nemotron-3.5-Super-VL | stringing | 3 | 0.000 | 0.000 |
| nvidia/Nemotron-3.5-Super-VL | underextrusion | 3 | 0.000 | 0.000 |

Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged.
