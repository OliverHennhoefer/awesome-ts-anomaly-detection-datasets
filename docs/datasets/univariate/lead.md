---
title: "LEAD1.0: Large-scale Energy Anomaly Detection"
short: LEAD1.0
summary: Year-long hourly electricity readings from 1,413 commercial-building smart meters, manually annotated for point and sequential anomalies, built on the ASHRAE Great Energy Predictor III data.
domain: Building energy
modality: Univariate
provenance: Real
access: Open
caveat: false
year: 2022
size: "1,413 meter series, one year of hourly readings each (about 8,760 points); a 200-building sample is in the repository"
channels: "1 electricity meter per building, plus building metadata and weather covariates from the parent dataset"
sampling: "1 hour"
anomaly_types: "Point outliers (spikes, drops) and sequential anomalies such as flat lines and abnormal consumption periods"
labels: "Manual point-wise annotation with a purpose-built R/Shiny labelling tool"
anomaly_rate: "2.1 % of readings in the public 200-building sample"
license: "See repository; the underlying ASHRAE data carries Kaggle competition terms"
released: "2022 (BuildSys / e-Energy community; Kaggle competition)"
source: https://github.com/samy101/lead-dataset
paper: https://www.samy101.com/assets/pdf/2022-eenergy-lead.pdf
---

# LEAD1.0

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Year-long hourly electricity readings from 1,413 commercial-building smart meters, manually annotated for point and sequential anomalies, built on the ASHRAE Great Energy Predictor III data.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Building energy |
| Modality | Univariate |
| Size | 1,413 meter series, one year of hourly readings each (about 8,760 points); a 200-building sample is in the repository |
| Channels | 1 electricity meter per building, plus building metadata and weather covariates from the parent dataset |
| Sampling | 1 hour |
| Anomaly types | Point outliers (spikes, drops) and sequential anomalies such as flat lines and abnormal consumption periods |
| Labels | Manual point-wise annotation with a purpose-built R/Shiny labelling tool |
| Anomaly rate | 2.1 % of readings in the public 200-building sample |
| License | See repository; the underlying ASHRAE data carries Kaggle competition terms |
| Released | 2022 (BuildSys / e-Energy community; Kaggle competition) |
| Links | [Source](https://github.com/samy101/lead-dataset) · [Paper](https://www.samy101.com/assets/pdf/2022-eenergy-lead.pdf) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![One building's hourly meter readings with labelled anomalies](../../assets/figures/lead/series.png)
  <figcaption>One building from the public 200-building sample (<code>lead1.0-small.csv</code>). Red points are readings labelled anomalous by the annotators.</figcaption>
</figure>

## Origin and collection

LEAD1.0 re-annotates the electricity meters of the [ASHRAE Great Energy Predictor III](https://www.kaggle.com/c/ashrae-energy-prediction/) competition, which collected hourly smart-meter readings from commercial and institutional buildings across several sites worldwide during 2016. The authors selected 1,413 electricity meters and labelled anomalous readings by hand, then benchmarked eight anomaly detectors on the result. A subset was used in the Kaggle "Large-scale Energy Anomaly Detection" community competition in 2022 (200 buildings for training, 206 for testing).

## Anomalies and labels

Annotators marked individual readings as anomalous. The labelled behaviour covers isolated spikes and drops as well as longer stretches such as constant readings or periods of unusually high or low consumption. Missing readings are present (about 6 % of rows in the public sample have an empty `meter_reading`), and how they are handled affects results.

<figure markdown="span">
  ![Histogram of anomaly rates per building](../../assets/figures/lead/rates.png)
  <figcaption>Share of labelled readings per building in the public sample. Computed from the released CSV.</figcaption>
</figure>

## Format and access

The repository contains `data/lead1.0-small.zip` with one CSV (`building_id`, `timestamp`, `meter_reading`, `anomaly`). Building metadata and weather covariates can be joined from the original ASHRAE files. The labelling tool (`AnomalyAnnotator/`) is included and can be reused.

## Known issues

- Labels come from visual inspection by the authors, not from building operators, so ambiguous periods (holidays, schedule changes) may be labelled inconsistently.
- The repository states that the complete 1,000+ building release would follow the competition; check which part you are using.
- ASHRAE meter readings have known unit and site-level quirks (for example, a site recorded in different units); these are inherited.

## Citation

```bibtex
@inproceedings{gulati2022lead,
  title     = {{LEAD1.0}: A Large-scale Annotated Dataset for Energy Anomaly Detection in Commercial Buildings},
  author    = {Gulati, Manoj and Arjunan, Pandarasamy},
  booktitle = {Proceedings of the Thirteenth ACM International Conference on Future Energy Systems (e-Energy '22)},
  pages     = {485--488},
  year      = {2022},
  doi       = {10.1145/3538637.3539761}
}
```
