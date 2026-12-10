---
title: Microsoft Cloud Monitoring Dataset
short: Microsoft Cloud Monitoring
summary: Real service and client telemetry from Microsoft production systems, labelled point-wise by domain experts and published to evaluate anomaly detectors in cloud monitoring tools.
domain: Cloud telemetry
modality: Univariate
provenance: Real
access: Open
caveat: false
size: "60 CSV series in 9 folders (README describes 67 series in 8 domains); 225 k points in total"
channels: "1 per series"
sampling: "1 minute or 1 hour, depending on the series"
anomaly_types: "Spikes, drops, level shifts and outages in rates, latencies and crash counts"
labels: "Point-wise binary labels from domain experts, collected with an internal labelling tool"
anomaly_rate: "2.0 % of all points; 6 series contain no anomaly at all"
license: "MIT"
released: "Microsoft, GitHub"
source: https://github.com/microsoft/cloud-monitoring-dataset
---

# Microsoft Cloud Monitoring Dataset

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Real service and client telemetry from Microsoft production systems, labelled point-wise by domain experts and published to evaluate anomaly detectors in cloud monitoring tools.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Cloud telemetry |
| Modality | Univariate |
| Size | 60 CSV series in 9 folders (README describes 67 series in 8 domains); 225 k points in total |
| Channels | 1 per series |
| Sampling | 1 minute or 1 hour, depending on the series |
| Anomaly types | Spikes, drops, level shifts and outages in rates, latencies and crash counts |
| Labels | Point-wise binary labels from domain experts, collected with an internal labelling tool |
| Anomaly rate | 2.0 % of all points; 6 series contain no anomaly at all |
| License | MIT |
| Released | Microsoft, GitHub |
| Links | [Source](https://github.com/microsoft/cloud-monitoring-dataset) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Four series from different telemetry domains with labelled anomalies](../../assets/figures/microsoft-cloud-monitoring/series.png)
  <figcaption>One labelled series from each of four domains. Red points are expert labels. Y-axes are omitted because each series has its own unit.</figcaption>
</figure>

## Origin and collection

The series were derived from production telemetry of Microsoft online services and Windows clients and are used internally to develop and evaluate anomaly detection in Microsoft's cloud monitoring tools. The README lists the domains as store purchase counts by client type, database query rates per machine and per application context, incoming service API rate, outgoing API latency, Windows application crash rate by OS version and country, and web-app query rates to a service API.

<figure markdown="span">
  ![Bar chart of series per folder](../../assets/figures/microsoft-cloud-monitoring/domains.png)
  <figcaption>Number of CSV series per folder in the repository at the time of writing.</figcaption>
</figure>

## Anomalies and labels

Labels mark individual time stamps. They were produced either by domain experts directly or by data scientists with experts reviewing the result in a dedicated web tool. Several series deliberately contain no anomaly, to test false-positive behaviour.

## Format and access

Each series is a CSV with `TimeStamp` (ISO 8601), `Value` and `Label`, accompanied by a CSVW metadata JSON that describes the series. There is no predefined train/test split.

## Known issues

- The README and the repository disagree slightly on the number of series and domains; report the exact files you used.
- Labels are sparse points rather than intervals, so a detector that fires one step early or late is counted as a miss under strict point-wise scoring.

## Citation

```bibtex
@misc{microsoft_cloudmonitoring,
  title        = {Cloud Monitoring Dataset},
  author       = {{Microsoft}},
  howpublished = {\url{https://github.com/microsoft/cloud-monitoring-dataset}}
}
```
