---
title: Credit Card Fraud Detection
short: Credit Card Fraud
summary: Two days of European card transactions from September 2013, 284,807 rows with 492 frauds, anonymised by PCA and ordered in time.
domain: Finance (card payments)
modality: Tabular sequence
provenance: Real
access: Login
caveat: false
year: 2015
size: "284,807 transactions"
channels: "30 features (Time, Amount and 28 PCA components V1 to V28)"
sampling: "Irregular (event times in seconds from the first transaction)"
anomaly_types: "Fraudulent transactions"
labels: "Binary Class per transaction"
anomaly_rate: "492 frauds (0.172 %)"
license: "See Kaggle page (Open Database / Database Contents licence listed)"
released: "2015 (ULB Machine Learning Group and Worldline)"
source: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
paper: https://doi.org/10.1109/SSCI.2015.33
---

# Credit Card Fraud Detection

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Tabular sequence</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-login">Login required</span></div>

<p class="ds-lede">Two days of European card transactions from September 2013, 284,807 rows with 492 frauds, anonymised by PCA and ordered in time.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Finance (card payments) |
| Modality | Tabular sequence |
| Size | 284,807 transactions |
| Channels | 30 features (Time, Amount and 28 PCA components V1 to V28) |
| Sampling | Irregular (event times in seconds from the first transaction) |
| Anomaly types | Fraudulent transactions |
| Labels | Binary Class per transaction |
| Anomaly rate | 492 frauds (0.172 %) |
| License | See Kaggle page (Open Database / Database Contents licence listed) |
| Released | 2015 (ULB Machine Learning Group and Worldline) |
| Links | [Source](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) · [Paper](https://doi.org/10.1109/SSCI.2015.33) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on Kaggle, which requires an account. The diagram shows how the features were produced.

```mermaid
flowchart LR
  A[Card transactions<br/>2 days, Sept 2013] --> B[Confidential raw features]
  B --> C[PCA] --> D[V1 ... V28]
  A --> E[Time<br/>seconds since first row]
  A --> F[Amount]
  A --> G[Class<br/>0 genuine, 1 fraud]
```

## Origin and collection

The dataset was released by the Machine Learning Group of the Université Libre de Bruxelles together with Worldline. It contains transactions made by European cardholders over two days. To protect confidentiality, the original features were transformed with principal component analysis; only `Time` and `Amount` are given in their original form.

## Anomalies and labels

Each transaction carries a binary `Class` label for fraud. With 492 frauds among 284,807 transactions, the positive class is 0.172 % of the data. The dataset was used by Dal Pozzolo et al. to study probability calibration under undersampling.

## Format and access

A single CSV file, downloadable from Kaggle after signing in. It is also mirrored by OpenML.

## Known issues

- **Not a regular time series.** Rows are individual events ordered in time, with no per-card identifier, so sequence models cannot follow a cardholder.
- **Opaque features.** The PCA components cannot be interpreted, which limits error analysis.
- **Use precision-recall metrics.** At 0.17 % positives, ROC-AUC and accuracy are dominated by the majority class.

## Citation

```bibtex
@inproceedings{dalpozzolo2015calibrating,
  title     = {Calibrating Probability with Undersampling for Unbalanced Classification},
  author    = {Dal Pozzolo, Andrea and Caelen, Olivier and Johnson, Reid A. and Bontempi, Gianluca},
  booktitle = {2015 IEEE Symposium Series on Computational Intelligence (SSCI)},
  pages     = {159--166},
  year      = {2015},
  doi       = {10.1109/SSCI.2015.33}
}
```
