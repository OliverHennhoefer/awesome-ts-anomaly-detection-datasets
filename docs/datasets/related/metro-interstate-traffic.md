---
title: Metro Interstate Traffic Volume
short: Metro Traffic
summary: Hourly westbound traffic volume on Interstate 94 between Minneapolis and St Paul from 2012 to 2018, with weather and holiday covariates and no anomaly labels.
domain: Traffic
modality: Multivariate
provenance: Unlabeled
access: Open
caveat: false
year: 2019
size: "48,204 hourly rows"
channels: "1 target (traffic volume) and 7 covariates (holiday, temperature, rain, snow, cloud cover, weather type and description)"
sampling: "Hourly, with gaps and duplicate timestamps"
anomaly_types: "None labelled; holidays and severe weather are natural candidate events"
labels: "None"
anomaly_rate: "Not applicable"
license: "CC BY 4.0 (UCI)"
released: "2019 (UCI Machine Learning Repository)"
source: https://archive.ics.uci.edu/dataset/492/metro+interstate+traffic+volume
---

# Metro Interstate Traffic Volume

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--unlabeled">Unlabeled</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Hourly westbound traffic volume on Interstate 94 between Minneapolis and St Paul from 2012 to 2018, with weather and holiday covariates and no anomaly labels.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Traffic |
| Modality | Multivariate |
| Size | 48,204 hourly rows |
| Channels | 1 target (traffic volume) and 7 covariates (holiday, temperature, rain, snow, cloud cover, weather type and description) |
| Sampling | Hourly, with gaps and duplicate timestamps |
| Anomaly types | None labelled; holidays and severe weather are natural candidate events |
| Labels | None |
| Anomaly rate | Not applicable |
| License | CC BY 4.0 (UCI) |
| Released | 2019 (UCI Machine Learning Repository) |
| Links | [Source](https://archive.ics.uci.edu/dataset/492/metro+interstate+traffic+volume) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on the UCI Machine Learning Repository, which was not reachable when these pages were built.

## Origin and collection

The traffic counts come from a Minnesota Department of Transportation automatic traffic recorder on westbound I-94, roughly midway between Minneapolis and St Paul. Hourly weather from OpenWeatherMap and a holiday flag were joined to the counts. The data spans October 2012 to September 2018 and was donated to UCI by John Hogue.

## Anomalies and labels

There are no anomaly labels. The holiday flag and the weather columns can be used to build weak labels, for example holidays or heavy snowfall as candidate events, but any such mapping should be stated explicitly.

## Format and access

A single CSV file (`Metro_Interstate_Traffic_Volume.csv.gz`) with the columns `holiday`, `temp`, `rain_1h`, `snow_1h`, `clouds_all`, `weather_main`, `weather_description`, `date_time` and `traffic_volume`.

## Known issues

- **No ground truth.** Results can only be reported against self-made labels or qualitatively.
- **Irregular timeline.** Some hours are missing and some timestamps repeat (one row per weather condition), so de-duplicate and reindex before modelling.
- **Data errors** such as implausible temperature or rainfall values appear in a few rows.

## Citation

```bibtex
@misc{hogue2019metro,
  title        = {Metro Interstate Traffic Volume},
  author       = {Hogue, John},
  howpublished = {UCI Machine Learning Repository},
  year         = {2019},
  doi          = {10.24432/C5X60B}
}
```
