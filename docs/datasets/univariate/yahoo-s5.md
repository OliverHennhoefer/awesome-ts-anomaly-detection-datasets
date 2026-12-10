---
title: Yahoo! Webscope S5
short: Yahoo S5
summary: The classic labelled anomaly benchmark from Yahoo Research, with real production traffic series (A1) and three synthetic benchmarks (A2 to A4).
domain: Web operations
modality: Univariate
provenance: Mixed
access: Gated
caveat: true
year: 2015
size: "367 series: A1 67 real, A2 100, A3 100 and A4 100 synthetic; roughly 1,400 to 1,700 points each"
channels: "1 per series"
sampling: "Hourly (A1); unit steps (A2 to A4)"
anomaly_types: "A1: real traffic anomalies; A2: synthetic outliers; A3: outliers on seasonal series; A4: outliers plus change points"
labels: "Point-wise is_anomaly (A1 labelled by editors; A2 to A4 known by construction); A3/A4 also flag change points"
anomaly_rate: "Typically below 2 % per series; varies widely in A1"
license: "Yahoo Webscope data agreement (research use, no redistribution)"
released: "2015 (Yahoo Webscope S5, labelled anomaly detection v1.0)"
source: https://huggingface.co/datasets/YahooResearch/ydata-labeled-time-series-anomalies-v1_0
paper: https://dl.acm.org/doi/10.1145/2783258.2788611
---

# Yahoo! Webscope S5

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-gated">Gated download</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">The classic labelled anomaly benchmark from Yahoo Research, with real production traffic series (A1) and three synthetic benchmarks (A2 to A4).</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Web operations |
| Modality | Univariate |
| Size | 367 series: A1 67 real, A2 100, A3 100 and A4 100 synthetic; roughly 1,400 to 1,700 points each |
| Channels | 1 per series |
| Sampling | Hourly (A1); unit steps (A2 to A4) |
| Anomaly types | A1: real traffic anomalies; A2: synthetic outliers; A3: outliers on seasonal series; A4: outliers plus change points |
| Labels | Point-wise is_anomaly (A1 labelled by editors; A2 to A4 known by construction); A3/A4 also flag change points |
| Anomaly rate | Typically below 2 % per series; varies widely in A1 |
| License | Yahoo Webscope data agreement (research use, no redistribution) |
| Released | 2015 (Yahoo Webscope S5, labelled anomaly detection v1.0) |
| Links | [Source](https://huggingface.co/datasets/YahooResearch/ydata-labeled-time-series-anomalies-v1_0) · [Paper](https://dl.acm.org/doi/10.1145/2783258.2788611) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    S5 is distributed under the Yahoo Webscope terms, which require accepting a data agreement and prohibit redistribution. This site therefore shows no plots of the data itself.

```mermaid
flowchart TB
  S5["Yahoo S5 (367 series)"] --> A1["A1Benchmark · 67 series<br/>real Yahoo production traffic"]
  S5 --> A2["A2Benchmark · 100 series<br/>synthetic, outliers"]
  S5 --> A3["A3Benchmark · 100 series<br/>synthetic, seasonal + outliers"]
  S5 --> A4["A4Benchmark · 100 series<br/>synthetic, outliers + change points"]
```

## Origin and collection

S5 was released by Yahoo Research alongside EGADS, Yahoo's open-source framework for automated anomaly detection described by Laptev, Amizadeh and Flint (KDD 2015). The **A1** benchmark consists of real hourly traffic metrics from Yahoo properties with anomalies labelled by editors. **A2** to **A4** are generated series with controlled trend, seasonality and noise, into which outliers (and, in A4, change points) were inserted.

## Anomalies and labels

Each file has `timestamp`, `value` and `is_anomaly`; A3 and A4 also carry the generating components (`trend`, `noise`, `seasonality1` …) and a `changepoint` column. In the synthetic parts, labels are exact by construction; in A1 they reflect editorial judgement.

## Format and access

Obtain the data from the Hugging Face page above after accepting the Yahoo terms (the original Webscope portal used the same agreement). Redistribution, including inside benchmark collections, is restricted, which is why some suites ship download scripts instead of files.

## Known issues

- **Trivial anomalies.** Wu and Keogh show that a large share of S5 series can be solved by one-line rules such as thresholding the first difference, so S5 accuracy says little about a detector's ability to model temporal structure.
- **Label problems.** Audits report missing and questionable labels in A1.
- **Run-to-failure bias.** In many series the anomaly sits near the end, which rewards detectors that simply score late points higher.
- Barrish and van Vuuren recommend dropping A2 to A4 for headline results and keeping A1 only after filtering problematic series.

See [Benchmark quality](../../guide/benchmark-quality.md) for the general background.

## Citation

```bibtex
@inproceedings{laptev2015egads,
  title     = {Generic and Scalable Framework for Automated Time-series Anomaly Detection},
  author    = {Laptev, Nikolay and Amizadeh, Saeed and Flint, Ian},
  booktitle = {Proceedings of the 21st ACM SIGKDD International Conference on Knowledge Discovery and Data Mining},
  pages     = {1939--1947},
  year      = {2015},
  doi       = {10.1145/2783258.2788611}
}
```
