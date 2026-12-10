---
title: Multi-Source Distributed System Data (MSDS)
short: MSDS
summary: Metrics, logs and distributed traces from an OpenStack deployment under scripted workloads and injected faults, released for multimodal anomaly detection and root-cause analysis.
domain: Cloud infrastructure (OpenStack)
modality: Multimodal
provenance: Induced
access: Open
caveat: false
year: 2019
size: "Two experiment collections (sequential and concurrent requests), 650 MB compressed"
channels: "Node-level resource metrics, application logs, and distributed traces"
sampling: "Metrics at fixed intervals; logs and traces event-based"
anomaly_types: "Faults injected into OpenStack services while user workloads run"
labels: "Workload and fault-injection scripts plus a Rally report serve as ground truth"
anomaly_rate: "Depends on how injection windows are mapped to time steps"
license: "CC BY 4.0"
released: "2019 (Zenodo v1.1); paper at ESOCC 2020"
source: https://zenodo.org/records/3549604
code: https://github.com/SashoNedelkoski/multi-source-observability-dataset
---

# Multi-Source Distributed System Data (MSDS)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multimodal</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Metrics, logs and distributed traces from an OpenStack deployment under scripted workloads and injected faults, released for multimodal anomaly detection and root-cause analysis.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Cloud infrastructure (OpenStack) |
| Modality | Multimodal |
| Size | Two experiment collections (sequential and concurrent requests), 650 MB compressed |
| Channels | Node-level resource metrics, application logs, and distributed traces |
| Sampling | Metrics at fixed intervals; logs and traces event-based |
| Anomaly types | Faults injected into OpenStack services while user workloads run |
| Labels | Workload and fault-injection scripts plus a Rally report serve as ground truth |
| Anomaly rate | Depends on how injection windows are mapped to time steps |
| License | CC BY 4.0 |
| Released | 2019 (Zenodo v1.1); paper at ESOCC 2020 |
| Links | [Source](https://zenodo.org/records/3549604) · [Code](https://github.com/SashoNedelkoski/multi-source-observability-dataset) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The archives are on Zenodo (two ZIPs of about 330 MB each). No preview figure has been generated for this page.

```mermaid
flowchart LR
  W["Workload scripts<br/>(sequential / concurrent requests)"] --> O["OpenStack deployment"]
  F["Fault-injection scripts"] --> O
  O --> M["Metrics"]
  O --> L["Logs"]
  O --> T["Traces"]
  F --> G["Ground truth<br/>(scripts + Rally report)"]
```

## Origin and collection

MSDS was produced by the Complex and Distributed IT Systems group at TU Berlin with Huawei's Munich Research Center. An OpenStack cloud was driven by user-request workloads while faults were injected into its services, and all three observability sources were captured at once: resource metrics, application logs and distributed traces. Two collections exist, generated from sequential and from concurrent user requests.

## Anomalies and labels

There is no per-point label file. Ground truth comes from the workload and fault-injection scripts and from the Rally benchmark report, so labels must be derived by mapping injection windows onto the timeline of each source.

## Format and access

Download `sequential_data.zip` and `concurrent data.zip` from Zenodo. Read `IMPORTANT_experiment_start_end.txt` first. Logs and metrics use CEST time stamps while traces use UTC, so align them before multimodal analysis.

## Known issues

- Mixed time zones between sources (documented by the authors) are a common source of label misalignment.
- Several deep TSAD papers use only a small set of node metrics from MSDS and call it "MSDS"; the multimodal nature of the data is then lost.

## Citation

```bibtex
@inproceedings{nedelkoski2020msds,
  title     = {Multi-source Distributed System Data for {AI}-Powered Analytics},
  author    = {Nedelkoski, Sasho and Bogatinovski, Jasmin and Mandapati, Ajay Kumar and Becker, Soeren and Cardoso, Jorge and Kao, Odej},
  booktitle = {Service-Oriented and Cloud Computing (ESOCC 2020)},
  series    = {Lecture Notes in Computer Science},
  pages     = {161--176},
  publisher = {Springer},
  year      = {2020},
  doi       = {10.1007/978-3-030-44769-4_13}
}
```
