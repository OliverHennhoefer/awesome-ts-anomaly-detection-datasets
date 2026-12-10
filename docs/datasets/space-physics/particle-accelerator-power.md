---
title: Real Electronic Signal Data from Particle Accelerator Power Systems
short: Particle Accelerator Signals
summary: Pulse waveforms from the 15 high-voltage converter modulators (HVCM) of the Spallation Neutron Source at Oak Ridge, each pulse labelled as normal or as one of several fault types.
domain: Physics infrastructure (power electronics)
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2022
size: "8,604 pulses (RFQ 872, DTL 1,077, CCL 2,057, SCL 4,598)"
channels: "14 waveforms per pulse (IGBT currents, magnetic flux, modulator voltage and current, capacitor bank voltage and current, dV/dt …)"
sampling: "400 ns steps; 4,500 samples per 1.8 ms pulse"
anomaly_types: "Real modulator faults (e.g. capacitor bank voltage low, driver faults, dV/dt high, PPS missing)"
labels: "Per pulse: normal or fault type"
anomaly_rate: "Per subsystem; faults are deliberately over-represented relative to operation"
license: "See Mendeley Data record"
released: "2022 (Mendeley Data; Data in Brief)"
source: https://data.mendeley.com/datasets/kbbrw99vh8/5
paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC9309398/
---

# Real Electronic Signal Data from Particle Accelerator Power Systems

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Pulse waveforms from the 15 high-voltage converter modulators (HVCM) of the Spallation Neutron Source at Oak Ridge, each pulse labelled as normal or as one of several fault types.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Physics infrastructure (power electronics) |
| Modality | Multivariate |
| Size | 8,604 pulses (RFQ 872, DTL 1,077, CCL 2,057, SCL 4,598) |
| Channels | 14 waveforms per pulse (IGBT currents, magnetic flux, modulator voltage and current, capacitor bank voltage and current, dV/dt …) |
| Sampling | 400 ns steps; 4,500 samples per 1.8 ms pulse |
| Anomaly types | Real modulator faults (e.g. capacitor bank voltage low, driver faults, dV/dt high, PPS missing) |
| Labels | Per pulse: normal or fault type |
| Anomaly rate | Per subsystem; faults are deliberately over-represented relative to operation |
| License | See Mendeley Data record |
| Released | 2022 (Mendeley Data; Data in Brief) |
| Links | [Source](https://data.mendeley.com/datasets/kbbrw99vh8/5) · [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9309398/) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Mendeley Data, which was not reachable when the figures for this site were generated.

```mermaid
flowchart LR
  subgraph SNS["Spallation Neutron Source linac"]
    RFQ["RFQ · 1 HVCM"] --> DTL["DTL · 2 HVCMs"] --> CCL["CCL · 4 HVCMs"] --> SCL["SCL · 8 HVCMs"]
  end
  SNS --> W["Pulse waveforms<br/>14 channels × 4,500 samples"]
```

## Origin and collection

The Spallation Neutron Source at Oak Ridge National Laboratory accelerates protons in pulses; high-voltage converter modulators (HVCM) power the klystrons that drive the accelerating cavities. Majdi Radaideh, Chris Pappas and Sarah Cousineau recorded waveforms of each pulse from all 15 HVCMs, grouped into four subsystems along the linac, and kept the pulse immediately preceding each fault together with normal pulses.

## Anomalies and labels

Each pulse is labelled normal or with the fault type reported by the machine protection system. The practical task is to recognise a pulse that precedes a fault early enough to act, which the authors frame as anomaly detection on waveforms.

## Format and access

Eight NumPy files (waveforms and labels per subsystem), a Python loader and a small Excel sample.

## Known issues

- Pulse-level classification rather than detection within a continuous stream.
- Fault pulses are sampled differently from normal pulses, so class ratios do not reflect operation.

## Citation

```bibtex
@article{radaideh2022hvcm,
  title   = {Real electronic signal data from particle accelerator power systems for machine learning anomaly detection},
  author  = {Radaideh, Majdi I. and Pappas, Chris and Cousineau, Sarah},
  journal = {Data in Brief},
  volume  = {43},
  pages   = {108473},
  year    = {2022},
  doi     = {10.1016/j.dib.2022.108473}
}
```
