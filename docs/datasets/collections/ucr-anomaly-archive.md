---
title: UCR Time Series Anomaly Archive
short: UCR Anomaly Archive
summary: 250 univariate series, each with exactly one anomaly located after an anomaly-free training prefix, designed by Wu and Keogh to avoid the flaws of earlier benchmarks.
domain: Benchmark collection (many domains)
modality: Univariate
provenance: Mixed
access: Open
caveat: true
year: 2021
size: "250 series, from a few thousand to several hundred thousand points"
channels: "1"
sampling: "Series-specific"
anomaly_types: "One anomaly per series: natural (e.g. ECG, gait, respiration, insect EPG) or carefully synthesised"
labels: "Encoded in the file name: training end, anomaly start and anomaly end"
anomaly_rate: "Exactly one anomaly per series"
license: "Free for research (see archive page)"
released: "2021 (KDD Cup 2021; TKDE)"
source: https://www.cs.ucr.edu/~eamonn/time_series_data_2018/
paper: https://arxiv.org/abs/2009.13807
---

# UCR Time Series Anomaly Archive

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">250 univariate series, each with exactly one anomaly located after an anomaly-free training prefix, designed by Wu and Keogh to avoid the flaws of earlier benchmarks.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection (many domains) |
| Modality | Univariate |
| Size | 250 series, from a few thousand to several hundred thousand points |
| Channels | 1 |
| Sampling | Series-specific |
| Anomaly types | One anomaly per series: natural (e.g. ECG, gait, respiration, insect EPG) or carefully synthesised |
| Labels | Encoded in the file name: training end, anomaly start and anomaly end |
| Anomaly rate | Exactly one anomaly per series |
| License | Free for research (see archive page) |
| Released | 2021 (KDD Cup 2021; TKDE) |
| Links | [Source](https://www.cs.ucr.edu/~eamonn/time_series_data_2018/) · [Paper](https://arxiv.org/abs/2009.13807) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The ZIP archive is served from the UCR website, which was not reachable when the figures for this site were generated.

```mermaid
flowchart LR
  F["File name:<br/>NNN_UCR_Anomaly_&lt;name&gt;_&lt;trainEnd&gt;_&lt;start&gt;_&lt;end&gt;.txt"] --> T["[0, trainEnd)<br/>anomaly-free training prefix"]
  F --> A["[start, end]<br/>the single anomaly"]
```

## Origin and collection

Renjie Wu and Eamonn Keogh (UC Riverside) built the archive alongside their critique of existing benchmarks ("Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress", TKDE 2021). It was used in the KDD Cup 2021 anomaly detection competition. The series come from medicine, biology, industry, sports and other domains; where natural anomalies were not available, the authors inserted anomalies with care to keep them plausible and non-trivial.

## Anomalies and labels

Every series has exactly one anomaly, located after the training prefix. The design principles are: no trivial anomalies, realistic density, verified labels, and no positional shortcut beyond the fact that the anomaly is in the test part.

## Format and access

One ZIP file with 250 text files (one value per line); the anomaly location is in the file name. The original evaluation counts a series as solved if the top-scoring location falls within (or near) the anomaly.

## Known issues

- **Structural prior.** Knowing that there is exactly one anomaly, and that it lies in the test part, allows "top-1" strategies that are unavailable in real deployments; scores do not reflect multi-anomaly or contaminated-training settings.
- A few series have been reported as ambiguous or near-duplicate; TSB-AD includes a filtered subset.

## Citation

```bibtex
@article{wu2021ucr,
  title   = {Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress},
  author  = {Wu, Renjie and Keogh, Eamonn J.},
  journal = {IEEE Transactions on Knowledge and Data Engineering},
  year    = {2021},
  doi     = {10.1109/TKDE.2021.3112126}
}
```
