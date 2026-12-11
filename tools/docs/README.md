# Documentation tooling

The site in `docs/` is built with [Zensical](https://zensical.org/) from `zensical.toml`.

| Script | Purpose |
| --- | --- |
| `sync_pages.py` | Reads the front matter of every dataset page and regenerates the facts block of each page, the section and comparison tables, the caveat table, the home-page stats, the navigation in `zensical.toml` and the catalog figures. `--check` only reports what is out of date (used in CI). |
| `figures.py` | Renders data-preview figures to `docs/assets/figures/<slug>/`. Pass slugs to render a subset. |
| `figstyle.py` | Shared plot style (fonts, colours, anomaly shading). |
| `fetch_data.py` | Sparse-clones the public GitHub sources that `figures.py` reads into `.data/` (or `$TSAD_DATA`). |

```bash
pip install -r tools/docs/requirements.txt
python tools/docs/sync_pages.py     # after editing any dataset page
zensical serve                      # preview at http://localhost:8000

# only when changing data previews
python tools/docs/fetch_data.py
python tools/docs/figures.py nab smd
```

Figures are committed, so building the site needs neither the data nor `figures.py`.

## Styling

All site styling is in `docs/stylesheets/extra.css`. The colours are defined once at the top of that file, as one block of tokens for light mode and one for dark mode; the rest of the file only refers to them.

Figures are rendered on a white background. In dark mode the stylesheet inverts them, so a new figure needs no dark variant, provided it is drawn on white like the others.

## Adding a dataset page

Copy a page from the same section of `docs/datasets/`, edit the front matter and the text sections, then run `sync_pages.py`. Front matter fields: `title`, `short`, `summary`, `domain`, `modality`, `provenance` (Real, Induced, Simulated, Synthetic, Mixed, Unlabeled, Unspecified), `access` (Open, Gated, Login, Request), `caveat`, `year`, `size`, `channels`, `sampling`, `anomaly_types`, `labels`, `anomaly_rate`, `license`, `released`, `source`, `paper`, `code`. Quote values that contain a colon.
