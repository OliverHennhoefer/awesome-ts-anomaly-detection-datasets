---
title: Numenta Anomaly Benchmark (NAB)
short: NAB
summary: A streaming benchmark of 58 labelled univariate series, real and artificial, with anomaly windows and a scoring function that rewards early detection.
domain: Benchmark collection (streaming)
modality: Univariate
provenance: Mixed
access: Open
caveat: true
year: 2015
size: "58 series, about 1,000 to 22,000 points each (≈ 366 k points)"
channels: "1 per series"
sampling: "Series-specific (5 minutes is common)"
anomaly_types: "Real incidents (server failures, traffic events, ad-exchange anomalies) and artificial spikes, level shifts and noise"
labels: "Anomaly windows centred on hand-labelled anomaly points; window length set from series length"
anomaly_rate: "116 windows; windows cover about 10 % of each labelled series by design"
license: "MIT-style (repository)"
released: "2015 (ICMLA); maintained by Numenta"
source: https://github.com/numenta/NAB
paper: https://arxiv.org/abs/1510.03336
---

# Numenta Anomaly Benchmark (NAB)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">A streaming benchmark of 58 labelled univariate series, real and artificial, with anomaly windows and a scoring function that rewards early detection.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection (streaming) |
| Modality | Univariate |
| Size | 58 series, about 1,000 to 22,000 points each (≈ 366 k points) |
| Channels | 1 per series |
| Sampling | Series-specific (5 minutes is common) |
| Anomaly types | Real incidents (server failures, traffic events, ad-exchange anomalies) and artificial spikes, level shifts and noise |
| Labels | Anomaly windows centred on hand-labelled anomaly points; window length set from series length |
| Anomaly rate | 116 windows; windows cover about 10 % of each labelled series by design |
| License | MIT-style (repository) |
| Released | 2015 (ICMLA); maintained by Numenta |
| Links | [Source](https://github.com/numenta/NAB) · [Paper](https://arxiv.org/abs/1510.03336) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Machine temperature series with NAB anomaly windows](../../assets/figures/nab/series.png)
  <figcaption><code>realKnownCause/machine_temperature_system_failure</code> with its four NAB anomaly windows. The windows are wide; the scoring rewards a detection early in the window.</figcaption>
</figure>

## Origin and collection

NAB was created by Alexander Lavin and Subutai Ahmad at Numenta to evaluate detectors in a streaming setting, where each point must be scored as it arrives. It collects real series from AWS CloudWatch server metrics, online advertising click rates, freeway traffic, Twitter mention volumes and known incidents (for example a machine temperature failure and NYC taxi demand), plus artificial series with and without anomalies.

<figure markdown="span">
  ![Series per NAB category](../../assets/figures/nab/composition.png)
  <figcaption>Series per category, counted from <code>labels/combined_windows.json</code>.</figcaption>
</figure>

## Anomalies and labels

Labellers marked anomaly points following written guidelines; the labels were combined and each point expanded into a **window**. The total window length is 10 % of the series length, divided among its anomalies. The NAB score uses a scaled sigmoid within each window so that early detections earn more, penalises false positives outside windows, and has three application profiles (standard, reward low false positives, reward low false negatives).

## Format and access

`data/<category>/<series>.csv` (`timestamp`, `value`), `labels/combined_windows.json` and the scoring code. Many collections redistribute NAB series (TSB-AD, TSB-UAD, TimeEval, TimeSeriesBench).

## Known issues

- **Trivial and mislabelled cases.** Wu and Keogh show that many NAB anomalies can be found with one-line rules, and that some labels are missing or questionable.
- **Positional bias.** Several labelled anomalies sit near the end of the series.
- **Wide windows** make point-wise metrics misleading; conversely, the NAB score has been criticised for its sensitivity to window placement. Report a second metric.

## Citation

```bibtex
@inproceedings{lavin2015nab,
  title     = {Evaluating Real-Time Anomaly Detection Algorithms -- The {Numenta} Anomaly Benchmark},
  author    = {Lavin, Alexander and Ahmad, Subutai},
  booktitle = {2015 IEEE 14th International Conference on Machine Learning and Applications (ICMLA)},
  pages     = {38--44},
  year      = {2015},
  doi       = {10.1109/ICMLA.2015.141}
}
```
