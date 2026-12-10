---
title: Pooled Server Metrics (PSM)
short: PSM
summary: Anonymised per-minute metrics from eBay application server nodes, released with RANSynCoders as a real multivariate benchmark with labels from engineers.
domain: IT operations
modality: Multivariate
provenance: Real
access: Open
caveat: true
year: 2021
size: "Train 132,481 rows, test 87,841 rows"
channels: "25 anonymised features"
sampling: "1 minute"
anomaly_types: "Operational anomalies on pooled server nodes, often long contiguous segments"
labels: "Point-wise test labels by engineers and application experts; training data unlabelled"
anomaly_rate: "27.8 % of test points (72 labelled segments)"
license: "CC BY 4.0 (data folder)"
released: "2021, with RANSynCoders (KDD 2021)"
source: https://github.com/eBay/RANSynCoders/tree/main/data
paper: https://dl.acm.org/doi/10.1145/3447548.3467174
---

# Pooled Server Metrics (PSM)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Anonymised per-minute metrics from eBay application server nodes, released with RANSynCoders as a real multivariate benchmark with labels from engineers.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | IT operations |
| Modality | Multivariate |
| Size | Train 132,481 rows, test 87,841 rows |
| Channels | 25 anonymised features |
| Sampling | 1 minute |
| Anomaly types | Operational anomalies on pooled server nodes, often long contiguous segments |
| Labels | Point-wise test labels by engineers and application experts; training data unlabelled |
| Anomaly rate | 27.8 % of test points (72 labelled segments) |
| License | CC BY 4.0 (data folder) |
| Released | 2021, with RANSynCoders (KDD 2021) |
| Links | [Source](https://github.com/eBay/RANSynCoders/tree/main/data) · [Paper](https://dl.acm.org/doi/10.1145/3447548.3467174) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Six PSM features over part of the test split with labelled anomalies](../../assets/figures/psm/series.png)
  <figcaption>Part of the PSM test split: the six most variable features in this window, with labelled anomalous segments shaded. Note how much of the window is labelled.</figcaption>
</figure>

## Origin and collection

PSM was released by eBay with **RANSynCoders** (Abdulaal, Liu and Lancewicki, KDD 2021), a method for asynchronous multivariate anomaly detection and localisation. The features are metrics collected from multiple application server nodes at eBay, pooled and anonymised; feature names are `feature_0` to `feature_24`.

## Anomalies and labels

Test labels were produced by engineers and application experts. Training data is unlabelled and is known to contain anomalies, so "normal-only" training cannot be assumed. Labelled segments range from a handful of minutes to several thousand.

## Format and access

`data/train.csv`, `data/test.csv` and `data/test_label.csv`; the first column, `timestamp_(min)`, is a minute counter. About 2 % of training rows contain missing values (4,195 `NaN` cells in total).

## Known issues

- **High anomaly density.** Over a quarter of the test points are labelled anomalous, far from the rare-event setting most methods assume, and point-adjusted F1 is especially inflated at this density.
- **Contaminated training data** with missing values that must be imputed.
- **Mostly univariate signatures.** Pinet et al. found that labelled segments in PSM essentially always show a deviation in at least one individual channel, so the dataset does not test cross-channel reasoning.

See [Evaluation pitfalls](../../guide/evaluation.md) for why density and point adjustment interact.

## Citation

```bibtex
@inproceedings{abdulaal2021ransyncoders,
  title     = {Practical Approach to Asynchronous Multivariate Time Series Anomaly Detection and Localization},
  author    = {Abdulaal, Ahmed and Liu, Zhuanghua and Lancewicki, Tomer},
  booktitle = {Proceedings of the 27th ACM SIGKDD Conference on Knowledge Discovery \& Data Mining},
  pages     = {2485--2494},
  year      = {2021},
  doi       = {10.1145/3447548.3467174}
}
```
