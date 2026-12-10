# Contributing

Thanks for helping improve this list. The goal is to keep it useful, concise, and easy to verify.

## Dataset Entry Format

Use this structure for new entries:

```markdown
### [Dataset Name](https://official-source.example) (ABBR)

One or two sentences describing what the dataset contains and why it is useful for time-series anomaly detection.

- Access: open, request required, login required, or restricted license.
- Anomalies: real operational, induced testbed, synthetic, mixed, or unlabeled.
- Domain: short domain description.
- Publication: [Paper title](https://paper.example).
- Repository: [owner/repo](https://github.com/owner/repo).
- **Benchmark caveat:** concise, sourced limitation on benchmark interpretation.
```

Only include the fields that apply (use `####` headings under domain subsections in `Multivariate Datasets`). Prefer official dataset pages, archival records, and maintained repositories over mirrors. Use the benchmark-caveat field only for a documented limitation, and link the supporting publication or maintainer note.

## Documentation Page

Each entry also has a page on the documentation site under `docs/datasets/<section>/`. When adding a dataset, copy an existing page from the same section, fill in the front matter and the text sections, and run `python tools/docs/sync_pages.py`. See [tools/docs/README.md](tools/docs/README.md) for details. A pull request that only changes the README is also welcome; a maintainer can add the page.

## Review Checklist

- The dataset has temporal structure or is widely used as a time-series anomaly/event/fault benchmark.
- The link points to an official source, archival record, or clearly maintained repository.
- Access requirements and anomaly provenance (real, induced, synthetic, or unlabeled) are stated honestly.
- The description is factual and does not overstate benchmark quality.
- Published benchmark-quality concerns are summarized without turning them into unsupported quality ratings.
- Publications, repositories, and mirrors are labeled as such.
- The entry keeps the **Benchmark caveat** marker, section placement, and Quick Comparison table consistent with the README.

## Scope

Direct anomaly-detection datasets and multi-dataset benchmark collections are prioritized. Related datasets are welcome when they are useful for rare-event, fraud, event, degradation, or fault-detection experiments.
