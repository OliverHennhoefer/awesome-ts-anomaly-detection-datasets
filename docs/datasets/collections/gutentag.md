---
title: GutenTAG
short: GutenTAG
summary: A configurable generator of synthetic univariate and multivariate time series with labelled anomalies of many kinds, used to build the synthetic part of the TimeEval evaluation.
domain: Synthetic benchmark generator
modality: Univariate & multivariate
provenance: Synthetic
access: Open
caveat: true
year: 2022
size: "Unlimited (generator); the published TimeEval collection contains 193 GutenTAG series"
channels: "Configurable, 1 to many"
sampling: "Unit time steps"
anomaly_types: "Platform, variance, frequency, amplitude, pattern, pattern shift, extremum, mean shift, trend, mode correlation"
labels: "Exact by construction (is_anomaly column per channel)"
anomaly_rate: "Configurable"
license: "MIT"
released: "2022, with TimeEval (PVLDB)"
source: https://github.com/TimeEval/GutenTAG
paper: https://vldb.org/pvldb/vol15/p3678-schmidl.pdf
---

# GutenTAG

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate & multivariate</span> <span class="ds-tag ds-tag--synthetic">Synthetic anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">A configurable generator of synthetic univariate and multivariate time series with labelled anomalies of many kinds, used to build the synthetic part of the TimeEval evaluation.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Synthetic benchmark generator |
| Modality | Univariate & multivariate |
| Size | Unlimited (generator); the published TimeEval collection contains 193 GutenTAG series |
| Channels | Configurable, 1 to many |
| Sampling | Unit time steps |
| Anomaly types | Platform, variance, frequency, amplitude, pattern, pattern shift, extremum, mean shift, trend, mode correlation |
| Labels | Exact by construction (is_anomaly column per channel) |
| Anomaly rate | Configurable |
| License | MIT |
| Released | 2022, with TimeEval (PVLDB) |
| Links | [Source](https://github.com/TimeEval/GutenTAG) · [Paper](https://vldb.org/pvldb/vol15/p3678-schmidl.pdf) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Eight GutenTAG anomaly kinds on the same sine base](../../assets/figures/gutentag/kinds.png)
  <figcaption>Eight anomaly kinds generated with GutenTAG (seed 42) and injected in the middle of the same sine base oscillation. Generated for this page with <code>tools/docs/figures.py</code>.</figcaption>
</figure>

## Origin and collection

GutenTAG ("Good Time series Anomaly Generator") was written by Phillip Wenig and Sebastian Schmidl at the Hasso Plattner Institute as part of the TimeEval project. A YAML configuration describes each series: length, one or more **base oscillations** (sine, cosine, square, sawtooth, ECG, random walk, cylinder-bell-funnel, polynomial, random-mode jump, formula) per channel, noise, and a list of anomalies with position, length, channel and kind. GutenTAG writes the series, labels and metadata so that test sets with known properties can be generated reproducibly.

## Anomalies and labels

Because anomalies are injected, labels are exact. Anomaly kinds depend on the base oscillation (for example, frequency anomalies are meaningful for periodic bases only). Multivariate series can include anomalies on a subset of channels and correlated mode changes.

## Format and access

`pip install timeeval-gutentag`, then run `gutenTAG --config-yaml config.yaml` or use the Python API. Output is CSV per series plus an overview file.

## Known issues

- **Published collection artefact.** The TimeEval maintainers documented that most random-walk series in the published GutenTAG collection end with a steep smoothing artefact. The generator was fixed, but the published series were kept unchanged for reproducibility, so detectors can exploit the artefact on that collection.
- Synthetic anomalies are cleaner and more regular than real ones; use GutenTAG to probe specific capabilities, not to rank detectors for real deployments.

## Citation

```bibtex
@article{wenig2022timeeval,
  title   = {{TimeEval}: A Benchmarking Toolkit for Time Series Anomaly Detection Algorithms},
  author  = {Wenig, Phillip and Schmidl, Sebastian and Papenbrock, Thorsten},
  journal = {Proceedings of the VLDB Endowment},
  volume  = {15},
  number  = {12},
  pages   = {3678--3681},
  year    = {2022},
  doi     = {10.14778/3554821.3554873}
}
```
