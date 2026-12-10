---
title: NYC Taxi Traffic
short: NYC Taxi
summary: Total New York City taxi passengers per 30 minutes from July 2014 to January 2015, with five well-known events such as the NYC Marathon and a blizzard.
domain: Urban mobility
modality: Univariate
provenance: Real
access: Login
caveat: false
year: 2015
size: "10,320 points"
channels: "1 (passenger count)"
sampling: "30 minutes"
anomaly_types: "Collective anomalies caused by public events and weather"
labels: "Five NAB anomaly windows (NYC Marathon, Thanksgiving, Christmas, New Year, blizzard)"
anomaly_rate: "5 events; NAB windows cover about 10 % of the series"
license: "Derived from NYC TLC trip records; see the NAB and Kaggle pages"
released: "2015 as part of NAB; Kaggle mirror"
source: https://www.kaggle.com/datasets/julienjta/nyc-taxi-traffic
paper: https://arxiv.org/abs/1510.03336
---

# NYC Taxi Traffic

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-login">Login required</span></div>

<p class="ds-lede">Total New York City taxi passengers per 30 minutes from July 2014 to January 2015, with five well-known events such as the NYC Marathon and a blizzard.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Urban mobility |
| Modality | Univariate |
| Size | 10,320 points |
| Channels | 1 (passenger count) |
| Sampling | 30 minutes |
| Anomaly types | Collective anomalies caused by public events and weather |
| Labels | Five NAB anomaly windows (NYC Marathon, Thanksgiving, Christmas, New Year, blizzard) |
| Anomaly rate | 5 events; NAB windows cover about 10 % of the series |
| License | Derived from NYC TLC trip records; see the NAB and Kaggle pages |
| Released | 2015 as part of NAB; Kaggle mirror |
| Links | [Source](https://www.kaggle.com/datasets/julienjta/nyc-taxi-traffic) · [Paper](https://arxiv.org/abs/1510.03336) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![NYC taxi passenger counts with five anomaly windows](../../assets/figures/nyc-taxi/series.png)
  <figcaption>The series as distributed in NAB (<code>realKnownCause/nyc_taxi.csv</code>), with its five anomaly windows. The daily and weekly cycles are strong, so each event appears as a break in a familiar pattern rather than as an extreme value.</figcaption>
</figure>

## Origin and collection

The series aggregates the public trip records of the New York City Taxi and Limousine Commission into passenger counts per 30 minutes. Numenta included it in the Numenta Anomaly Benchmark as a series with known causes; the Kaggle dataset is a standalone copy of the same series.

## Anomalies and labels

Five events are labelled: the NYC Marathon, Thanksgiving, Christmas, New Year's Day and the January 2015 blizzard. In NAB, each is expanded into an anomaly window. Most events are visible only relative to the expected daily and weekly shape, which makes this a common example of contextual and collective anomalies.

## Format and access

CSV with `timestamp` and `value`. Openly available in the [NAB repository](../collections/nab.md); the Kaggle copy needs an account.

## Known issues

- **Only five events,** so scores vary a lot with a single hit or miss.
- **Other unusual days** (for example other holidays) are unlabelled and count as false positives.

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
