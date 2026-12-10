---
title: Rate Anomalies
short: Rate Anomalies
summary: A Kaggle dataset of about 509,000 rows with 11 features and a very small number of labelled anomalies, useful for testing pipelines under extreme class imbalance.
domain: General (unspecified)
modality: Multivariate
provenance: Unspecified
access: Login
caveat: false
size: "About 509 k rows"
channels: "11 features"
sampling: "Not documented"
anomaly_types: "Not documented"
labels: "Binary label column"
anomaly_rate: "Very low"
license: "See Kaggle page"
released: "Kaggle"
source: https://www.kaggle.com/datasets/drscarlat/time-series
---

# Rate Anomalies

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--unspecified">Unspecified labels</span> <span class="ds-tag ds-tag--access-login">Login required</span></div>

<p class="ds-lede">A Kaggle dataset of about 509,000 rows with 11 features and a very small number of labelled anomalies, useful for testing pipelines under extreme class imbalance.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | General (unspecified) |
| Modality | Multivariate |
| Size | About 509 k rows |
| Channels | 11 features |
| Sampling | Not documented |
| Anomaly types | Not documented |
| Labels | Binary label column |
| Anomaly rate | Very low |
| License | See Kaggle page |
| Released | Kaggle |
| Links | [Source](https://www.kaggle.com/datasets/drscarlat/time-series) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on Kaggle, which requires an account. No preview figure has been generated.

## Origin and collection

The dataset was published on Kaggle with little documentation about its source system, the meaning of its features or how labels were produced. Its value lies in size and imbalance rather than in domain realism.

## Anomalies and labels

A binary label marks a very small number of rows as anomalous. Without provenance information, it is not possible to judge whether labels are complete or consistent.

## Format and access

CSV download from Kaggle after signing in.

## Known issues

- **Unclear provenance.** Prefer archival, paper-backed datasets for scientific claims; use this one for engineering tests such as checking that a pipeline handles extreme imbalance and long inputs.

## Citation

Cite the Kaggle page with access date.
