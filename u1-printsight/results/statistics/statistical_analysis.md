# Group-aware statistical analysis

Primary uncertainty intervals use deterministic cluster bootstrap resampling over source groups. This is the right unit because several frames can come from one physical print or event. Row-level Wilson intervals are included only as naive descriptive intervals; they do not account for within-group correlation.

Bootstrap iterations: **2000**; seed: **20261215**.

## Point estimates and group-cluster intervals

| model | metric | estimate | cluster bootstrap 95% CI | naive Wilson 95% CI | Wilson n |
| --- | --- | ---: | --- | --- | ---: |
| nvidia/Nemotron-3.5-Super-VL | exact accuracy | 0.836 | 0.709–0.929 | 0.724–0.908 | 61 |
| nvidia/Nemotron-3.5-Super-VL | false-alarm rate | 0.029 | 0.000–0.103 | 0.005–0.149 | 34 |
| nvidia/Nemotron-3.5-Super-VL | missed-defect rate | 0.185 | 0.038–0.375 | 0.082–0.367 | 27 |
| nvidia/Nemotron-3.5-Super-VL | missed print-kill rate | 0.217 | 0.059–0.412 | 0.097–0.419 | 23 |
| nvidia/Nemotron-3.5-Super-VL | group-macro exact | 0.804 | 0.714–0.898 | n/a | n/a |
| zai-org/GLM-5.3-Flash | exact accuracy | 0.754 | 0.604–0.871 | 0.633–0.845 | 61 |
| zai-org/GLM-5.3-Flash | false-alarm rate | 0.176 | 0.061–0.348 | 0.083–0.335 | 34 |
| zai-org/GLM-5.3-Flash | missed-defect rate | 0.037 | 0.000–0.130 | 0.007–0.183 | 27 |
| zai-org/GLM-5.3-Flash | missed print-kill rate | 0.000 | 0.000–0.000 | 0.000–0.143 | 23 |
| zai-org/GLM-5.3-Flash | group-macro exact | 0.708 | 0.606–0.823 | n/a | n/a |

## Paired model comparisons

Differences are first model minus second model, bootstrapped over the same resampled source groups for both models. Positive exact-accuracy differences favor the first model; positive false-alarm or missed-rate differences mean the first model is worse on that harm metric.

| comparison | metric | observed difference | cluster bootstrap 95% CI | empirical two-sided p |
| --- | --- | ---: | --- | ---: |
| nvidia/Nemotron-3.5-Super-VL − zai-org/GLM-5.3-Flash | exact accuracy | 0.082 | -0.030–0.209 | 0.194 |
| nvidia/Nemotron-3.5-Super-VL − zai-org/GLM-5.3-Flash | false-alarm rate | -0.147 | -0.300–-0.040 | 0.014 |
| nvidia/Nemotron-3.5-Super-VL − zai-org/GLM-5.3-Flash | missed-defect rate | 0.148 | 0.000–0.333 | 0.119 |
| nvidia/Nemotron-3.5-Super-VL − zai-org/GLM-5.3-Flash | missed print-kill rate | 0.217 | 0.062–0.409 | 0.014 |
| nvidia/Nemotron-3.5-Super-VL − zai-org/GLM-5.3-Flash | group-macro exact | 0.095 | -0.009–0.200 | 0.109 |

## Interpretation boundary

These intervals quantify sampling uncertainty conditional on this small, convenience-licensed seed and its current labels. They do not correct label noise, selection bias, camera-domain bias, or the fact that all U1 positives come from one physical event. A label audit can change the labels themselves; this analysis says nothing about the probability of such corrections.

A bootstrap percentile interval of 0.000–0.000 for a zero-numerator rate is degenerate: it means no failures occurred in the observed/resampled rows, not that the true risk is zero. The naive Wilson upper bound is shown as a minimum descriptive upper scale, but even it ignores group correlation.
