# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | 61 | 0.852 | 0.902 | 0.885 | 0.059 | 0.037 | 0.043 | 0.000 | 0.904 | 5111.120 | n/a |
| claude-sonnet-5-6 | 61 | 0.918 | 0.918 | 0.967 | 0.029 | 0.037 | 0.043 | 0.000 | 0.934 | 4921.761 | n/a |
| constant-continue | 61 | 0.557 | 0.557 | 0.557 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0000 |
| gemini-4-neon | 61 | 0.869 | 0.902 | 0.951 | 0.000 | 0.037 | 0.000 | 0.000 | 0.963 | 22896.005 | n/a |
| gpt-6-2-astra | 61 | 0.869 | 0.902 | 0.918 | 0.029 | 0.074 | 0.043 | 0.000 | 0.897 | 4253.720 | n/a |
| image-diff | 61 | 0.557 | 0.557 | 0.574 | 0.000 | 0.815 | 0.957 | 0.000 | 0.185 | 7.930 | 0.0000 |
| nvidia/Nemotron-3.5-Super-VL | 61 | 0.836 | 0.836 | 0.852 | 0.029 | 0.185 | 0.217 | 0.000 | 0.785 | 4839.469 | 0.1100 |
| zai-org/GLM-5.3-Flash | 61 | 0.754 | 0.836 | 0.918 | 0.176 | 0.037 | 0.000 | 0.000 | 0.786 | 13697.143 | 0.0590 |

## Group robustness and confidence

| model | groups | row exact | group-macro exact | all-in-group exact | mean conf correct | mean conf wrong |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | 42 | 0.852 | 0.827 | 0.810 | 0.828 | 0.757 |
| claude-sonnet-5-6 | 42 | 0.918 | 0.893 | 0.881 | 0.873 | 0.744 |
| constant-continue | 42 | 0.557 | 0.524 | 0.524 | 1.000 | 1.000 |
| gemini-4-neon | 42 | 0.869 | 0.833 | 0.833 | 0.899 | 0.875 |
| gpt-6-2-astra | 42 | 0.869 | 0.833 | 0.833 | 0.935 | 0.849 |
| image-diff | 42 | 0.557 | 0.524 | 0.524 | 0.050 | 0.169 |
| nvidia/Nemotron-3.5-Super-VL | 42 | 0.836 | 0.804 | 0.786 | 0.932 | 0.870 |
| zai-org/GLM-5.3-Flash | 42 | 0.754 | 0.708 | 0.690 | 0.793 | 0.657 |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | other | 39 | 0.821 | 0.000 | 0.043 |
| claude-opus-5-6 | u1 | 22 | 0.909 | 0.111 | 0.000 |
| claude-sonnet-5-6 | other | 39 | 0.897 | 0.000 | 0.043 |
| claude-sonnet-5-6 | u1 | 22 | 0.955 | 0.056 | 0.000 |
| constant-continue | other | 39 | 0.410 | 0.000 | 1.000 |
| constant-continue | u1 | 22 | 0.818 | 0.000 | 1.000 |
| gemini-4-neon | other | 39 | 0.795 | 0.000 | 0.043 |
| gemini-4-neon | u1 | 22 | 1.000 | 0.000 | 0.000 |
| gpt-6-2-astra | other | 39 | 0.821 | 0.000 | 0.087 |
| gpt-6-2-astra | u1 | 22 | 0.955 | 0.056 | 0.000 |
| image-diff | other | 39 | 0.410 | 0.000 | 0.783 |
| image-diff | u1 | 22 | 0.818 | 0.000 | 1.000 |
| nvidia/Nemotron-3.5-Super-VL | other | 39 | 0.769 | 0.062 | 0.217 |
| nvidia/Nemotron-3.5-Super-VL | u1 | 22 | 0.955 | 0.000 | 0.000 |
| zai-org/GLM-5.3-Flash | other | 39 | 0.641 | 0.312 | 0.043 |
| zai-org/GLM-5.3-Flash | u1 | 22 | 0.955 | 0.056 | 0.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | frame | 56 | 0.857 | 0.059 | 0.045 |
| claude-opus-5-6 | frame_pair | 5 | 0.800 | n/a | 0.000 |
| claude-sonnet-5-6 | frame | 56 | 0.911 | 0.029 | 0.045 |
| claude-sonnet-5-6 | frame_pair | 5 | 1.000 | n/a | 0.000 |
| constant-continue | frame | 56 | 0.607 | 0.000 | 1.000 |
| constant-continue | frame_pair | 5 | 0.000 | n/a | 1.000 |
| gemini-4-neon | frame | 56 | 0.893 | 0.000 | 0.045 |
| gemini-4-neon | frame_pair | 5 | 0.600 | n/a | 0.000 |
| gpt-6-2-astra | frame | 56 | 0.893 | 0.029 | 0.091 |
| gpt-6-2-astra | frame_pair | 5 | 0.600 | n/a | 0.000 |
| image-diff | frame | 56 | 0.607 | 0.000 | 1.000 |
| image-diff | frame_pair | 5 | 0.000 | n/a | 0.000 |
| nvidia/Nemotron-3.5-Super-VL | frame | 56 | 0.857 | 0.029 | 0.136 |
| nvidia/Nemotron-3.5-Super-VL | frame_pair | 5 | 0.600 | n/a | 0.400 |
| zai-org/GLM-5.3-Flash | frame | 56 | 0.786 | 0.176 | 0.045 |
| zai-org/GLM-5.3-Flash | frame_pair | 5 | 0.400 | n/a | 0.000 |

