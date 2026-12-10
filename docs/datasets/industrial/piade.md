---
title: Packaging Industry Anomaly Detection (PIADE)
short: PIADE
summary: Two years of production-interval logs from five industrial packaging machines, with machine states, 133 alarm types and throughput, plus hourly aggregated sequences for anomaly detection and alarm forecasting.
domain: Manufacturing (packaging)
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2022
size: "429,394 production intervals (raw) and hourly sequences for 5 machines, 2020 to 2021"
channels: "Raw: state, alarm, input/output packages, speed per interval; hourly: state shares, state changes, alarm counters, state-transition counts"
sampling: "Event-based intervals (raw); 1 hour (aggregated)"
anomaly_types: "Downtime, performance loss and alarm episodes in real production"
labels: "No explicit anomaly label column; machine states and alarm codes serve as event information"
anomaly_rate: "Not defined by the publishers"
license: "CC BY 4.0"
released: "2022 (Zenodo v1.0.0)"
source: https://zenodo.org/records/7071747
---

# Packaging Industry Anomaly Detection (PIADE)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Two years of production-interval logs from five industrial packaging machines, with machine states, 133 alarm types and throughput, plus hourly aggregated sequences for anomaly detection and alarm forecasting.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Manufacturing (packaging) |
| Modality | Multivariate |
| Size | 429,394 production intervals (raw) and hourly sequences for 5 machines, 2020 to 2021 |
| Channels | Raw: state, alarm, input/output packages, speed per interval; hourly: state shares, state changes, alarm counters, state-transition counts |
| Sampling | Event-based intervals (raw); 1 hour (aggregated) |
| Anomaly types | Downtime, performance loss and alarm episodes in real production |
| Labels | No explicit anomaly label column; machine states and alarm codes serve as event information |
| Anomaly rate | Not defined by the publishers |
| License | CC BY 4.0 |
| Released | 2022 (Zenodo v1.0.0) |
| Links | [Source](https://zenodo.org/records/7071747) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo. No preview figure has been generated for this page.

```mermaid
stateDiagram-v2
  [*] --> production
  production --> performance_loss
  performance_loss --> production
  production --> downtime: alarm
  downtime --> production
  production --> idle
  idle --> production
  production --> scheduled_downtime
  scheduled_downtime --> production
```

## Origin and collection

PIADE was published by Galdi (a packaging machine manufacturer), Statwolf Data Science and the University of Padova within the EU Hubs4Data and Veneto VIR2EM projects. It covers five machines (`s_1` to `s_5`) over 2020 and 2021, with slightly different start dates per machine.

## Anomalies and labels

Each raw row is a production interval with one of five states (production, idle, downtime, performance loss, scheduled downtime), the triggering alarm if any (133 distinct alarm codes), and package counts and speed. The hourly file aggregates these into fixed-length feature vectors. There is no separate ground-truth anomaly column; users typically define anomalies from downtime or alarm events, or use the data for alarm forecasting.

## Format and access

Two CSV files: `raw_data.csv` (49 MB) and `sequences_1h_data.csv` (12 MB).

## Known issues

- Because anomalies are not labelled explicitly, each study must define its own target; document that definition.
- Event-based raw data needs careful conversion to regular time series.

## Citation

```bibtex
@misc{tosato2022piade,
  title     = {Packaging Industry Anomaly {DE}tection ({PIADE}) Dataset},
  author    = {Tosato, Diego and Convento, Enrico and Masiero, Chiara and Susto, Gian Antonio and Beghi, Alessandro},
  publisher = {Zenodo},
  year      = {2022},
  doi       = {10.5281/zenodo.7071747}
}
```
