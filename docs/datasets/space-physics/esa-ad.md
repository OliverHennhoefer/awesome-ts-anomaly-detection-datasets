---
title: ESA Anomaly Dataset and Benchmark (ESA-AD / ESA-ADB)
short: ESA-AD / ESA-ADB
summary: Years of real, operator-annotated telemetry from three European Space Agency missions, with a benchmark built on two of them that separates true anomalies from rare nominal events and evaluates detectors hierarchically.
domain: Spacecraft operations
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2024
size: "Longest benchmark training splits: Mission 1 84 months (7.4 M rows), Mission 2 21 months (3.1 M rows), each followed by a test period; plus a third mission in ESA-AD"
channels: "Mission 1: 87 and Mission 2: 104 channels in the benchmark (telemetry and telecommands)"
sampling: "Irregular on board; resampled to a uniform grid in ESA-ADB"
anomaly_types: "Operator-confirmed anomalies, distinguished from rare nominal events; annotated with affected channels"
labels: "Event-level annotations (start, end, channels, category) curated with spacecraft operators"
anomaly_rate: "0.3 % to 4.9 % of points in the training splits (see figure)"
license: "Data: CC BY 3.0 IGO (Zenodo); code: MIT"
released: "2024 (Zenodo, arXiv)"
source: https://zenodo.org/records/12528696
paper: https://arxiv.org/abs/2406.17826
code: https://github.com/kplabs-pl/ESA-ADB
---

# ESA Anomaly Dataset and Benchmark (ESA-AD / ESA-ADB)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Years of real, operator-annotated telemetry from three European Space Agency missions, with a benchmark built on two of them that separates true anomalies from rare nominal events and evaluates detectors hierarchically.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Spacecraft operations |
| Modality | Multivariate |
| Size | Longest benchmark training splits: Mission 1 84 months (7.4 M rows), Mission 2 21 months (3.1 M rows), each followed by a test period; plus a third mission in ESA-AD |
| Channels | Mission 1: 87 and Mission 2: 104 channels in the benchmark (telemetry and telecommands) |
| Sampling | Irregular on board; resampled to a uniform grid in ESA-ADB |
| Anomaly types | Operator-confirmed anomalies, distinguished from rare nominal events; annotated with affected channels |
| Labels | Event-level annotations (start, end, channels, category) curated with spacecraft operators |
| Anomaly rate | 0.3 % to 4.9 % of points in the training splits (see figure) |
| License | Data: CC BY 3.0 IGO (Zenodo); code: MIT |
| Released | 2024 (Zenodo, arXiv) |
| Links | [Source](https://zenodo.org/records/12528696) · [Paper](https://arxiv.org/abs/2406.17826) · [Code](https://github.com/kplabs-pl/ESA-ADB) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Contamination of ESA-ADB training splits](../../assets/figures/esa-ad/contamination.png)
  <figcaption>Share of anomalous points in the ESA-ADB training splits of increasing length, from <code>data/preprocessed/datasets.csv</code> in the benchmark repository. The training data are not anomaly-free.</figcaption>
</figure>

## Origin and collection

The dataset was produced by KP Labs, Airbus Defence and Space and the European Space Operations Centre (ESA/ESOC) under an ESA contract. Telemetry from three anonymised missions was collected over several years and annotated together with spacecraft operations engineers. **ESA-AD** is the full dataset; **ESA-ADB** is the benchmark built on Missions 1 and 2, with preprocessing, train/test splits of increasing length, a pipeline based on TimeEval, and baseline results.

## Anomalies and labels

Annotations distinguish **anomalies** (unexpected behaviour confirmed by operators) from **rare nominal events** such as manoeuvres or safe-mode tests that look unusual but are planned. Each event lists the channels involved, enabling channel-level evaluation. The benchmark scores detectors with a hierarchical, operator-oriented set of metrics (event-wise, channel-aware and alarm-timing measures) rather than a single F1.

## Format and access

Zenodo record with per-channel telemetry, telecommand data and annotation tables per mission. The GitHub repository contains the preprocessing, the benchmark definitions (`data/preprocessed/datasets.csv`) and adapted detectors.

## Known issues

- Missions are anonymised, which limits physical interpretation.
- Training splits contain anomalies (see figure); "semi-supervised" here means training on mostly-nominal data, not clean data.
- The data volume is large; start with the shorter splits.

## Citation

```bibtex
@misc{kotowski2024esaadb,
  title         = {European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry},
  author        = {Kotowski, Krzysztof and Haskamp, Christoph and Andrzejewski, Jacek and Ruszczak, Bogdan and Nalepa, Jakub and Lakey, Daniel and Collins, Peter and Kolmas, Aybike and Bartesaghi, Mauro and Martinez-Heras, Jose and De Canio, Gabriele},
  year          = {2024},
  eprint        = {2406.17826},
  archivePrefix = {arXiv}
}
```
