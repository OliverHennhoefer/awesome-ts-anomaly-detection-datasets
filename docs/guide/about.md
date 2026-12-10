---
title: About and contributing
---

# About and contributing

This site is generated from the [awesome-ts-anomaly-detection-datasets](https://github.com/OliverHennhoefer/awesome-ts-anomaly-detection-datasets) repository. The list in the README is the source of which datasets are included; this site adds one documented page per dataset.

## How the pages are built

Each dataset page is a Markdown file in `docs/datasets/<section>/` with a YAML front matter block holding its facts (domain, modality, provenance, access, size, labels, licence and links). The script `tools/docs/sync_pages.py` reads these blocks and generates:

- the tag row, summary and **At a glance** table on each page,
- the tables on the section pages, the [comparison table](comparison.md) and the caveat list in [Benchmark quality](benchmark-quality.md),
- the navigation in `zensical.toml`,
- the catalog figures on the home page.

The text sections are written by hand. The site is built with [Zensical](https://zensical.org/).

## How the figures are made

Data previews are drawn by `tools/docs/figures.py` with a shared style (`tools/docs/figstyle.py`): series in dark grey, labelled anomalies shaded in red, one accent colour for categories. The script reads datasets from a local folder and only redraws figures whose data is present. Datasets whose data is behind a login, a request form or a host that was not reachable when the pages were built have a diagram instead of a preview.

## Contributing

To add or correct a dataset:

1. Add or edit the entry in `README.md` as described in [CONTRIBUTING.md](https://github.com/OliverHennhoefer/awesome-ts-anomaly-detection-datasets/blob/main/CONTRIBUTING.md).
2. Copy an existing page in the right section of `docs/datasets/`, update the front matter and write the sections. Cite a source for every number.
3. Run `python tools/docs/sync_pages.py` and `zensical serve` to preview.

Pull requests that fix numbers, licences or citations are especially welcome.

## Licence

The list and these pages are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The datasets themselves keep their own licences, given on each page.
