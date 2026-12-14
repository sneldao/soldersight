# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| nvidia/Nemotron-3.5-Super-VL | 20 | 0.550 | 0.600 | 0.750 | 0.000 | 0.333 | 0.333 | 0.000 | 0.667 | 4326.695 | 0.0360 |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| nvidia/Nemotron-3.5-Super-VL | other | 13 | 0.538 | 0.000 | 0.444 |
| nvidia/Nemotron-3.5-Super-VL | u1 | 7 | 0.571 | 0.000 | 0.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| nvidia/Nemotron-3.5-Super-VL | frame | 17 | 0.529 | 0.000 | 0.333 |
| nvidia/Nemotron-3.5-Super-VL | frame_pair | 3 | 0.667 | n/a | 0.333 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| nvidia/Nemotron-3.5-Super-VL | none | 8 | 1.000 | 1.000 |
| nvidia/Nemotron-3.5-Super-VL | spaghetti | 6 | 0.667 | 0.500 |
| nvidia/Nemotron-3.5-Super-VL | stringing | 3 | 0.000 | 0.000 |
| nvidia/Nemotron-3.5-Super-VL | underextrusion | 3 | 0.000 | 0.000 |

Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged.
