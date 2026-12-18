# Published research

## Pavement roughness

[Horizon-dependent pavement roughness forecasting with machine learning and treatment history](https://doi.org/10.1080/10298436.2026.2734207) · International Journal of Pavement Engineering

[Point performance](Table01_treatment_free_point_performance.csv) comes from Table 1 of the v1.4.0 reproducibility archive. At horizon three the P2 model recorded a mean absolute error of 0.11448, compared with 0.12486 for persistence. The samples differ by horizon. The offline check compares both models within each horizon.

## Railway building exposure

[Validation-Aware Building-Exposure Screening along the Lagos–Ibadan Standard Gauge Railway](https://doi.org/10.1093/iti/liag020) · Intelligent Transportation Infrastructure

[Out-of-fold metrics](model_metrics_pooled_oof.csv) distinguish repeated observations from location-level predictions. The offline check reconstructs F1 from the true positives, false positives and false negatives in each row. Building exposure is a screening measure. It does not establish a legal encroachment.

These are selected outputs from the two research archives. The original training data and full training pipelines are outside this repository. See the [verification script](../verify.py).
