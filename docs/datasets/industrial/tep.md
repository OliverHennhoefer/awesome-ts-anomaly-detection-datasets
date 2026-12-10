---
title: Tennessee Eastman Process Simulation (TEP)
short: TEP
summary: "The standard process-monitoring benchmark: a simulated chemical plant with 52 variables and 20 programmed fault types, here in the large simulation set released by Rieth et al. for anomaly-detection evaluation."
domain: Chemical process (simulated)
modality: Multivariate
provenance: Simulated
access: Open
caveat: false
year: 2017
size: "Per fault: 500 training runs (500 samples) and 500 test runs (960 samples), plus fault-free runs"
channels: "52 variables: 41 measured and 11 manipulated"
sampling: "3 minutes"
anomaly_types: "20 process faults (IDV 1 to 20): step changes, random variation, slow drift, sticking valves and unknown faults"
labels: "Fault number per run; fault onset after 1 h (training) or 8 h (testing)"
anomaly_rate: "By construction; most of each faulty run is post-onset"
license: "Public-domain dedication (custom terms on Harvard Dataverse)"
released: "Process 1993; Rieth et al. simulation set 2017"
source: https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/6C3JR1
paper: https://doi.org/10.1016/0098-1354(93)80018-I
---

# Tennessee Eastman Process Simulation (TEP)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--simulated">Simulated anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">The standard process-monitoring benchmark: a simulated chemical plant with 52 variables and 20 programmed fault types, here in the large simulation set released by Rieth et al. for anomaly-detection evaluation.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Chemical process (simulated) |
| Modality | Multivariate |
| Size | Per fault: 500 training runs (500 samples) and 500 test runs (960 samples), plus fault-free runs |
| Channels | 52 variables: 41 measured and 11 manipulated |
| Sampling | 3 minutes |
| Anomaly types | 20 process faults (IDV 1 to 20): step changes, random variation, slow drift, sticking valves and unknown faults |
| Labels | Fault number per run; fault onset after 1 h (training) or 8 h (testing) |
| Anomaly rate | By construction; most of each faulty run is post-onset |
| License | Public-domain dedication (custom terms on Harvard Dataverse) |
| Released | Process 1993; Rieth et al. simulation set 2017 |
| Links | [Source](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/6C3JR1) · [Paper](https://doi.org/10.1016/0098-1354(93)80018-I) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The simulation set is on Harvard Dataverse as R data files. No preview figure has been generated for this page.

```mermaid
flowchart LR
  F["Feeds A, D, E, C"] --> R["Reactor"]
  R --> C["Condenser"]
  C --> S["Vapour-liquid<br/>separator"]
  S -->|recycle| K["Compressor"] --> R
  S --> T["Stripper"] --> P["Products G, H"]
```

## Origin and collection

The Tennessee Eastman process was published by Downs and Vogel of Eastman Chemical in 1993 as a challenge problem for process control. It models a real plant with five units (reactor, condenser, compressor, separator, stripper) and eight components, and has since become the default benchmark for fault detection in chemometrics. The dataset linked here was simulated by Rieth, Amsel, Tran and Cook (2017) to provide far more runs than the classic Braatz data, with a fault-free and a faulty set for both training and testing.

## Anomalies and labels

Each faulty run contains one of 20 faults switched on at a fixed time (after 1 hour in training runs, 8 hours in test runs). Faults include step changes in feed composition or temperature (IDV 1 to 7), random variation (8 to 12), slow drift in reaction kinetics (13), sticking valves (14, 15) and unknown faults (16 to 20). Faults 3, 9 and 15 are widely regarded as practically undetectable because their effect is masked by the controllers.

## Format and access

Four `.RData` files on Dataverse (fault-free training, faulty training, fault-free testing, faulty testing), each a table with `faultNumber`, `simulationRun`, `sample` and the 52 variables. Several CSV conversions circulate; check that the run structure is intact. To generate new scenarios, see [PyTEP](https://github.com/ccreinartz11/pytep) (needs MATLAB/Simulink) or other open simulator ports.

## Known issues

- Fully simulated, with controllers that compensate many faults; results do not transfer directly to real plants.
- Averaging over all 20 faults includes faults that are undetectable by design; report per-fault results.
- Training on fault-free runs only and testing on faulty ones is the intended protocol; mixing runs across the split leaks information.

## Citation

```bibtex
@article{downs1993tep,
  title   = {A plant-wide industrial process control problem},
  author  = {Downs, James J. and Vogel, Ernest F.},
  journal = {Computers \& Chemical Engineering},
  volume  = {17},
  number  = {3},
  pages   = {245--255},
  year    = {1993},
  doi     = {10.1016/0098-1354(93)80018-I}
}

@data{rieth2017tep,
  title     = {Additional {Tennessee Eastman} Process Simulation Data for Anomaly Detection Evaluation},
  author    = {Rieth, Cory A. and Amsel, Ben D. and Tran, Randy and Cook, Maia B.},
  publisher = {Harvard Dataverse},
  year      = {2017},
  doi       = {10.7910/DVN/6C3JR1}
}
```
