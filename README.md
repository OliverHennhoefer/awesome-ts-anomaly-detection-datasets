# Awesome Time-Series Anomaly Detection Datasets [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md) [![Links](https://github.com/OliverHennhoefer/awesome-ts-anomaly-detection-datasets/actions/workflows/links.yml/badge.svg)](https://github.com/OliverHennhoefer/awesome-ts-anomaly-detection-datasets/actions/workflows/links.yml)

A curated list of public and research-accessible datasets for time-series anomaly detection, event detection, fault detection, and closely related benchmarking tasks.

**Documentation site:** [oliverhennhoefer.github.io/awesome-ts-anomaly-detection-datasets](https://oliverhennhoefer.github.io/awesome-ts-anomaly-detection-datasets/) has one page per dataset with its origin, labels, format, known issues, citation and a data preview where available.

The focus is on datasets with temporal structure and a plausible anomaly-detection use case. Some datasets are directly labeled for anomalies, while others are used through benchmark preprocessing, rare-event labels, domain events, or fault classes.

> [!IMPORTANT]
> **Benchmark quality matters.** Widely used time-series anomaly datasets can contain trivial anomalies, unrealistic anomaly rates, ambiguous or incorrect labels, or shortcuts that make benchmark results misleading. [Wu and Keogh](https://arxiv.org/abs/2009.13807) documented these recurring problems and introduced the UCR Time Series Anomaly Archive partly in response. Inclusion here means that a dataset is relevant and obtainable, not that it is endorsed as a high-quality benchmark. Entries with documented concerns include a **Benchmark caveat** explaining the limitation.

## Contents

- [On Benchmark Quality](#on-benchmark-quality)
- [Quick Comparison](#quick-comparison)
- [Univariate Datasets](#univariate-datasets)
- [Multivariate Datasets](#multivariate-datasets)
  - [IT Operations & Cloud](#it-operations--cloud)
  - [Network & Cyber-Physical Security](#network--cyber-physical-security)
  - [Industrial, Energy & Process Control](#industrial-energy--process-control)
  - [Rotating Machinery & Mechanical Faults](#rotating-machinery--mechanical-faults)
  - [Water & Environmental Monitoring](#water--environmental-monitoring)
  - [Space, Physics & Other Domains](#space-physics--other-domains)
- [Benchmark Collections](#benchmark-collections)
- [Related Datasets](#related-datasets)
- [Data Hubs and Catalogs](#data-hubs-and-catalogs)

## On Benchmark Quality

Dataset availability and benchmark suitability are different questions. Four screening criteria identified by [Wu and Keogh](https://doi.org/10.1109/TKDE.2021.3112126) ([preprint](https://arxiv.org/abs/2009.13807)) are:

- **Trivial anomalies:** simple rules solve many cases without learning meaningful temporal structure.
- **Unrealistic anomaly prevalence:** anomaly density is too high to represent the rare-event setting being claimed.
- **Questionable ground truth:** labels are missing, ambiguous, misaligned, or incorrect.
- **Run-to-failure or positional shortcuts:** anomalies cluster near the end of a series, letting location rather than behavior drive detection.

Beyond dataset defects, evaluation methodology can equally distort conclusions:

- **Point-adjustment (PA) inflation:** [Kim et al.](https://arxiv.org/abs/2109.05257) showed that point-adjusted F1 can make random or untrained baselines look state-of-the-art; [TSB-AD](https://openreview.net/forum?id=R6kJtWsTGy) and [Barrish and van Vuuren](https://openreview.net/forum?id=RyMLAr5tFU) discuss range- and threshold-independent alternatives such as VUS-PR.
- **Univariate dominance in multivariate benchmarks:** [Pinet et al.](https://arxiv.org/abs/2606.02670) audited eight standard multivariate benchmarks (GECCO, MSL, SMAP, PSM, SMD, SWaT, SWAN-SF, WADI) and found virtually no labeled segments that break cross-channel correlation without an accompanying univariate deviation.

A **Benchmark caveat** accompanies entries with a documented limitation or restriction on interpretation; it does not mean that a dataset lacks value for reproducibility, historical comparison, domain-specific work, or pipeline testing.

## Quick Comparison

Use the table below to filter datasets and benchmark suites by domain, modality, anomaly provenance (`Real`, `Induced`, `Synthetic`, `Mixed`, or `Unlabeled`), access, and whether a documented caveat applies.

<details>
<summary>Show dataset & benchmark comparison table (65 entries)</summary>

| Entry | Section / Domain | Modality | Anomalies | Access | Caveat |
| --- | --- | --- | --- | --- | --- |
| [AIOps 2018 KPI](#aiops-2018-kpi-anomaly-detection) | Univariate · IT Ops | Univariate | Real | Open | — |
| [LEAD1.0](#lead10) | Univariate · Energy | Univariate | Real | Open | — |
| [MGAB](#mackey-glass-anomaly-benchmark-mgab) | Univariate · Synthetic | Univariate | Synthetic | Open | — |
| [Microsoft Cloud Monitoring](#microsoft-cloud-monitoring-dataset) | Univariate · Cloud | Univariate | Real | Open | — |
| [OPSSAT-AD](#ops-sat-anomaly-detection-dataset-opssat-ad) | Univariate · Space | Univariate | Real | Open | Yes |
| [Yahoo! S5](#yahoo-s5) | Univariate · Web Ops | Univariate | Mixed | Gated | Yes |
| [AIOps 2019 & 2020](#aiops-challenge-2019--2020) | Multivariate · IT Ops | Multivariate / Multimodal | Real | Open | — |
| [ASD](#application-server-dataset-asd) | Multivariate · IT Ops | Multivariate | Real | Open | — |
| [Exathlon](#exathlon) | Multivariate · IT Ops | Multivariate | Induced | Open | — |
| [MSDS](#multi-source-distributed-system-data-msds) | Multivariate · IT Ops | Multimodal | Induced | Open | — |
| [PSM](#pooled-server-metrics-psm) | Multivariate · IT Ops | Multivariate | Real | Open | Yes |
| [SMD](#server-machine-dataset-smd) | Multivariate · IT Ops | Multivariate | Real | Open | Yes |
| [BATADAL](#batadal) | Multivariate · ICS Security | Multivariate | Simulated | Open | — |
| [CESNET-TimeSeries24 / 26](#cesnet-timeseries24--26) | Multivariate · Network | Multivariate | Unlabeled | Open | Yes |
| [HAI](#hil-based-augmented-ics-security-hai) | Multivariate · ICS Security | Multivariate | Induced | Open | — |
| [ICS Cyber Attack Datasets](#industrial-control-system-cyber-attack-datasets) | Multivariate · ICS Security | Multivariate | Induced | Open | — |
| [Kitsune](#kitsune-network-attack) | Multivariate · Network | Multivariate | Induced | Open | — |
| [N-BaIoT](#n-baiot) | Multivariate · Network | Multivariate | Induced | Open | — |
| [SWaT](#secure-water-treatment-swat) | Multivariate · ICS Security | Multivariate | Induced | Request | Yes |
| [WADI](#water-distribution-wadi) | Multivariate · ICS Security | Multivariate | Induced | Request | Yes |
| [3W Dataset 2.0.0](#3w-dataset-200-3w) | Multivariate · Industrial | Multivariate | Mixed | Open | — |
| [Batch Distillation](#batch-distillation-anomaly-detection-dataset) | Multivariate · Process | Multivariate | Induced | Open | — |
| [NoBOOM](#noboom) | Multivariate · Process | Multivariate | Mixed | Open | — |
| [PIADE](#packaging-industry-anomaly-detection-piade) | Multivariate · Industrial | Multivariate | Real | Open | — |
| [PRONTO](#pronto-heterogeneous-benchmark-dataset) | Multivariate · Process | Multimodal | Induced | Open | — |
| [SKAB](#skoltech-anomaly-benchmark-skab) | Multivariate · Industrial | Multivariate | Induced | Open | Yes |
| [TEP](#tennessee-eastman-process-simulation-tep) | Multivariate · Process | Multivariate | Simulated | Open | — |
| [Wind Turbine SCADA (CARE)](#wind-turbine-scada-for-early-fault-detection) | Multivariate · Energy | Multivariate | Real | Open | — |
| [Airbus Helicopter](#airbus-helicopter-accelerometer) | Multivariate · Aerospace | Multivariate | Real | Open | — |
| [CWRU Bearing Data](#case-western-reserve-university-bearing-data-cwru) | Multivariate · Machinery | Multivariate | Induced | Open | Yes |
| [Gearbox Faults (LASPI)](#gearbox-faults-laspi) | Multivariate · Machinery | Multivariate | Induced | Open | — |
| [MetroPT-3](#metropt-3) | Multivariate · Predictive Maint. | Multivariate | Real | Open | — |
| [Rotor & Stator Faults (AMPERE)](#rotor-and-stator-faults-in-rotating-machines-ampere) | Multivariate · Machinery | Multivariate | Induced | Open | — |
| [EDEN ISS 2020](#eden-iss-2020-telemetry) | Multivariate · Environmental | Multivariate | Real | Open | — |
| [GECCO Water Quality](#gecco-drinking-water-quality-challenges) | Multivariate · Water | Multivariate | Real | Open | — |
| [Urban Water Leak Scores](#hourly-anomaly-scores-and-leak-labels-for-urban-water-distribution) | Multivariate · Water | Multivariate | Real | Open | — |
| [Water Leak Simulations](#leak-simulations-in-experimental-water-distribution-systems) | Multivariate · Water | Multivariate | Induced | Open | — |
| [WDSEventDB](#wdseventdb) | Multivariate · Water | Multivariate | Induced | Open | — |
| [CATS](#controlled-anomalies-time-series-cats) | Multivariate · Simulated | Multivariate | Synthetic | Open | — |
| [ESA-AD / ESA-ADB](#esa-anomaly-dataset-and-benchmark-esa-ad--esa-adb) | Multivariate · Space | Multivariate | Real | Open | — |
| [Localization Person Activity](#localization-data-for-person-activity) | Multivariate · Activity | Multivariate | Real | Open | — |
| [NASA SMAP & MSL](#nasa-smap-and-msl) | Multivariate · Space | 1 Cont. + Binary | Real | Open | Yes |
| [Particle Accelerator Signals](#real-electronic-signal-data-from-particle-accelerator-power-systems) | Multivariate · Physics | Multivariate | Real | Open | — |
| [Rate Anomalies](#rate-anomalies) | Multivariate · General | Multivariate | Unspecified | Login | — |
| [SWAN-SF](#swan-sf) | Multivariate · Space Weather | Multivariate | Real | Open | — |
| [GutenTAG](#gutentag) | Benchmark Collection | Uni & Multi | Synthetic | Open | Yes |
| [mTSBench](#mtsbench) | Benchmark Collection | Multivariate | Mixed | Open | — |
| [NAB](#numenta-anomaly-benchmark-nab) | Benchmark Collection | Univariate | Mixed | Open | Yes |
| [TAB](#tab) | Benchmark Collection | Uni & Multi | Mixed | Open | — |
| [TimeEval Collection](#timeeval-dataset-collection) | Benchmark Collection | Uni & Multi | Mixed | Open | — |
| [TimeSeAD](#timesead) | Benchmark Collection | Multivariate | Mixed | Open | — |
| [TimeSeriesBench / EasyTSAD](#timeseriesbench--easytsad) | Benchmark Collection | Univariate | Mixed | Open | — |
| [TSB-AD](#tsb-ad) | Benchmark Collection | Uni & Multi | Mixed | Open | — |
| [TSB-UAD](#time-series-benchmarking-suite-for-univariate-anomaly-detection-tsb-uad) | Benchmark Collection | Univariate | Mixed | Open | Yes |
| [UCR Anomaly Archive](#ucr-time-series-anomaly-archive) | Benchmark Collection | Univariate | Mixed | Open | Yes |
| [CalIt2 Building Counts](#calit2-building-people-counts) | Related · Urban | Multivariate | Real | Open | — |
| [Credit Card Fraud](#credit-card-fraud-detection) | Related · Finance | Tabular / Seq. | Real | Login | — |
| [Daphnet Freezing of Gait](#daphnet-freezing-of-gait) | Related · Healthcare | Multivariate | Real | Open | Yes |
| [Metro Interstate Traffic](#metro-interstate-traffic-volume) | Related · Traffic | Multivariate | Unlabeled | Open | — |
| [MIT-BIH Arrhythmia (MITDB)](#mit-bih-arrhythmia-database-mitdb) | Related · Healthcare | Multivariate | Real | Open | Yes |
| [MIT-BIH Supraventricular (SVDB)](#mit-bih-supraventricular-arrhythmia-database-svdb) | Related · Healthcare | Multivariate | Real | Open | Yes |
| [NASA C-MAPSS / N-CMAPSS](#nasa-c-mapss-and-n-cmapss) | Related · Aerospace | Multivariate | Simulated | Open | Yes |
| [NYC Taxi Traffic](#nyc-taxi-traffic) | Related · Traffic | Univariate | Real | Login | — |
| [PaySim](#paysim) | Related · Finance | Tabular / Seq. | Synthetic | Open | — |
| [SMTP](#smtp) | Related · Network | Tabular | Induced | Open | Yes |

</details>

## Univariate Datasets

### [AIOps 2018 KPI Anomaly Detection](https://github.com/NetManAIOps/KPI-Anomaly-Detection)

Univariate KPI time series from the 2018 AIOps Challenge for detecting anomalies in large-scale IT operations metrics.

- Access: public GitHub repository.
- Anomalies: real operational labels from production internet services.
- Domain: IT operations and service KPI monitoring (see [AIOps Challenge 2019 & 2020](#aiops-challenge-2019--2020) for multi-dimensional and multimodal editions).

### [LEAD1.0](https://github.com/samy101/lead-dataset)

Large-scale annotated energy dataset of 1,413 commercial-building smart electricity meters spanning one year of hourly readings, built on ASHRAE Great Energy Predictor III.

- Access: public GitHub repository (with building metadata and weather covariates).
- Anomalies: manually annotated real point and sequential anomalies.
- Domain: building energy monitoring and smart-meter anomaly detection.
- Publication: [LEAD1.0: A Large-scale Annotated Dataset for Energy Anomaly Detection in Commercial Buildings](https://www.samy101.com/assets/pdf/2022-eenergy-lead.pdf).

### [Mackey-Glass Anomaly Benchmark](https://zenodo.org/records/3760086) (MGAB)

Synthetic Mackey-Glass chaotic time series with deliberately injected, non-trivial anomalies.

- Access: open Zenodo record; repository: [MarkusThill/MGAB](https://github.com/MarkusThill/MGAB).
- Anomalies: synthetic injections.
- Publication: [Time Series Encodings with Temporal Convolutional Networks](https://link.springer.com/chapter/10.1007/978-3-030-63710-1_13).

### [Microsoft Cloud Monitoring Dataset](https://github.com/microsoft/cloud-monitoring-dataset)

Real service and client telemetry time series from Microsoft cloud monitoring scenarios with expert-labeled anomaly points.

- Access: public GitHub repository.
- Anomalies: real operational anomalies.
- Domain: cloud telemetry, service rates, latencies, and crash rates.

### [OPS-SAT Anomaly Detection Dataset](https://zenodo.org/records/12588359) (OPSSAT-AD)

Expert-curated single-channel telemetry fragments (2,123 fragments across 9 channels) from ESA's OPS-SAT CubeSat, preserving data gaps and sampling-rate changes.

- Access: open Zenodo record; code and splits: [kplabs-pl/OPS-SAT-AD](https://github.com/kplabs-pl/OPS-SAT-AD).
- Anomalies: operator-reviewed real telemetry anomalies.
- Publication: [The OPS-SAT benchmark for detecting anomalies in satellite telemetry](https://doi.org/10.1038/s41597-025-05035-3).
- **Benchmark caveat:** 20% of fragments are anomalous by curation; this reflects selection rather than the natural anomaly rate of a continuous telemetry stream.

### [Yahoo! S5](https://huggingface.co/datasets/YahooResearch/ydata-labeled-time-series-anomalies-v1_0)

Classic synthetic and real Yahoo service time series (A1–A4) released through Yahoo Webscope for anomaly-detection research.

- Access: gated download on Hugging Face (Yahoo Dataset Terms of Use required; check terms before redistribution).
- Anomalies: real (A1) and synthetic (A2–A4).
- **Benchmark caveat:** published audits report trivial cases, label issues, and run-to-failure bias across S5; [Barrish and van Vuuren](https://openreview.net/forum?id=RyMLAr5tFU) recommend retaining A1 only after filtering problematic series. See also [Wu and Keogh](https://arxiv.org/abs/2009.13807).

## Multivariate Datasets

### IT Operations & Cloud

#### [AIOps Challenge 2019 & 2020](https://github.com/NetManAIOps/AIOps-Challenge-2020-Data)

Multi-dimensional and multimodal AIOps datasets covering root-cause localization ([AIOps 2019](https://github.com/NetManAIOps/MultiDimension-Localization)) and combined business/infrastructure metrics, distributed traces, and fault records ([AIOps 2020](https://github.com/NetManAIOps/AIOps-Challenge-2020-Data)).

- Access: public GitHub repositories.
- Anomalies: real and fault-injected operational incidents.
- Domain: microservice monitoring, multi-dimensional localization, and failure diagnosis.

#### [Application Server Dataset](https://github.com/zhhlee/InterFusion) (ASD)

Application-server metrics from a large internet company, released with the InterFusion benchmark material.

- Access: public GitHub repository.
- Anomalies: real operational anomalies.
- Publication: [Multivariate Time Series Anomaly Detection and Interpretation using Hierarchical Inter-Metric and Temporal Embedding](https://dl.acm.org/doi/10.1145/3447548.3467075).

#### [Exathlon](https://github.com/exathlonbenchmark/exathlon)

Benchmark for explainable anomaly detection over high-dimensional time series from repeated Apache Spark executions, with root-cause and extended-effect interval labels.

- Access: public GitHub repository (data files included under the repository data path).
- Anomalies: deliberately induced fault events across six anomaly types.
- Publication: [Exathlon: A Benchmark for Explainable Anomaly Detection over Time Series](https://arxiv.org/abs/2010.05073).

#### [Multi-Source Distributed System Data](https://zenodo.org/records/3549604) (MSDS)

Multi-source OpenStack observability data combining metrics, logs, traces, and workloads under injected faults.

- Access: open Zenodo record; repository: [SashoNedelkoski/multi-source-observability-dataset](https://github.com/SashoNedelkoski/multi-source-observability-dataset).
- Anomalies: deliberately injected faults.
- Domain: AIOps anomaly detection, root-cause analysis, and multimodal operations analytics.

#### [Pooled Server Metrics](https://github.com/eBay/RANSynCoders/tree/main/data) (PSM)

Multivariate eBay KPI data with per-minute cart-volume metrics across business and user subdimensions.

- Access: public GitHub repository.
- Anomalies: real operational anomalies.
- Publications: [Practical Approach to Asynchronous Multivariate Time Series Anomaly Detection and Localization](https://dl.acm.org/doi/10.1145/3447548.3467174) and [Real-Time Synchronization in Neural Networks for Multivariate Time Series Anomaly Detection](https://ieeexplore.ieee.org/document/9413847).
- **Benchmark caveat:** the test split has high anomaly density (~27.8%), training data contains missing values and unlabeled anomalies, and labeled segments predominantly exhibit univariate deviations ([Pinet et al.](https://arxiv.org/abs/2606.02670)).

#### [Server Machine Dataset](https://github.com/NetManAIOps/OmniAnomaly) (SMD)

Multivariate server-machine telemetry from 28 machines used for operations monitoring.

- Access: public through the OmniAnomaly repository.
- Anomalies: real operational anomalies.
- Publication: [Robust Anomaly Detection for Multivariate Time Series through Stochastic Recurrent Neural Network](https://dl.acm.org/doi/10.1145/3292500.3330672).
- **Benchmark caveat:** series quality and label alignment vary substantially across the 28 machines, and point-adjusted aggregate F1 scores are heavily inflated ([Kim et al.](https://arxiv.org/abs/2109.05257); [TSB-AD](https://openreview.net/forum?id=R6kJtWsTGy)).

### Network & Cyber-Physical Security

#### [BATADAL](https://www.batadal.net/index.html)

SCADA measurements from the simulated C-Town water distribution network under normal operation and cyber-attack scenarios.

- Access: public challenge website.
- Anomalies: simulated cyber-physical attacks.
- Publication: [Battle of the Attack Detection Algorithms: Disclosing Cyber Attacks on Water Distribution Networks](https://riunet.upv.es/handle/10251/144105).

#### [CESNET-TimeSeries24 / 26](https://zenodo.org/records/13382427)

Large-scale ISP traffic time series from the CESNET3 network over IP, institutional, and subnet levels: 40 weeks in [CESNET-TimeSeries24](https://zenodo.org/records/13382427) and 996 days (plus a 4.5-year longitudinal subnet) in [CESNET-TimeSeries26](https://zenodo.org/records/21945629).

- Access: open Zenodo records; tooling: [CESNET/cesnet-tszoo](https://github.com/CESNET/cesnet-tszoo).
- Anomalies: unlabeled operational traffic (with documented outages and infrastructure structural breaks).
- Publications: [CESNET-TimeSeries24](https://www.nature.com/articles/s41597-025-04603-x) and [CESNET-TimeSeries26](https://arxiv.org/abs/2610.14799).
- **Benchmark caveat:** lacks comprehensive pointwise ground-truth anomaly labels; intended for forecasting, concept-drift, and unsupervised anomaly detection rather than plug-and-play labeled detection scoring.

#### [HIL-based Augmented ICS Security](https://github.com/icsdataset/hai) (HAI)

Industrial-control testbed data augmented with Hardware-in-the-Loop simulation for steam-turbine power generation and pumped-storage hydropower.

- Access: public GitHub repository (versions `20.07`, `21.03`, `22.04`, and `23.05` differ in channel counts and attack complexity; always state the exact release).
- Anomalies: deliberately induced ICS attacks.
- Publication: [HAI 1.0: HIL-based Augmented ICS Security Dataset](https://www.usenix.org/conference/cset20/presentation/shin).

#### [Industrial Control System Cyber Attack Datasets](https://sites.google.com/a/uah.edu/tommy-morris-uah/ics-data-sets)

University of Alabama in Huntsville collection covering cyber attacks and faults across power systems, gas pipelines, water storage tanks, and energy-management testbeds.

- Access: public dataset page.
- Anomalies: deliberately induced cyber attacks and faults.

#### [Kitsune Network Attack](https://archive.ics.uci.edu/dataset/516/kitsune+network+attack)

Chronologically ordered network-packet feature streams from IoT and surveillance-system attacks with benign/malicious labels.

- Access: public UCI Machine Learning Repository dataset.
- Anomalies: deliberately executed network attacks.
- Publication: [Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detection](https://arxiv.org/abs/1802.09089).

#### [N-BaIoT](https://archive.ics.uci.edu/dataset/442/detection+of+iot+botnet+attacks+n+baiot)

Sequential network-traffic feature streams from nine commercial IoT devices infected by Mirai and BASHLITE botnets.

- Access: public UCI Machine Learning Repository dataset.
- Anomalies: deliberately executed botnet attacks.
- Publication: [N-BaIoT: Network-Based Detection of IoT Botnet Attacks Using Deep Autoencoders](https://doi.org/10.1109/MPRV.2018.03367731).

#### [Secure Water Treatment](https://itrust.sutd.edu.sg/itrust-labs-home/itrust-labs_swat/) (SWaT)

Six-stage water-treatment testbed data (11 days: 7 normal, 4 under attack; 51 sensors and actuators) from SUTD's iTrust Centre.

- Access: request required through the [SUTD iTrust](https://itrust.sutd.edu.sg/itrust-labs_datasets/) form.
- Anomalies: deliberately executed cyber-physical attacks.
- Publication: [A Dataset to Support Research in the Design of Secure Water Treatment Systems](https://link.springer.com/chapter/10.1007/978-3-319-71368-7_8).
- **Benchmark caveat:** contains a plant startup transient in training data, sensor drift/recalibration shifts between train and test (e.g., `AIT201`), high attack-point prevalence (~12%), strong PA inflation, and predominantly univariate-detectable segments ([TimeSeAD](https://openreview.net/forum?id=iMmsCI0JsS); [Kim et al.](https://arxiv.org/abs/2109.05257); [Pinet et al.](https://arxiv.org/abs/2606.02670)).

#### [Water Distribution](https://itrust.sutd.edu.sg/itrust-labs-home/itrust-labs_wadi/) (WADI)

Water-distribution testbed data (16 days: 14 normal, 2 under attack; 123 sensors and actuators) from SUTD's iTrust Centre.

- Access: request required through the [SUTD iTrust](https://itrust.sutd.edu.sg/itrust-labs_datasets/) form.
- Anomalies: deliberately executed cyber-physical attacks.
- **Benchmark caveat:** includes a multi-hour startup transient, a training-series split discontinuity in v2, rescaled channels between splits (e.g., `2B_AIT_002_PV`), and strong PA inflation ([TimeSeAD](https://openreview.net/forum?id=iMmsCI0JsS); [Kim et al.](https://arxiv.org/abs/2109.05257)).

### Industrial, Energy & Process Control

#### [3W Dataset 2.0.0](https://github.com/petrobras/3W) (3W)

Oil-well time-series instances containing rare undesirable events (nine event classes in Parquet format), released with exploration and benchmarking tooling.

- Access: public GitHub repository.
- Anomalies: mixed real operational, simulated, and hand-drawn undesirable events.
- Publication: [3W Dataset 2.0.0: a realistic and public dataset with rare undesirable real events in oil wells](https://doi.org/10.1038/s41597-026-07225-z).

#### [Batch Distillation Anomaly Detection Dataset](https://zenodo.org/records/17395543)

1 Hz recordings from 119 physical laboratory experiments on a batch-distillation plant (18 sensors, 13 actuators) with paired fault-free and induced-anomaly runs, measurement uncertainty, and expert annotations.

- Access: open Zenodo record (CC BY 4.0).
- Anomalies: deliberately induced physical plant anomalies.
- Publication: [Batch Distillation Data for Developing Machine Learning Anomaly Detection Methods](https://doi.org/10.1038/s41597-026-07124-3).

#### [NoBOOM](https://www.kaggle.com/datasets/faebs94/noboom-anomaly-detection-in-chemical-processes)

Chemical-process time-series anomaly-detection collection spanning industrial, pilot-scale, and laboratory-scale process data.

- Access: public Kaggle dataset; repository: [wagner-d/noboom](https://github.com/wagner-d/noboom).
- Anomalies: mixed real industrial and induced pilot/lab faults.
- Publication: [NoBOOM: Chemical Process Datasets for Industrial Anomaly Detection](https://openreview.net/forum?id=qiLboR0ocm).

#### [Packaging Industry Anomaly Detection](https://zenodo.org/records/7071747) (PIADE)

Industrial packaging-machine production intervals, machine states, alarms, throughput, and one-hour aggregate sequences.

- Access: open Zenodo record.
- Anomalies: real industrial alarms and operational anomalies.

#### [PRONTO Heterogeneous Benchmark Dataset](https://zenodo.org/records/1341583)

Industrial-scale multiphase flow facility data (Cranfield University) combining process SCADA measurements, alarm logs, high-frequency ultrasonic/pressure streams, and operation logs across varying operating conditions.

- Access: open Zenodo record (CC BY 4.0).
- Anomalies: deliberately induced incipient and intermittent process faults.
- Publication: [A heterogeneous benchmark dataset for data analytics: Multiphase flow facility case study](https://doi.org/10.1016/j.jprocont.2019.04.009).

#### [Skoltech Anomaly Benchmark](https://github.com/waico/SKAB) (SKAB)

Multivariate sensor readings (8 sensors across 34 runs) from a water-circulation testbed with outlier and changepoint markups plus evaluation utilities.

- Access: public GitHub repository.
- Anomalies: deliberately induced valve-switch faults.
- **Benchmark caveat:** short runs (~1,100 steps each) with high anomaly prevalence (~35%) and induced testbed faults; the planned v1.0 expansion did not ship after testbed downtime, and early v0.9 leaderboard numbers evaluated train and test together.

#### [Tennessee Eastman Process Simulation](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/6C3JR1) (TEP)

Standard industrial process-control benchmark built around simulated chemical-plant operations and process faults.

- Access: open Harvard Dataverse record; helpful resources: [TEP introduction](https://keepfloyding.github.io/posts/Ten-East-Proc-Intro/) and [PyTEP](https://github.com/ccreinartz11/pytep) (custom PyTEP simulations require MATLAB/Simulink).
- Anomalies: simulated process faults.

#### [Wind Turbine SCADA for Early Fault Detection](https://zenodo.org/records/10958775)

Real-world SCADA data from three wind farms released for wind-turbine anomaly and early-fault detection (CARE benchmark).

- Access: open Zenodo record.
- Anomalies: real operational turbine faults.
- Publication: [CARE to Compare: A real-world dataset for anomaly detection in wind turbine data](https://arxiv.org/abs/2404.10320).

### Rotating Machinery & Mechanical Faults

#### [Airbus Helicopter Accelerometer](https://doi.org/10.3929/ethz-b-000415151)

Helicopter vibration measurements from accelerometers placed at multiple positions and directions for abnormal sensor behavior detection.

- Access: ETH Research Collection record.
- Anomalies: real flight-test vibration anomalies.

#### [Case Western Reserve University Bearing Data](https://engineering.case.edu/bearingdatacenter/download-data-file) (CWRU)

Classic bearing vibration recordings for normal bearings and single-point drive-end and fan-end defects across motor loads.

- Access: public download page.
- Anomalies: seeded electro-discharge-machining (EDM) bearing faults.
- **Benchmark caveat:** seeded faults are cleaner than natural degradation, several records lack classic fault signatures or contain measurement artifacts ([Smith and Randall](https://doi.org/10.1016/j.ymssp.2015.04.021)), and naive window-level splits leak identical physical bearings across train and test ([Vieira et al.](https://arxiv.org/abs/2509.22267)).

#### [Gearbox Faults](https://search-data.ubfc.fr/FR-13002091000019-2023-03-06_LASPI-Detection-and-diagnostics-of-gearbox.html) (LASPI)

Current, voltage, and vibration measurements from an electromechanical drive system with gearbox faults.

- Access: open UBFC data record.
- Anomalies: induced gearbox faults.

#### [MetroPT-3](https://archive.ics.uci.edu/dataset/791/metropt+3+dataset)

Air-compressor sensor streams from the Porto metro system for online anomaly detection and failure prediction in railway maintenance.

- Access: public UCI dataset.
- Anomalies: real operational air-production unit failures.
- Publication: [Predictive maintenance based on anomaly detection using deep learning for air production unit in the railway industry](https://doi.org/10.1109/DSAA53316.2021.9564181). The related [MetroPT](https://www.nature.com/articles/s41597-022-01877-3) dataset (Scientific Data, 2022) is a separate, later collection.

#### [Rotor and Stator Faults in Rotating Machines](https://search-data.ubfc.fr/FR-13002091000019-2023-03-06-03_AMPERE-Detection-and-diagnostics-of-rotor-and.html) (AMPERE)

Speed, current, voltage, and vibration measurements from a three-phase asynchronous motor system.

- Access: open UBFC data record.
- Anomalies: induced rotor and stator faults.

### Water & Environmental Monitoring

#### [EDEN ISS 2020 Telemetry](https://zenodo.org/records/11485183)

Equidistant telemetry from 97 sensors in the EDEN ISS Antarctic research greenhouse.

- Access: open Zenodo record.
- Anomalies: real operational greenhouse anomalies.
- Publication: [Unraveling Anomalies in Time](https://arxiv.org/abs/2406.09825).

#### [GECCO Drinking Water Quality Challenges](https://zenodo.org/records/3884398)

Water-quality sensor streams from the GECCO Industrial Challenges on online anomaly and event detection for drinking-water monitoring.

- Access: open Zenodo records for [GECCO 2018](https://zenodo.org/records/3884398) and [GECCO 2019](https://zenodo.org/records/4304080).
- Anomalies: real operational water-quality events.

#### [Hourly Anomaly Scores and Leak Labels for Urban Water Distribution](https://zenodo.org/records/15096167)

Hourly multi-source water-distribution data from a Slovak utility, mapping SCADA, energy, and environmental anomaly scores to confirmed leak labels.

- Access: open Zenodo record.
- Anomalies: confirmed real urban water-network leaks.
- Publication: [A multisource dataset for anomaly detection and fault prediction in urban water distribution networks](https://www.nature.com/articles/s41597-026-07203-5).

#### [Leak Simulations in Experimental Water Distribution Systems](https://data.mendeley.com/datasets/tbrnp6vrnj/1)

Labeled leak and no-leak accelerometer, hydrophone, and dynamic-pressure signals from a laboratory-scale water-distribution testbed.

- Access: open Mendeley Data record.
- Anomalies: induced laboratory leak events across multiple topologies.
- Publication: [Benchmarking dataset for leak detection and localization in water distribution systems](https://pubmed.ncbi.nlm.nih.gov/37128586/).

#### [WDSEventDB](https://zenodo.org/records/17547955)

Real-time hardware-in-the-loop water-distribution testbed data containing cyberattack, leakage, and sensor-failure events for multimodal event diagnosis.

- Access: open Zenodo record.
- Anomalies: induced cyberattacks, leakages, and sensor failures.

### Space, Physics & Other Domains

#### [Controlled Anomalies Time-Series](https://zenodo.org/records/8338435) (CATS)

Simulated dynamical-system benchmark (17 variables: control commands, external stimuli, and telemetry; 5M timestamps at 1 Hz) with 200 non-overlapping injected anomalies and root-cause metadata.

- Access: open Zenodo record.
- Anomalies: synthetic controlled injections (noise-free baseline).

#### [ESA Anomaly Dataset and Benchmark](https://zenodo.org/records/12528696) (ESA-AD / ESA-ADB)

Large-scale real satellite telemetry from three ESA missions with operator-curated anomaly annotations separating true anomalies from rare-but-nominal events (two missions in the benchmark).

- Access: open Zenodo record; benchmark code: [kplabs-pl/ESA-ADB](https://github.com/kplabs-pl/ESA-ADB).
- Anomalies: real spacecraft operational anomalies (hierarchical operator-oriented evaluation).
- Publication: [European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry](https://arxiv.org/abs/2406.17826).

#### [Localization Data for Person Activity](https://archive.ics.uci.edu/dataset/196/localization+data+for+person+activity)

Wearable sensor recordings from five people performing daily activities, commonly adapted for fall or rare-event detection.

- Access: public UCI dataset; refactored version: [Kaggle anomaly-detection falling events](https://www.kaggle.com/datasets/jorekai/anomaly-detection-falling-people-events).
- Anomalies: real activity/fall events (label mapping required).

#### [NASA SMAP and MSL](https://github.com/khundman/telemanom)

Spacecraft telemetry from NASA's Soil Moisture Active Passive satellite and Mars Science Laboratory rover.

- Access: processed benchmark data in [Telemanom](https://github.com/khundman/telemanom) and [OmniAnomaly](https://github.com/NetManAIOps/OmniAnomaly); source programs: [SMAP](https://nsidc.org/data/smap/data) and [MSL](https://pds-geosciences.wustl.edu/missions/msl/).
- Anomalies: real spacecraft incident reports.
- Publications: [Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding](https://dl.acm.org/doi/10.1145/3219819.3219845) and [OmniAnomaly](https://dl.acm.org/doi/10.1145/3292500.3330672).
- **Benchmark caveat:** each series contains only **one continuous telemetry channel** plus 24 (SMAP) or 54 (MSL) one-hot binary command channels, rather than multi-sensor telemetry ([TimeSeAD](https://openreview.net/forum?id=iMmsCI0JsS)). Audits also report label ambiguity, high anomaly density, and run-to-failure bias ([Wu and Keogh](https://arxiv.org/abs/2009.13807)).

#### [Real Electronic Signal Data from Particle Accelerator Power Systems](https://data.mendeley.com/datasets/kbbrw99vh8/5)

Waveform time series from High Voltage Converter Modulators at the Spallation Neutron Source, labeled as normal or faulty.

- Access: open Mendeley Data record.
- Anomalies: real power-electronics faults.
- Publication: [Real electronic signal data from particle accelerator power systems for machine learning anomaly detection](https://pmc.ncbi.nlm.nih.gov/articles/PMC9309398/).

#### [Rate Anomalies](https://www.kaggle.com/datasets/drscarlat/time-series)

Kaggle dataset with ~509k rows, 11 features, and very low anomaly density.

- Access: Kaggle account may be required (provenance is less clear than archival or paper-backed datasets).
- Anomalies: unspecified provenance; useful for extreme-imbalance pipeline tests.

#### [SWAN-SF](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/EBCFKM)

Space Weather Analytics for Solar Flares: multivariate photospheric magnetic-field time series from NASA's SDO/HMI across 4,075 active regions with extremely imbalanced solar-flare event labels (expanded to 7,730 regions and 182 parameters in [SWAN-SF-V2](https://arxiv.org/abs/2610.04591)).

- Access: open Harvard Dataverse record (CC0).
- Anomalies: real solar-flare rare events (M- and X-class flares).
- Publication: [Multivariate time series dataset for space weather data analytics](https://doi.org/10.1038/s41597-020-0548-x).

## Benchmark Collections

Multi-dataset suites, large archives, and synthetic benchmark generators with standardized evaluation protocols.

### [GutenTAG](https://github.com/TimeEval/GutenTAG)

Configurable synthetic univariate and multivariate time-series anomaly generator and dataset collection integrated with TimeEval.

- Access: public GitHub repository and Python package.
- Publication: [TimeEval: A Benchmarking Toolkit for Time Series Anomaly Detection Algorithms](https://vldb.org/pvldb/vol15/p3678-schmidl.pdf).
- **Benchmark caveat:** maintainers documented an end-of-series smoothing artifact in most random-walk series from the published collection; the generator was fixed, while the original series remain for reproducibility ([TimeEval dataset notes](https://timeeval.github.io/evaluation-paper/notebooks/Datasets.html)).

### [mTSBench](https://github.com/PLAN-Lab/mTSBench)

Large-scale benchmark for multivariate time-series anomaly detection and unsupervised model selection (344 labeled series from 19 datasets across 12 domains).

- Access: public GitHub repository with loading guidance.
- Publication: [mTSBench: Benchmarking Multivariate Time Series Anomaly Detection and Model Selection at Scale](https://arxiv.org/abs/2506.21550).

### [Numenta Anomaly Benchmark](https://github.com/numenta/NAB) (NAB)

Streaming univariate anomaly-detection benchmark (58 real and synthetic series) with a real-time early-detection scoring system.

- Access: public GitHub repository.
- Publication: [Evaluating Real-time Anomaly Detection Algorithms – the Numenta Anomaly Benchmark](https://arxiv.org/abs/1510.03336).
- **Benchmark caveat:** published audits identify trivial cases, label problems, unrealistic anomaly density, and positional bias in parts of the collection ([Wu and Keogh](https://arxiv.org/abs/2009.13807)).

### [TAB](https://github.com/decisionintelligence/TAB)

Unified TSAD benchmarking suite and leaderboard spanning 29 public multivariate datasets and 1,635 univariate time series across statistical, deep, LLM-based, and time-series foundation models.

- Access: public GitHub repository.
- Publication: [TAB: Unified Benchmarking of Time Series Anomaly Detection Methods](https://arxiv.org/abs/2506.18046) ([PVLDB 2025](https://www.vldb.org/pvldb/vol18/p2775-hu.pdf)).

### [TimeEval Dataset Collection](https://timeeval.github.io/evaluation-paper/notebooks/Datasets.html)

Dataset overview and metadata reference behind the [TimeEval](https://github.com/TimeEval/TimeEval) evaluation study, spanning many univariate and multivariate TSAD datasets.

- Access: public overview and linked downloads.
- Publication: [TimeEval: A Benchmarking Toolkit for Time Series Anomaly Detection Algorithms](https://vldb.org/pvldb/vol15/p3678-schmidl.pdf).

### [TimeSeAD](https://github.com/wagner-d/TimeSeAD)

Multivariate deep TSAD benchmarking library providing curated dataset loaders, diagnostic quality-analysis tools, recall-consistent evaluation metrics, and synthetic testbeds.

- Access: public GitHub repository.
- Publication: [TimeSeAD: Benchmarking Deep Multivariate Time-Series Anomaly Detection](https://openreview.net/forum?id=iMmsCI0JsS).

### [TimeSeriesBench / EasyTSAD](https://github.com/CSTCloudOps/EasyTSAD)

Industrial-grade univariate TSAD benchmark and toolkit evaluating detectors across single-series, all-in-one, and zero-shot settings, accompanied by an expert-annotated industrial dataset.

- Access: public GitHub repository and Python package.
- Publication: [TimeSeriesBench: An Industrial-Grade Benchmark for Time Series Anomaly Detection Models](https://arxiv.org/abs/2402.10802).

### [TSB-AD](https://github.com/TheDatumOrg/TSB-AD)

Curated univariate and multivariate TSAD benchmark (1,070 time series across 40 datasets) explicitly filtered for dataset integrity and evaluated with VUS-PR across 40 detectors.

- Access: public GitHub repository and Python package (`pip install TSB-AD`).
- Publication: [The Elephant in the Room: Towards A Reliable Time-Series Anomaly Detection Benchmark](https://openreview.net/forum?id=R6kJtWsTGy).

### [Time-Series Benchmarking Suite for Univariate Anomaly Detection](https://github.com/TheDatumOrg/TSB-UAD) (TSB-UAD)

Earlier end-to-end univariate benchmark suite spanning 18 public datasets plus synthetic transformations (largely superseded in integrity filtering by [TSB-AD](#tsb-ad)).

- Access: public GitHub repository.
- Publication: [TSB-UAD: An End-to-End Benchmark Suite for Univariate Time-Series Anomaly Detection](https://www.vldb.org/pvldb/vol15/p1697-paparrizos.pdf).
- **Benchmark caveat:** constituent datasets vary widely in label provenance, anomaly prevalence, and difficulty; report dataset-level filtering rather than treating all series as uniformly valid ([Barrish and van Vuuren](https://openreview.net/forum?id=RyMLAr5tFU)).

### [UCR Time Series Anomaly Archive](https://www.cs.ucr.edu/~eamonn/time_series_data_2018/)

Archive of 250 univariate time-series anomaly-detection datasets designed to eliminate common benchmark flaws.

- Access: direct [ZIP download](https://www.cs.ucr.edu/~eamonn/time_series_data_2018/UCR_TimeSeriesAnomalyDatasets2021.zip).
- Publication: [Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress](https://arxiv.org/abs/2009.13807).
- **Benchmark caveat:** every series contains *strictly one* anomaly located strictly in the test split after a clean training prefix; this structural prior can be exploited by argmax/top-1 detectors and does not reflect multi-anomaly or contaminated-training settings.

## Related Datasets

Datasets not originally created as generic anomaly-detection benchmarks, but useful for rare-event detection, temporal fraud/outlier baselines, degradation modeling, or event detection.

### [CalIt2 Building People Counts](https://archive.ics.uci.edu/dataset/156/calit2+building+people+counts)

Two-stream people-count data from the UCI CalIt2 building, used for detecting unusual building events.

- Access: public UCI dataset page.
- Domain: urban and building event detection.

### [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

Chronologically ordered credit-card transactions with highly imbalanced fraud labels.

- Access: Kaggle account may be required.
- Domain: temporal fraud-detection baselines (tabular event sequence rather than regular-interval time series).

### [Daphnet Freezing of Gait](https://archive.ics.uci.edu/dataset/245/daphnet+freezing+of+gait)

Wearable accelerometer streams from Parkinson's disease patients with annotated freezing-of-gait episodes.

- Access: public UCI dataset page.
- Domain: wearable health monitoring and rare-event detection.
- **Benchmark caveat:** common univariate conversions of the original multivariate recordings can produce nearly unsolvable series ([Barrish and van Vuuren](https://openreview.net/forum?id=RyMLAr5tFU)).

### [Metro Interstate Traffic Volume](https://archive.ics.uci.edu/dataset/492/metro+interstate+traffic+volume)

Hourly traffic volume on Interstate 94 with weather and holiday covariates (no ground-truth anomaly labels).

- Access: public UCI dataset page.
- Domain: traffic forecasting and unsupervised event/anomaly analysis.

### [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/) (MITDB)

Forty-eight half-hour, two-channel ambulatory ECG recordings with ~110,000 cardiologist-adjudicated beat annotations.

- Access: open PhysioNet database (ODC-By 1.0).
- Domain: cardiac arrhythmia and physiological event detection.
- **Benchmark caveat:** not created as a generic anomaly dataset; state how beat classes map to anomalies and filter recordings with unreasonably high anomaly density ([Barrish and van Vuuren](https://openreview.net/forum?id=RyMLAr5tFU)).

### [MIT-BIH Supraventricular Arrhythmia Database](https://physionet.org/content/svdb/1.0.0/) (SVDB)

Seventy-eight half-hour ECG recordings supplementing supraventricular-arrhythmia examples in MITDB.

- Access: open PhysioNet database (ODC-By 1.0).
- Domain: cardiac arrhythmia and physiological event detection.
- **Benchmark caveat:** not created as a generic anomaly dataset; state the anomaly-label mapping and filter recordings with unreasonably high anomaly density ([Barrish and van Vuuren](https://openreview.net/forum?id=RyMLAr5tFU)).

### [NASA C-MAPSS and N-CMAPSS](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/)

Simulated commercial turbofan engine run-to-failure trajectories for prognostics and fault diagnostics; N-CMAPSS incorporates real commercial flight conditions across 128 engine units and seven failure modes.

- Access: open NASA PCoE repository.
- Publication: [Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics](https://www.mdpi.com/2306-5729/6/1/5).
- **Benchmark caveat:** trajectories are strictly run-to-failure simulations designed for remaining-useful-life (RUL) and degradation modeling rather than stationary rare-anomaly detection.

### [NYC Taxi Traffic](https://www.kaggle.com/datasets/julienjta/nyc-taxi-traffic)

Passenger-count time series containing well-known anomalous events such as holidays, the NYC Marathon, and a snowstorm.

- Access: Kaggle account may be required (also included in [NAB](#numenta-anomaly-benchmark-nab)).
- Domain: urban mobility and event detection.

### [PaySim](https://github.com/EdgarLopezPhD/PaySim)

Synthetic mobile-money transaction log simulator for fraud-detection experiments.

- Access: public GitHub repository; pre-generated dataset: [PaySim 1.0](https://www.kaggle.com/datasets/ealaxi/paysim1).
- Domain: financial transaction fraud detection.

### [SMTP](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_kddcup99.html)

Modified subset of KDD Cup 1999 network connection records commonly used as an outlier-detection benchmark.

- Access: available via scikit-learn with `fetch_kddcup99(subset="smtp")`.
- **Benchmark caveat:** tabular connection records without timestamps (derived from synthetic DARPA 1998 traffic with heavy duplication); validate suitability before using with sequence models.

## Data Hubs and Catalogs

- **[ADRepository](https://github.com/mala-lab/ADBenchmarks-anomaly-detection-datasets)** — Research dataset repository for anomaly detection across modalities, including a time-series section.
- **[EDP Open Data](https://edp.com/en/innovation/data)** — Open datasets for solar photovoltaic, wind, and thermal-energy technology.
- **[Hugging Face Datasets](https://huggingface.co/datasets?sort=trending&search=time+series+anomaly)** — Community dataset hub with a growing collection of time-series and anomaly-detection mirrors.
- **[IEEE DataPort](https://ieee-dataport.org/)** — Dataset sharing platform connected to IEEE research publications.
- **[NASA Prognostics Center of Excellence Data Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/)** — Prognostics and systems-health repository covering battery, bearing, milling, and C-MAPSS turbofan degradation time series.
- **[Open Time Series](https://opentimeseries.com/datasets/public_datasets/)** — Catalog of public time-series dataset portals, benchmark collections, and domain-specific sources.
- **[PHM Society Data Repository](https://data.phmsociety.org/)** — Prognostics and Health Management Society repository for data challenges and condition-monitoring datasets.
- **[PhysioNet Open Access Databases](https://physionet.org/about/database/)** — Large collection of physiological and clinical research time series with software and documentation.
- **[Wind Turbine SCADA Open Data](https://github.com/sltzgs/Wind_Turbine_SCADA_open_data)** — Curated index linking open wind-turbine SCADA datasets across multiple wind farms (access varies by source).
- **[Zenodo Time-Series Anomaly Search](https://zenodo.org/search?q=anomaly%20detection%20time%20series&f=resource_type%3Adataset&f=access_status%3Aopen&f=file_type%3Acsv&f=file_type%3Atxt&f=file_type%3Azip&f=file_type%3Ahdf5&f=file_type%3Axlsx&l=list&p=1&s=10&sort=bestmatch)** — Open-science search across CSV, TXT, ZIP, HDF5, and XLSX time-series anomaly datasets.

---

## Contributing & License

Contributions, broken-link fixes, and sourced benchmark caveats are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). This list is dedicated to the public domain under [CC0 1.0 Universal](LICENSE).
