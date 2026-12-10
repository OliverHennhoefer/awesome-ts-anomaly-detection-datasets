---
title: OPS-SAT Anomaly Detection Dataset (OPSSAT-AD)
short: OPSSAT-AD
summary: Operator-curated telemetry fragments from ESA's OPS-SAT CubeSat, each labelled nominal or anomalous, with raw signals, engineered features and a fixed train/test split.
domain: Space operations
modality: Univariate
provenance: Real
access: Open
caveat: true
year: 2024
size: "2,123 telemetry fragments from 9 channels (18.5 MB)"
channels: "1 per fragment"
sampling: "Irregular: original on-board sampling, with gaps and sampling-rate changes preserved"
anomaly_types: "Operator-confirmed anomalous behaviour in housekeeping telemetry (spikes, drops, unexpected patterns)"
labels: "One binary label per fragment, reviewed with satellite operators"
anomaly_rate: "About 20 % of fragments (by curation)"
license: "CC BY 4.0"
released: "2024 (Zenodo); paper in Scientific Data, 2025"
source: https://zenodo.org/records/12588359
paper: https://doi.org/10.1038/s41597-025-05035-3
code: https://github.com/kplabs-pl/OPS-SAT-AD
---

# OPS-SAT Anomaly Detection Dataset (OPSSAT-AD)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Operator-curated telemetry fragments from ESA's OPS-SAT CubeSat, each labelled nominal or anomalous, with raw signals, engineered features and a fixed train/test split.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Space operations |
| Modality | Univariate |
| Size | 2,123 telemetry fragments from 9 channels (18.5 MB) |
| Channels | 1 per fragment |
| Sampling | Irregular: original on-board sampling, with gaps and sampling-rate changes preserved |
| Anomaly types | Operator-confirmed anomalous behaviour in housekeeping telemetry (spikes, drops, unexpected patterns) |
| Labels | One binary label per fragment, reviewed with satellite operators |
| Anomaly rate | About 20 % of fragments (by curation) |
| License | CC BY 4.0 |
| Released | 2024 (Zenodo); paper in Scientific Data, 2025 |
| Links | [Source](https://zenodo.org/records/12588359) · [Paper](https://doi.org/10.1038/s41597-025-05035-3) · [Code](https://github.com/kplabs-pl/OPS-SAT-AD) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is openly available from the Zenodo record above (`segments.csv` with raw telemetry and `dataset.csv` with features and labels). A preview figure has not been generated for this page yet; `tools/docs/figures.py` is the place to add one.

```mermaid
flowchart LR
  A["OPS-SAT housekeeping telemetry<br/>(9 channels)"] --> B["Manual split into fragments"]
  B --> C["Operator review:<br/>nominal / anomalous"]
  C --> D["segments.csv<br/>raw samples per fragment"]
  C --> E["dataset.csv<br/>engineered features + label + split"]
```

## Origin and collection

OPS-SAT was a 3U CubeSat launched by the European Space Agency in 2019 as a flying laboratory for on-board software experiments. Researchers at KP Labs, Opole University of Technology and ESA took housekeeping telemetry from nine channels, cut it into fragments by hand, and labelled each fragment with the help of the satellite operators. Unlike many benchmarks, the raw sampling is kept as recorded, including gaps and changes of sampling rate.

## Anomalies and labels

The unit of labelling is the fragment, not the time step: each fragment is either nominal or anomalous. This makes OPSSAT-AD a series-classification style anomaly benchmark rather than a point-localisation benchmark. The accompanying paper reports results for 30 supervised and unsupervised detectors on the official split.

## Format and access

- `segments.csv`: the raw samples, with fragment ID, channel, timestamp, value, label and split.
- `dataset.csv`: one row per fragment with hand-crafted statistical features, the label and the train/test assignment.

The GitHub repository holds the generator notebook that turns segments into features and the modelling examples.

## Known issues

- **Curated prevalence.** About one in five fragments is anomalous because anomalous fragments were selected, not because the satellite misbehaves that often. Precision on this dataset therefore overstates precision on a live telemetry stream.
- Fragment-level labels do not tell you *where* inside the fragment the anomaly lies.
- Irregular sampling is a feature of the data; methods that assume a fixed grid need explicit resampling, which should be reported.

## Citation

```bibtex
@article{ruszczak2025opssat,
  title   = {The {OPS-SAT} benchmark for detecting anomalies in satellite telemetry},
  author  = {Ruszczak, Bogdan and Kotowski, Krzysztof and Evans, David and Nalepa, Jakub},
  journal = {Scientific Data},
  volume  = {12},
  pages   = {710},
  year    = {2025},
  doi     = {10.1038/s41597-025-05035-3}
}
```
