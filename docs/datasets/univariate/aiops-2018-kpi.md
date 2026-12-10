---
title: AIOps 2018 KPI Anomaly Detection
short: AIOps 2018 KPI
summary: Minute-level business and service KPIs from large Internet companies, released for the 2018 AIOps Challenge and widely reused as the "KPI" or "IOPS" dataset.
domain: IT operations
modality: Univariate
provenance: Real
access: Open
caveat: false
year: 2018
size: "26 KPIs, 2.48 M points in the preliminary training file; a separate final-round release"
channels: "1 per KPI (identified by a KPI ID hash)"
sampling: "Mostly 1 minute"
anomaly_types: "Spikes, dips, level shifts and short anomalous segments in operational KPIs"
labels: "Point-wise binary labels from operators of the originating services"
anomaly_rate: "2.2 % overall in the preliminary training file; 0.02 % to 8.2 % per KPI"
license: "MIT (repository)"
released: "2018, AIOps Challenge (Tsinghua NetMan lab)"
source: https://github.com/NetManAIOps/KPI-Anomaly-Detection
---

# AIOps 2018 KPI Anomaly Detection

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Minute-level business and service KPIs from large Internet companies, released for the 2018 AIOps Challenge and widely reused as the "KPI" or "IOPS" dataset.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | IT operations |
| Modality | Univariate |
| Size | 26 KPIs, 2.48 M points in the preliminary training file; a separate final-round release |
| Channels | 1 per KPI (identified by a KPI ID hash) |
| Sampling | Mostly 1 minute |
| Anomaly types | Spikes, dips, level shifts and short anomalous segments in operational KPIs |
| Labels | Point-wise binary labels from operators of the originating services |
| Anomaly rate | 2.2 % overall in the preliminary training file; 0.02 % to 8.2 % per KPI |
| License | MIT (repository) |
| Released | 2018, AIOps Challenge (Tsinghua NetMan lab) |
| Links | [Source](https://github.com/NetManAIOps/KPI-Anomaly-Detection) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Three KPIs from the preliminary training file with labelled anomalies shaded](../../assets/figures/aiops-2018-kpi/series.png)
  <figcaption>First two weeks of three KPIs from the preliminary training file: the median-rate KPI and the two most heavily labelled ones. Shaded spans are operator labels. Values are shown without units because the KPIs are anonymised.</figcaption>
</figure>

## Origin and collection

The data were released for the 2018 AIOps Challenge, organised by the NetMan group at Tsinghua University together with industry partners. Each series is a key performance indicator (KPI) such as a page-view count, a transaction rate or a service latency, recorded at a fixed interval by the monitoring system of a large Internet service. Identities of the companies and the KPIs are hidden behind 16-character hash IDs, and absolute values carry no business meaning.

The repository ships two releases: the **preliminary** round (`Preliminary_dataset/train.csv`, `test.csv`) and the **final** round (`Finals_dataset/phase2_train.csv.zip` plus a separate ground-truth HDF file for the test period). The final-round KPIs overlap with but are not identical to the preliminary ones, so state which release you use.

## Anomalies and labels

Labels are point-wise (`label` column, 1 = anomalous) and were produced by operators who know the underlying services. Anomalies are short in most KPIs, but a few series contain long labelled stretches, which is why the per-KPI anomaly rate spans more than two orders of magnitude.

<figure markdown="span">
  ![Histogram of anomaly rates across KPIs](../../assets/figures/aiops-2018-kpi/rates.png)
  <figcaption>Share of labelled points per KPI in the preliminary training file. Computed from the released CSV.</figcaption>
</figure>

## Format and access

One long CSV per split with columns `timestamp` (Unix seconds), `value`, `label` and `KPI ID`. Group by `KPI ID` and sort by timestamp to obtain individual series. Missing timestamps are not filled in, so resample if your method assumes a regular grid.

## Known issues

- Many collections redistribute these KPIs under the names **IOPS** or **KPI** (for example TSB-UAD and TSB-AD). Check which release and which subset a paper used before comparing numbers.
- Missing points appear as gaps in the timestamp sequence rather than as `NaN` rows.
- Because the KPIs are anonymised, domain knowledge cannot be used to validate labels.

## Citation

There is no dedicated data paper. Cite the challenge repository:

```bibtex
@misc{aiops2018kpi,
  title        = {{AIOps} Challenge 2018: {KPI} Anomaly Detection Dataset},
  author       = {{NetMan AIOps Lab, Tsinghua University}},
  year         = {2018},
  howpublished = {\url{https://github.com/NetManAIOps/KPI-Anomaly-Detection}}
}
```
