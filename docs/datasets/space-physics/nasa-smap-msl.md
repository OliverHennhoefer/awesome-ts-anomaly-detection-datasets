---
title: NASA SMAP and MSL
short: NASA SMAP & MSL
summary: Expert-labelled telemetry channels from the Soil Moisture Active Passive satellite and the Curiosity rover, released with Telemanom and among the most widely used, and most criticised, TSAD benchmarks.
domain: Spacecraft telemetry
modality: Multivariate
provenance: Real
access: Open
caveat: true
year: 2018
size: "82 channels (55 SMAP, 27 MSL), each with separate train and test series of a few thousand steps"
channels: "Per channel: 1 continuous telemetry value plus 24 (SMAP) or 54 (MSL) one-hot command dimensions"
sampling: "Anonymised, regularised time steps"
anomaly_types: "105 labelled anomalies: 62 point and 43 contextual (from incident reports)"
labels: "Anomaly sequences per channel (start, end) with point/contextual class"
anomaly_rate: "Often above 10 % of a channel's test series (see figure)"
license: "Apache 2.0 (Telemanom repository)"
released: "2018, with Telemanom (KDD 2018)"
source: https://github.com/khundman/telemanom
paper: https://dl.acm.org/doi/10.1145/3219819.3219845
---

# NASA SMAP and MSL

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Expert-labelled telemetry channels from the Soil Moisture Active Passive satellite and the Curiosity rover, released with Telemanom and among the most widely used, and most criticised, TSAD benchmarks.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Spacecraft telemetry |
| Modality | Multivariate |
| Size | 82 channels (55 SMAP, 27 MSL), each with separate train and test series of a few thousand steps |
| Channels | Per channel: 1 continuous telemetry value plus 24 (SMAP) or 54 (MSL) one-hot command dimensions |
| Sampling | Anonymised, regularised time steps |
| Anomaly types | 105 labelled anomalies: 62 point and 43 contextual (from incident reports) |
| Labels | Anomaly sequences per channel (start, end) with point/contextual class |
| Anomaly rate | Often above 10 % of a channel's test series (see figure) |
| License | Apache 2.0 (Telemanom repository) |
| Released | 2018, with Telemanom (KDD 2018) |
| Links | [Source](https://github.com/khundman/telemanom) · [Paper](https://dl.acm.org/doi/10.1145/3219819.3219845) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Anomaly density and position for SMAP and MSL channels](../../assets/figures/nasa-smap-msl/labels.png)
  <figcaption>Left: share of each channel's test series that is labelled anomalous. Right: where anomalies sit within their test series. Computed from <code>labeled_anomalies.csv</code> in the Telemanom repository.</figcaption>
</figure>

## Origin and collection

Kyle Hundman and colleagues at NASA's Jet Propulsion Laboratory released the data with **Telemanom**, an LSTM forecaster with non-parametric dynamic thresholding. Telemetry was taken from two missions, SMAP (an Earth-observing satellite) and MSL (the Curiosity rover), anonymised, scaled to [−1, 1], and paired with encoded command information. Anomalies were labelled from Incident Surprise Anomaly (ISA) reports written by mission operators.

## Anomalies and labels

`labeled_anomalies.csv` lists, for each channel, the anomalous index ranges in the test series and whether each is a *point* or *contextual* anomaly. The **OmniAnomaly** repository later concatenated all channels of each spacecraft into one multivariate "SMAP" and "MSL" dataset; most deep TSAD papers use that version.

## Format and access

Telemanom stores the data as NumPy arrays (`train/<channel>.npy`, `test/<channel>.npy`) in an archive linked from its README (hosted on Amazon S3), together with the label CSV in the repository. TimeSeAD, TSB-AD and mTSBench provide loaders.

## Known issues

- **Not really multivariate.** Each series has a single continuous channel; the remaining dimensions are binary command flags. Concatenating channels as in OmniAnomaly creates a "multivariate" dataset whose channels come from unrelated subsystems.
- **Dense and late anomalies.** Many channels have a large labelled share, and anomalies cluster towards the end of the test series (figure), which rewards positional bias (Wu and Keogh).
- **Label ambiguity.** Some labelled ranges are hard to justify from the signal alone; some obvious deviations are unlabelled.
- Point-adjusted F1 is strongly inflated on both sets.

## Citation

```bibtex
@inproceedings{hundman2018telemanom,
  title     = {Detecting Spacecraft Anomalies Using {LSTMs} and Nonparametric Dynamic Thresholding},
  author    = {Hundman, Kyle and Constantinou, Valentino and Laporte, Christopher and Colwell, Ian and Soderstrom, Tom},
  booktitle = {Proceedings of the 24th ACM SIGKDD International Conference on Knowledge Discovery \& Data Mining},
  pages     = {387--395},
  year      = {2018},
  doi       = {10.1145/3219819.3219845}
}
```
