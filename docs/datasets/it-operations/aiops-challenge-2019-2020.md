---
title: AIOps Challenge 2019 and 2020
short: AIOps 2019 & 2020
summary: Two later AIOps Challenge releases, a multi-dimensional KPI root-cause localisation set (2019) and a multimodal microservice set with business metrics, infrastructure metrics, traces and fault records (2020).
domain: IT operations, microservices
modality: Multimodal
provenance: Real
access: Open
caveat: false
year: 2019
size: "2019: multi-dimensional KPI snapshots with localisation ground truth; 2020: daily archives of metrics and traces plus a fault list"
channels: "2019: one KPI broken down along several attribute dimensions; 2020: business KPIs, platform (host/container) metrics and call-chain traces"
sampling: "Minute-level metrics; traces at span level"
anomaly_types: "2019: anomalous attribute combinations (root causes); 2020: injected and real service faults with type and location"
labels: "2019: root-cause attribute sets per anomaly; 2020: fault table with time, type and component"
anomaly_rate: "Event-based; not defined per point"
license: "Non-commercial research and teaching use (challenge terms)"
released: "2019 and 2020 AIOps Challenges"
source: https://github.com/NetManAIOps/AIOps-Challenge-2020-Data
code: https://github.com/NetManAIOps/MultiDimension-Localization
---

# AIOps Challenge 2019 and 2020

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multimodal</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Two later AIOps Challenge releases, a multi-dimensional KPI root-cause localisation set (2019) and a multimodal microservice set with business metrics, infrastructure metrics, traces and fault records (2020).</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | IT operations, microservices |
| Modality | Multimodal |
| Size | 2019: multi-dimensional KPI snapshots with localisation ground truth; 2020: daily archives of metrics and traces plus a fault list |
| Channels | 2019: one KPI broken down along several attribute dimensions; 2020: business KPIs, platform (host/container) metrics and call-chain traces |
| Sampling | Minute-level metrics; traces at span level |
| Anomaly types | 2019: anomalous attribute combinations (root causes); 2020: injected and real service faults with type and location |
| Labels | 2019: root-cause attribute sets per anomaly; 2020: fault table with time, type and component |
| Anomaly rate | Event-based; not defined per point |
| License | Non-commercial research and teaching use (challenge terms) |
| Released | 2019 and 2020 AIOps Challenges |
| Links | [Source](https://github.com/NetManAIOps/AIOps-Challenge-2020-Data) · [Code](https://github.com/NetManAIOps/MultiDimension-Localization) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The 2020 archives are hosted on Tsinghua Cloud and Google Drive rather than in the repository, and the 2019 data is packaged for localisation rather than for time-series plotting. No preview figure has been generated.

```mermaid
flowchart LR
  subgraph Y2019["AIOps 2019"]
    K["Total KPI<br/>(e.g. page views)"] --> D1["province"]
    K --> D2["ISP"]
    K --> D3["data centre"]
    K --> D4["device / app"]
    D1 & D2 & D3 & D4 --> R["Which attribute<br/>combination explains<br/>the anomaly?"]
  end
  subgraph Y2020["AIOps 2020"]
    B["Business KPIs"] --> F["Fault list<br/>time · type · location"]
    P["Platform metrics"] --> F
    T["Call-chain traces"] --> F
  end
```

## Origin and collection

Both releases come from the AIOps Challenge series organised by the NetMan lab at Tsinghua University with industry partners, the same series that produced the [2018 KPI dataset](../univariate/aiops-2018-kpi.md).

- **2019** asks for *multi-dimensional root-cause localisation*: a total KPI such as page views is broken down along several attributes, and when the total becomes anomalous the task is to find the attribute combination responsible. The data and reference code live in the `MultiDimension-Localization` repository.
- **2020** targets *failure diagnosis in a microservice system*. Each day of data contains three folders: business metrics (业务指标), platform metrics (平台指标) and call-chain traces (调用链指标, with span and parent-span IDs). A separate table (故障整理（预赛）.csv) lists every fault with its time, type and location.

## Anomalies and labels

Ground truth is event-level. In 2019 it is the set of root-cause attribute values for each anomalous moment; in 2020 it is the fault table. Neither release provides point-wise anomaly labels for every metric, so using them for classic TSAD scoring requires deriving labels from the event times.

## Format and access

- 2020: download stage-one data from the links in the repository README (MD5 checksum provided). Stage-two data was not released. File and folder names are in Chinese.
- 2019: see the `MultiDimension-Localization` repository for data and baseline code.

## Known issues

- The licence restricts use to non-commercial research or teaching.
- Clock alignment between metrics and traces, and the mapping from fault records to affected metrics, must be done by the user and should be documented.

## Citation

There is no single data paper for the challenge releases. Cite the repositories:

```bibtex
@misc{aiops2020data,
  title        = {{AIOps} Challenge 2020 Data},
  author       = {{NetMan AIOps Lab, Tsinghua University}},
  year         = {2020},
  howpublished = {\url{https://github.com/NetManAIOps/AIOps-Challenge-2020-Data}}
}
```
