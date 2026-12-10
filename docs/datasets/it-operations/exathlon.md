---
title: Exathlon
short: Exathlon
summary: High-dimensional traces from repeated Apache Spark Streaming executions with six kinds of injected disturbances, labelled with root-cause and extended-effect intervals for explainable anomaly detection.
domain: IT operations (distributed stream processing)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2021
size: "93 traces from 10 Spark Streaming applications (59 undisturbed, 34 disturbed)"
channels: "2,283 Spark and OS metrics per trace (driver, executors, JVM, streaming statistics)"
sampling: "1 second"
anomaly_types: "Bursty input, bursty input until crash, stalled input, CPU contention, driver failure, executor failure"
labels: "Event table with root-cause start/end and extended-effect end per anomaly instance"
anomaly_rate: "109 labelled events in the 34 disturbed traces"
license: "Apache 2.0 (repository)"
released: "2021 (PVLDB)"
source: https://github.com/exathlonbenchmark/exathlon
paper: https://arxiv.org/abs/2010.05073
---

# Exathlon

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">High-dimensional traces from repeated Apache Spark Streaming executions with six kinds of injected disturbances, labelled with root-cause and extended-effect intervals for explainable anomaly detection.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | IT operations (distributed stream processing) |
| Modality | Multivariate |
| Size | 93 traces from 10 Spark Streaming applications (59 undisturbed, 34 disturbed) |
| Channels | 2,283 Spark and OS metrics per trace (driver, executors, JVM, streaming statistics) |
| Sampling | 1 second |
| Anomaly types | Bursty input, bursty input until crash, stalled input, CPU contention, driver failure, executor failure |
| Labels | Event table with root-cause start/end and extended-effect end per anomaly instance |
| Anomaly rate | 109 labelled events in the 34 disturbed traces |
| License | Apache 2.0 (repository) |
| Released | 2021 (PVLDB) |
| Links | [Source](https://github.com/exathlonbenchmark/exathlon) · [Paper](https://arxiv.org/abs/2010.05073) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Four Spark metrics from a trace with a bursty-input-until-crash event](../../assets/figures/exathlon/series.png)
  <figcaption>Trace <code>1_2_100000_68</code> from application 1, disturbed by bursty input until the job crashes. The shaded span is the root-cause interval from <code>ground_truth.csv</code>. Four of the 2,283 recorded metrics are shown.</figcaption>
</figure>

## Origin and collection

Exathlon was built by researchers at Ecole Polytechnique, Intel Labs and collaborators to benchmark not only anomaly *detection* but also *explanation discovery*. Ten Spark Streaming applications were run repeatedly on a four-node cluster for hours at a time, and every metric that Spark and the JVM expose was recorded each second. Some runs were left undisturbed; in others the authors injected one of six disturbance types at known times.

## Anomalies and labels

The ground-truth table records, for each injected event, the **root-cause interval** (when the disturbance was active) and an **extended-effect interval** (how long its effects lingered afterwards). Crash-type events have no extended effect. Twelve events of type `unknown` mark anomalies observed in the data whose cause was not injected deliberately.

<figure markdown="span">
  ![Counts of labelled events by type](../../assets/figures/exathlon/types.png)
  <figcaption>Labelled events by type, computed from <code>data/raw/ground_truth.csv</code>.</figcaption>
</figure>

## Format and access

Traces are zipped CSVs under `data/raw/app<k>/`, named `<app>_<type>_<input rate>_<id>`; large traces are split into multi-part archives (`.z01`, `.z02`). Run `extract_data.sh` from the repository root to unpack everything. The repository also contains the full pipeline (preprocessing, detectors, explainers, metrics) used in the paper.

## Known issues

- The disturbance types are coarse and visible in many channels at once, so per-trace detection is often easy; the hard part is the explanation task and generalising across applications.
- Disturbances were injected in a controlled cluster; production noise (co-tenancy, deployments) is absent.
- Different papers use different subsets of the 2,283 metrics. TimeSeAD and TSB-AD each ship their own preprocessing; state which one you used.

## Citation

```bibtex
@article{jacob2021exathlon,
  title   = {Exathlon: A Benchmark for Explainable Anomaly Detection over Time Series},
  author  = {Jacob, Vincent and Song, Fei and Stiegler, Arnaud and Rad, Bijan and Diao, Yanlei and Tatbul, Nesime},
  journal = {Proceedings of the VLDB Endowment},
  volume  = {14},
  number  = {11},
  pages   = {2613--2626},
  year    = {2021},
  doi     = {10.14778/3476249.3476307}
}
```
