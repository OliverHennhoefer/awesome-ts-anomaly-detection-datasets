---
title: MetroPT-3
short: MetroPT-3
summary: Six months of sensor data from the air production unit of a Porto metro train compressor, with analogue pressures, temperature and current, digital control signals, and failures documented in maintenance reports.
domain: Railway predictive maintenance
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2021
size: "1,516,948 records, February to August 2020"
channels: "15 signals: 7 analogue (TP2, TP3, H1, DV pressure, reservoirs, oil temperature, motor current) and 8 digital (COMP, DV electric, towers, MPG, LPS, pressure switch, oil level, caudal impulses)"
sampling: "0.1 Hz (one record every 10 s; the UCI page also states 1 Hz logging on board)"
anomaly_types: "Air leaks in the compressor's air production unit (four reported events, all classed high stress)"
labels: "Failure intervals from the company's maintenance reports (not a per-point label column)"
anomaly_rate: "Four failure periods in six months"
license: "CC BY 4.0"
released: "2021 (DSAA paper); UCI record 2023"
source: https://archive.ics.uci.edu/dataset/791/metropt+3+dataset
paper: https://doi.org/10.1109/DSAA53316.2021.9564181
---

# MetroPT-3

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Six months of sensor data from the air production unit of a Porto metro train compressor, with analogue pressures, temperature and current, digital control signals, and failures documented in maintenance reports.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Railway predictive maintenance |
| Modality | Multivariate |
| Size | 1,516,948 records, February to August 2020 |
| Channels | 15 signals: 7 analogue (TP2, TP3, H1, DV pressure, reservoirs, oil temperature, motor current) and 8 digital (COMP, DV electric, towers, MPG, LPS, pressure switch, oil level, caudal impulses) |
| Sampling | 0.1 Hz (one record every 10 s; the UCI page also states 1 Hz logging on board) |
| Anomaly types | Air leaks in the compressor's air production unit (four reported events, all classed high stress) |
| Labels | Failure intervals from the company's maintenance reports (not a per-point label column) |
| Anomaly rate | Four failure periods in six months |
| License | CC BY 4.0 |
| Released | 2021 (DSAA paper); UCI record 2023 |
| Links | [Source](https://archive.ics.uci.edu/dataset/791/metropt+3+dataset) · [Paper](https://doi.org/10.1109/DSAA53316.2021.9564181) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on UCI, which was not reachable when the figures for this site were generated.

```mermaid
flowchart LR
  C["Compressor<br/>(motor current, oil temp)"] --> T["Air-drying towers"] --> R["Reservoirs"] --> B["Pneumatic consumers<br/>(brakes, suspension, doors)"]
  C -.-> S1["TP2, H1, Motor_current,<br/>Oil_temperature"]
  T -.-> S2["Towers, DV pressure"]
  R -.-> S3["TP3, Reservoirs"]
```

## Origin and collection

MetroPT was collected by Metro do Porto with researchers from INESC TEC and the University of Porto. Sensors were installed on the air production unit (APU) of a train's compressor, which supplies compressed air for braking and suspension. MetroPT-3 (February to August 2020) is the subset published on UCI and introduced by Davari et al. (DSAA 2021). The MetroPT dataset described in *Scientific Data* (2022) and archived on [Zenodo](https://zenodo.org/records/6854240) is a different collection (January to June 2022, 1 Hz, with GPS signals and three failures).

## Anomalies and labels

Failures are known from the company's failure reports: four air-leak events, listed with start and end times on the UCI page and in the paper. The data file itself has no label column.

```mermaid
gantt
  title Reported air-leak failures in MetroPT-3 (UCI failure table)
  dateFormat YYYY-MM-DD HH:mm
  axisFormat %d %b
  section Failures
  Air leak 1 :crit, 2020-04-18 00:00, 2020-04-18 23:59
  Air leak 2 :crit, 2020-05-29 23:30, 2020-05-30 06:00
  Air leak 3 :crit, 2020-06-05 10:00, 2020-06-07 14:30
  Air leak 4 :crit, 2020-07-15 14:30, 2020-07-15 19:00
```
 The authors highlight that predicting these failures early, before the train must be removed from service, is the practical goal.

## Format and access

One CSV with a timestamp and the 15 signals, available from the UCI page.

## Known issues

- Labels must be reconstructed from the failure table; several papers use slightly different intervals, and the published table contains apparent typos in event numbering and maintenance dates.
- Only a handful of failure events, all from one unit.

## Citation

```bibtex
@inproceedings{davari2021metropt,
  title     = {Predictive maintenance based on anomaly detection using deep learning for air production unit in the railway industry},
  author    = {Davari, Narjes and Veloso, Bruno and Ribeiro, Rita P. and Pereira, Pedro Mota and Gama, Jo{\~a}o},
  booktitle = {2021 IEEE 8th International Conference on Data Science and Advanced Analytics (DSAA)},
  year      = {2021},
  doi       = {10.1109/DSAA53316.2021.9564181}
}
```
