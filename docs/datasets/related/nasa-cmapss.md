---
title: NASA C-MAPSS and N-CMAPSS
short: C-MAPSS
summary: Simulated turbofan engine run-to-failure trajectories for prognostics; N-CMAPSS adds real flight conditions and several failure modes.
domain: Aerospace (engine health)
modality: Multivariate
provenance: Simulated
access: Open
caveat: true
year: 2008
size: "C-MAPSS: 4 subsets with 100 to 260 training engines each; N-CMAPSS: 8 subsets, 128 units"
channels: "C-MAPSS: 3 operating settings and 21 sensors; N-CMAPSS: flight descriptors, sensor and virtual-sensor signals"
sampling: "C-MAPSS: one value per flight cycle; N-CMAPSS: 1 Hz within each flight"
anomaly_types: "Progressive degradation of engine modules up to failure (fault modes such as HPC and fan degradation)"
labels: "Remaining useful life (RUL); health state and failure mode in N-CMAPSS"
anomaly_rate: "Not applicable (every trajectory ends in failure)"
license: "NASA open data (U.S. government work)"
released: "C-MAPSS 2008; N-CMAPSS 2021"
source: https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/
paper: https://doi.org/10.1109/PHM.2008.4711414
---

# NASA C-MAPSS and N-CMAPSS

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--simulated">Simulated anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Simulated turbofan engine run-to-failure trajectories for prognostics; N-CMAPSS adds real flight conditions and several failure modes.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Aerospace (engine health) |
| Modality | Multivariate |
| Size | C-MAPSS: 4 subsets with 100 to 260 training engines each; N-CMAPSS: 8 subsets, 128 units |
| Channels | C-MAPSS: 3 operating settings and 21 sensors; N-CMAPSS: flight descriptors, sensor and virtual-sensor signals |
| Sampling | C-MAPSS: one value per flight cycle; N-CMAPSS: 1 Hz within each flight |
| Anomaly types | Progressive degradation of engine modules up to failure (fault modes such as HPC and fan degradation) |
| Labels | Remaining useful life (RUL); health state and failure mode in N-CMAPSS |
| Anomaly rate | Not applicable (every trajectory ends in failure) |
| License | NASA open data (U.S. government work) |
| Released | C-MAPSS 2008; N-CMAPSS 2021 |
| Links | [Source](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/) · [Paper](https://doi.org/10.1109/PHM.2008.4711414) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The NASA data repository was not reachable when these pages were built. The diagram shows how a trajectory is structured.

```mermaid
flowchart LR
  A[Engine starts healthy<br/>with unknown initial wear] --> B[Degradation begins<br/>at an unknown cycle]
  B --> C[Fault grows]
  C --> D[Failure threshold<br/>end of trajectory]
  B -.->|onset, a possible anomaly label| E[Anomaly detection framing]
  D -.->|RUL target| F[Prognostics framing]
```

## Origin and collection

C-MAPSS (Commercial Modular Aero-Propulsion System Simulation) data was generated at NASA Ames for the 2008 PHM data challenge. Each subset (FD001 to FD004) contains multiple engines of the same type, each starting with a different degree of initial wear and running until a fault grows to failure. Subsets differ in the number of operating conditions (one or six) and fault modes (one or two). In the test sets, trajectories end some time before failure, and the task is to predict the remaining useful life.

N-CMAPSS, released in 2021 by Arias Chao and colleagues, drives the simulation with real commercial flight profiles (altitude, Mach number, throttle and temperature) and adds failure modes that affect several engine components.

## Anomalies and labels

There are no anomaly labels in the usual sense. The data is labelled for remaining useful life, and N-CMAPSS also provides a health-state flag that marks the transition from normal to abnormal degradation. Anomaly-detection studies use that flag, or define an onset point themselves, and treat the degraded phase as anomalous.

## Format and access

C-MAPSS: space-separated text files (`train_FD00x.txt`, `test_FD00x.txt`, `RUL_FD00x.txt`). N-CMAPSS: HDF5 files per subset. Both from the NASA Prognostics Center of Excellence data repository.

## Known issues

- **Designed for prognostics.** Every trajectory ends in failure, so there is no stationary normal regime with rare anomalies.
- **Simulated sensors.** Noise and degradation follow model assumptions.
- **Onset definitions vary** between papers; state the one used.

## Citation

```bibtex
@inproceedings{saxena2008damage,
  title     = {Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation},
  author    = {Saxena, Abhinav and Goebel, Kai and Simon, Don and Eklund, Neil},
  booktitle = {2008 International Conference on Prognostics and Health Management},
  pages     = {1--9},
  year      = {2008},
  doi       = {10.1109/PHM.2008.4711414}
}

@article{ariaschao2021aircraft,
  title   = {Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics},
  author  = {Arias Chao, Manuel and Kulkarni, Chetan and Goebel, Kai and Fink, Olga},
  journal = {Data},
  volume  = {6},
  number  = {1},
  pages   = {5},
  year    = {2021},
  doi     = {10.3390/data6010005}
}
```
