# U1 PrintSight Eval report

| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | 61 | 0.869 | 0.902 | 0.902 | 0.059 | 0.037 | 0.043 | 0.000 | 0.904 | 4241.993 | n/a |
| claude-sonnet-5-6 | 61 | 0.902 | 0.918 | 0.951 | 0.059 | 0.037 | 0.043 | 0.000 | 0.904 | 4604.690 | n/a |
| gemini-4-neon | 61 | 0.852 | 0.885 | 0.934 | 0.029 | 0.037 | 0.000 | 0.000 | 0.934 | 26068.721 | n/a |
| gpt-6-2-astra | 61 | 0.869 | 0.902 | 0.934 | 0.029 | 0.037 | 0.000 | 0.000 | 0.934 | 3534.890 | n/a |

## Group robustness and confidence

| model | groups | row exact | group-macro exact | all-in-group exact | mean conf correct | mean conf wrong |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | 42 | 0.869 | 0.851 | 0.833 | 0.823 | 0.760 |
| claude-sonnet-5-6 | 42 | 0.902 | 0.887 | 0.857 | 0.878 | 0.690 |
| gemini-4-neon | 42 | 0.852 | 0.810 | 0.810 | 0.900 | 0.870 |
| gpt-6-2-astra | 42 | 0.869 | 0.833 | 0.833 | 0.955 | 0.920 |

## Printer-domain slices

| model | printer | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | other | 39 | 0.846 | 0.000 | 0.043 |
| claude-opus-5-6 | u1 | 22 | 0.909 | 0.111 | 0.000 |
| claude-sonnet-5-6 | other | 39 | 0.897 | 0.000 | 0.043 |
| claude-sonnet-5-6 | u1 | 22 | 0.909 | 0.111 | 0.000 |
| gemini-4-neon | other | 39 | 0.795 | 0.000 | 0.043 |
| gemini-4-neon | u1 | 22 | 0.955 | 0.056 | 0.000 |
| gpt-6-2-astra | other | 39 | 0.821 | 0.000 | 0.043 |
| gpt-6-2-astra | u1 | 22 | 0.955 | 0.056 | 0.000 |

## Modality slices

| model | modality | n | exact acc | false alarm | missed defect |
| --- | --- | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | frame | 56 | 0.875 | 0.059 | 0.045 |
| claude-opus-5-6 | frame_pair | 5 | 0.800 | n/a | 0.000 |
| claude-sonnet-5-6 | frame | 56 | 0.893 | 0.059 | 0.045 |
| claude-sonnet-5-6 | frame_pair | 5 | 1.000 | n/a | 0.000 |
| gemini-4-neon | frame | 56 | 0.875 | 0.029 | 0.045 |
| gemini-4-neon | frame_pair | 5 | 0.600 | n/a | 0.000 |
| gpt-6-2-astra | frame | 56 | 0.893 | 0.029 | 0.045 |
| gpt-6-2-astra | frame_pair | 5 | 0.600 | n/a | 0.000 |

## Defect-type confusion

| model | truth → predicted | blobbing | color_contamination | detachment | none | other | spaghetti | stringing | underextrusion |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-6 | none | 0 | 1 | 0 | 32 | 0 | 0 | 1 | 0 |
| claude-opus-5-6 | spaghetti | 1 | 0 | 1 | 0 | 1 | 20 | 0 | 0 |
| claude-opus-5-6 | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| claude-sonnet-5-6 | none | 0 | 1 | 0 | 32 | 1 | 0 | 0 | 0 |
| claude-sonnet-5-6 | spaghetti | 2 | 0 | 0 | 0 | 0 | 21 | 0 | 0 |
| claude-sonnet-5-6 | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| gemini-4-neon | none | 0 | 1 | 0 | 33 | 0 | 0 | 0 | 0 |
| gemini-4-neon | spaghetti | 3 | 0 | 2 | 0 | 0 | 18 | 0 | 0 |
| gemini-4-neon | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| gpt-6-2-astra | none | 0 | 1 | 0 | 33 | 0 | 0 | 0 | 0 |
| gpt-6-2-astra | spaghetti | 2 | 0 | 2 | 0 | 0 | 19 | 0 | 0 |
| gpt-6-2-astra | underextrusion | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |

## Defect-type slices

| model | defect type | n | type acc | exact acc |
| --- | --- | ---: | ---: | ---: |
| claude-opus-5-6 | none | 34 | 0.941 | 0.941 |
| claude-opus-5-6 | spaghetti | 23 | 0.870 | 0.870 |
| claude-opus-5-6 | underextrusion | 4 | 0.750 | 0.250 |
| claude-sonnet-5-6 | none | 34 | 0.941 | 0.941 |
| claude-sonnet-5-6 | spaghetti | 23 | 0.913 | 0.870 |
| claude-sonnet-5-6 | underextrusion | 4 | 0.750 | 0.750 |
| gemini-4-neon | none | 34 | 0.971 | 0.971 |
| gemini-4-neon | spaghetti | 23 | 0.783 | 0.783 |
| gemini-4-neon | underextrusion | 4 | 0.750 | 0.250 |
| gpt-6-2-astra | none | 34 | 0.971 | 0.971 |
| gpt-6-2-astra | spaghetti | 23 | 0.826 | 0.826 |
| gpt-6-2-astra | underextrusion | 4 | 0.750 | 0.250 |

Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged. Group-macro exact accuracy averages per-source-group exact accuracy so multi-frame events do not dominate the row-level score; all-in-group exact is stricter and requires every scored row in a group to be exact.
