# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 61 | 0.557 | 0.557 | 0.557 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0000 |
| image-diff | 61 | 0.557 | 0.557 | 0.574 | 0.000 | 0.815 | 0.957 | 0.000 | 0.185 | 7.930 | 0.0000 |
| nvidia/Nemotron-3.5-Super-VL | 61 | 0.836 | 0.836 | 0.852 | 0.029 | 0.185 | 0.217 | 0.000 | 0.785 | 4839.469 | 0.1100 |
| zai-org/GLM-5.3-Flash | 61 | 0.754 | 0.836 | 0.918 | 0.176 | 0.037 | 0.000 | 0.000 | 0.786 | 13697.143 | 0.0590 |

## Group robustness and confidence

| model | groups | row exact | group-macro exact | all-in-group exact | mean conf correct | mean conf wrong |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 42 | 0.557 | 0.524 | 0.524 | 1.000 | 1.000 |
| image-diff | 42 | 0.557 | 0.524 | 0.524 | 0.050 | 0.169 |
| nvidia/Nemotron-3.5-Super-VL | 42 | 0.836 | 0.804 | 0.786 | 0.932 | 0.870 |
| zai-org/GLM-5.3-Flash | 42 | 0.754 | 0.708 | 0.690 | 0.793 | 0.657 |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | other | 39 | 0.410 | 0.000 | 1.000 |
| constant-continue | u1 | 22 | 0.818 | 0.000 | 1.000 |
| image-diff | other | 39 | 0.410 | 0.000 | 0.783 |
| image-diff | u1 | 22 | 0.818 | 0.000 | 1.000 |
| nvidia/Nemotron-3.5-Super-VL | other | 39 | 0.769 | 0.062 | 0.217 |
| nvidia/Nemotron-3.5-Super-VL | u1 | 22 | 0.955 | 0.000 | 0.000 |
| zai-org/GLM-5.3-Flash | other | 39 | 0.641 | 0.312 | 0.043 |
| zai-org/GLM-5.3-Flash | u1 | 22 | 0.955 | 0.056 | 0.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| constant-continue | frame | 56 | 0.607 | 0.000 | 1.000 |
| constant-continue | frame_pair | 5 | 0.000 | n/a | 1.000 |
| image-diff | frame | 56 | 0.607 | 0.000 | 1.000 |
| image-diff | frame_pair | 5 | 0.000 | n/a | 0.000 |
| nvidia/Nemotron-3.5-Super-VL | frame | 56 | 0.857 | 0.029 | 0.136 |
| nvidia/Nemotron-3.5-Super-VL | frame_pair | 5 | 0.600 | n/a | 0.400 |
| zai-org/GLM-5.3-Flash | frame | 56 | 0.786 | 0.176 | 0.045 |
| zai-org/GLM-5.3-Flash | frame_pair | 5 | 0.400 | n/a | 0.000 |

## Defect-type confusion

| model | truth → predicted | blobbing | detachment | none | other | spaghetti | stringing | underextrusion |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | none | 0 | 0 | 34 | 0 | 0 | 0 | 0 |
| constant-continue | spaghetti | 0 | 0 | 23 | 0 | 0 | 0 | 0 |
| constant-continue | underextrusion | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| image-diff | none | 0 | 0 | 34 | 0 | 0 | 0 | 0 |
| image-diff | spaghetti | 0 | 0 | 18 | 5 | 0 | 0 | 0 |
| image-diff | underextrusion | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| nvidia/Nemotron-3.5-Super-VL | none | 0 | 0 | 33 | 0 | 0 | 1 | 0 |
| nvidia/Nemotron-3.5-Super-VL | spaghetti | 1 | 0 | 3 | 0 | 18 | 1 | 0 |
| nvidia/Nemotron-3.5-Super-VL | underextrusion | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| zai-org/GLM-5.3-Flash | none | 0 | 1 | 28 | 0 | 0 | 4 | 1 |
| zai-org/GLM-5.3-Flash | spaghetti | 2 | 0 | 0 | 0 | 21 | 0 | 0 |
| zai-org/GLM-5.3-Flash | underextrusion | 0 | 0 | 1 | 0 | 0 | 1 | 2 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| constant-continue | none | 34 | 1.000 | 1.000 |
| constant-continue | spaghetti | 23 | 0.000 | 0.000 |
| constant-continue | underextrusion | 4 | 0.000 | 0.000 |
| image-diff | none | 34 | 1.000 | 1.000 |
| image-diff | spaghetti | 23 | 0.000 | 0.000 |
| image-diff | underextrusion | 4 | 0.000 | 0.000 |
| nvidia/Nemotron-3.5-Super-VL | none | 34 | 0.971 | 0.971 |
| nvidia/Nemotron-3.5-Super-VL | spaghetti | 23 | 0.783 | 0.783 |
| nvidia/Nemotron-3.5-Super-VL | underextrusion | 4 | 0.000 | 0.000 |
| zai-org/GLM-5.3-Flash | none | 34 | 0.824 | 0.824 |
| zai-org/GLM-5.3-Flash | spaghetti | 23 | 0.913 | 0.739 |
| zai-org/GLM-5.3-Flash | underextrusion | 4 | 0.500 | 0.250 |

Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged. Group-macro exact accuracy averages per-source-group exact accuracy so multi-frame events do not dominate the row-level score; all-in-group exact is stricter and requires every scored row in a group to be exact.
