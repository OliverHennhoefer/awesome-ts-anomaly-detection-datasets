---
title: SMTP (KDD Cup 1999 subset)
short: SMTP
summary: The SMTP-service subset of the KDD Cup 1999 network connection records, reduced to three features and used as an outlier-detection benchmark.
domain: Network security
modality: Tabular
provenance: Induced
access: Open
caveat: true
year: 2004
size: "95,156 records in the common ODDS version; scikit-learn's default 10 % subset is smaller"
channels: "3 (duration, src_bytes, dst_bytes, log-transformed)"
sampling: "None (connection records, no timestamps)"
anomaly_types: "Attack connections from the simulated DARPA 1998 intrusion data"
labels: "Binary (normal or attack)"
anomaly_rate: "30 anomalies in the ODDS version (0.03 %)"
license: "KDD Cup 1999 data (UCI); scikit-learn loader BSD-3-Clause"
released: "Subset defined by Yamanishi et al. (2004)"
source: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_kddcup99.html
paper: https://doi.org/10.1023/B:DAMI.0000023676.72185.7c
---

# SMTP (KDD Cup 1999 subset)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Tabular</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">The SMTP-service subset of the KDD Cup 1999 network connection records, reduced to three features and used as an outlier-detection benchmark.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Network security |
| Modality | Tabular |
| Size | 95,156 records in the common ODDS version; scikit-learn's default 10 % subset is smaller |
| Channels | 3 (duration, src_bytes, dst_bytes, log-transformed) |
| Sampling | None (connection records, no timestamps) |
| Anomaly types | Attack connections from the simulated DARPA 1998 intrusion data |
| Labels | Binary (normal or attack) |
| Anomaly rate | 30 anomalies in the ODDS version (0.03 %) |
| License | KDD Cup 1999 data (UCI); scikit-learn loader BSD-3-Clause |
| Released | Subset defined by Yamanishi et al. (2004) |
| Links | [Source](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_kddcup99.html) · [Paper](https://doi.org/10.1023/B:DAMI.0000023676.72185.7c) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The scikit-learn loader downloads from a host that was not reachable when these pages were built. The diagram shows how the subset is derived.

```mermaid
flowchart LR
  A[DARPA 1998<br/>simulated network traffic] --> B[KDD Cup 1999<br/>connection records]
  B --> C[logged_in = 1]
  C --> D[service = smtp]
  D --> E[3 features, log-scaled]
  E --> F[SMTP subset<br/>normal vs attack]
```

## Origin and collection

KDD Cup 1999 converted the simulated DARPA 1998 intrusion-detection traffic into connection records with 41 features. Yamanishi et al. built the SMTP and HTTP subsets by keeping logged-in connections for one service and three numeric features, making the attack class rare. The subset was later included in ODDS and in `sklearn.datasets.fetch_kddcup99(subset="smtp")`.

## Anomalies and labels

Connections labelled as attacks in KDD Cup 1999 are anomalies; all other connections are normal.

## Format and access

Loaded with scikit-learn (`fetch_kddcup99(subset="smtp", percent10=False)` for the full set) or downloaded from ODDS as a MATLAB file.

## Known issues

- **No time axis.** These are tabular records, not a time series; sequence models gain nothing from the row order.
- **Old, simulated traffic** with heavy duplication and known artefacts in the DARPA data.
- **Very few anomalies.** Thirty positives make scores unstable.

## Citation

```bibtex
@article{yamanishi2004online,
  title   = {On-Line Unsupervised Outlier Detection Using Finite Mixtures with Discounting Learning Algorithms},
  author  = {Yamanishi, Kenji and Takeuchi, Jun-ichi and Williams, Graham and Milne, Peter},
  journal = {Data Mining and Knowledge Discovery},
  volume  = {8},
  number  = {3},
  pages   = {275--300},
  year    = {2004},
  doi     = {10.1023/B:DAMI.0000023676.72185.7c}
}
```