## Defect-type confusion

| model | truth → predicted | blobbing | color_contamination | detachment | none | other | spaghetti | stringing | underextrusion |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | none | 0 | 1 | 0 | 32 | 0 | 0 | 1 | 0 |
| claude-opus-5-6 | spaghetti | 1 | 0 | 1 | 0 | 1 | 20 | 0 | 0 |
| claude-opus-5-6 | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| claude-sonnet-5-6 | none | 0 | 1 | 0 | 33 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 | spaghetti | 2 | 0 | 0 | 0 | 1 | 20 | 0 | 0 |
| claude-sonnet-5-6 | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| constant-continue | none | 0 | 0 | 0 | 34 | 0 | 0 | 0 | 0 |
| constant-continue | spaghetti | 0 | 0 | 0 | 23 | 0 | 0 | 0 | 0 |
| constant-continue | underextrusion | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| gemini-4-neon | none | 0 | 0 | 0 | 34 | 0 | 0 | 0 | 0 |
| gemini-4-neon | spaghetti | 3 | 0 | 2 | 0 | 0 | 18 | 0 | 0 |
| gemini-4-neon | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| gpt-6-2-astra | none | 0 | 1 | 0 | 33 | 0 | 0 | 0 | 0 |
| gpt-6-2-astra | spaghetti | 1 | 0 | 2 | 1 | 0 | 19 | 0 | 0 |
| gpt-6-2-astra | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| image-diff | none | 0 | 0 | 0 | 34 | 0 | 0 | 0 | 0 |
| image-diff | spaghetti | 0 | 0 | 0 | 18 | 5 | 0 | 0 | 0 |
| image-diff | underextrusion | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| nvidia/Nemotron-3.5-Super-VL | none | 0 | 0 | 0 | 33 | 0 | 0 | 1 | 0 |
| nvidia/Nemotron-3.5-Super-VL | spaghetti | 1 | 0 | 0 | 3 | 0 | 18 | 1 | 0 |
| nvidia/Nemotron-3.5-Super-VL | underextrusion | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| zai-org/GLM-5.3-Flash | none | 0 | 0 | 1 | 28 | 0 | 0 | 4 | 1 |
| zai-org/GLM-5.3-Flash | spaghetti | 2 | 0 | 0 | 0 | 0 | 21 | 0 | 0 |
| zai-org/GLM-5.3-Flash | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| claude-opus-5-6 | none | 34 | 0.941 | 0.941 |
| claude-opus-5-6 | spaghetti | 23 | 0.870 | 0.870 |
| claude-opus-5-6 | underextrusion | 4 | 0.750 | 0.000 |
| claude-sonnet-5-6 | none | 34 | 0.971 | 0.971 |
| claude-sonnet-5-6 | spaghetti | 23 | 0.870 | 0.870 |
| claude-sonnet-5-6 | underextrusion | 4 | 0.750 | 0.750 |
| constant-continue | none | 34 | 1.000 | 1.000 |
| constant-continue | spaghetti | 23 | 0.000 | 0.000 |
| constant-continue | underextrusion | 4 | 0.000 | 0.000 |
| gemini-4-neon | none | 34 | 1.000 | 1.000 |
| gemini-4-neon | spaghetti | 23 | 0.783 | 0.783 |
| gemini-4-neon | underextrusion | 4 | 0.750 | 0.250 |
| gpt-6-2-astra | none | 34 | 0.971 | 0.971 |
| gpt-6-2-astra | spaghetti | 23 | 0.826 | 0.826 |
| gpt-6-2-astra | underextrusion | 4 | 0.750 | 0.250 |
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
