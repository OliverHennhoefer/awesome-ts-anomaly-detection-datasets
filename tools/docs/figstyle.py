"""Shared plotting style for the documentation figures.

Every figure on the site goes through these helpers so that all dataset pages
share one visual language: a single ink colour for signals, one red for
labelled anomalies, one blue for summary marks, recessive grids, and the same
typography and export settings.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "docs" / "assets" / "figures"

INK = "#2b2f36"  # signal lines, primary text
MUTED = "#6b7280"  # secondary text, axes
GRID = "#e5e7eb"
ANOMALY = "#ec4647"  # labelled anomalies (shading and points)
ACCENT = "#257de0"  # summary marks (bars, highlights)
ACCENT_2 = "#f47230"  # second category, used sparingly
ACCENT_3 = "#00b894"  # third category, used sparingly

WIDTH = 9.0  # inches; rendered at DPI below -> ~1300 px wide
DPI = 150

# The catalog overview charts have little detail and sit in the text column
# of the site (about 690 px), so they are drawn narrower (larger type once
# scaled to the column) and exported at a higher resolution.
CATALOG_WIDTH = 7.2
CATALOG_DPI = 200


def setup() -> None:
    family = "Inter" if any("Inter" in f.name for f in font_manager.fontManager.ttflist) else "DejaVu Sans"
    plt.rcParams.update(
        {
            "font.family": family,
            "font.size": 9.5,
            "axes.titlesize": 10,
            "axes.titleweight": "semibold",
            "axes.titlelocation": "left",
            "axes.titlepad": 6,
            "axes.labelsize": 9,
            "axes.labelcolor": MUTED,
            "axes.edgecolor": "#c9cdd3",
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "axes.grid.axis": "y",
            "grid.color": GRID,
            "grid.linewidth": 0.6,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "xtick.major.size": 3,
            "ytick.major.size": 0,
            "legend.frameon": False,
            "legend.fontsize": 8.5,
            "lines.linewidth": 0.9,
            "lines.solid_capstyle": "round",
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "text.color": INK,
        }
    )


def intervals(mask: np.ndarray) -> list[tuple[int, int]]:
    """Return [start, end) index pairs of contiguous True runs."""
    m = np.asarray(mask, dtype=bool).astype(np.int8)
    if m.size == 0:
        return []
    d = np.diff(np.concatenate([[0], m, [0]]))
    starts = np.flatnonzero(d == 1)
    ends = np.flatnonzero(d == -1)
    return list(zip(starts, ends))


def shade(ax, x, mask, *, min_width: float | None = None) -> None:
    """Shade labelled anomaly intervals on an axis."""
    x = np.asarray(x)
    for s, e in intervals(mask):
        x0 = x[s]
        x1 = x[min(e, len(x) - 1)]
        if min_width is not None and (x1 - x0) < min_width:
            mid = x0
            x0, x1 = mid - min_width / 2, mid + min_width / 2
        ax.axvspan(x0, x1, color=ANOMALY, alpha=0.16, lw=0, zorder=0)


def mark_points(ax, x, y, mask, size: float = 10) -> None:
    mask = np.asarray(mask, dtype=bool)
    ax.scatter(np.asarray(x)[mask], np.asarray(y)[mask], s=size, color=ANOMALY, zorder=3, lw=0)


def anomaly_legend(ax, *, points: bool = False, extra: list | None = None, loc="upper right") -> None:
    handles = [Patch(facecolor=ANOMALY, alpha=0.25, label="Labelled anomaly")]
    if points:
        handles = [
            plt.Line2D([], [], marker="o", ls="", color=ANOMALY, ms=4, label="Labelled anomaly")
        ]
    if extra:
        handles += extra
    ax.legend(handles=handles, loc=loc, ncols=len(handles), handlelength=1.2, borderaxespad=0.2)


def series(ax, x, y, mask=None, *, points=False, color=INK, lw=None, label=None, shade_min=None):
    ax.plot(x, y, color=color, lw=lw or plt.rcParams["lines.linewidth"], label=label)
    if mask is not None and np.asarray(mask).any():
        if points:
            mark_points(ax, x, y, mask)
        else:
            shade(ax, x, mask, min_width=shade_min)
    ax.margins(x=0.005)


def channels(x, Y, names, mask=None, *, height=0.62, title=None, xlabel=None, units=None):
    """Small multiples: one row per channel, shared x axis, shared anomaly shading."""
    n = len(names)
    fig, axes = plt.subplots(n, 1, figsize=(WIDTH, max(1.6, height * n + 0.7)), sharex=True)
    axes = np.atleast_1d(axes)
    for i, (ax, name) in enumerate(zip(axes, names)):
        y = Y[:, i] if Y.ndim == 2 else Y[i]
        ax.plot(x, y, color=INK, lw=0.8)
        if mask is not None:
            shade(ax, x, mask)
        ax.set_ylabel(name, rotation=0, ha="right", va="center", fontsize=8, color=MUTED)
        ax.set_yticks([])
        ax.grid(False)
        ax.spines["left"].set_visible(False)
        if i < n - 1:
            ax.tick_params(axis="x", length=0)
            ax.spines["bottom"].set_visible(False)
        ax.margins(x=0.003, y=0.12)
    if title:
        axes[0].set_title(title)
    if xlabel:
        axes[-1].set_xlabel(xlabel)
    if mask is not None and np.asarray(mask).any():
        anomaly_legend(axes[0], loc="lower right")
        axes[0].legend_.set_bbox_to_anchor((1.0, 1.0))
    fig.align_ylabels(axes)
    return fig, axes


def hbar(ax, labels, values, *, color=ACCENT, fmt="{:,.0f}", xlabel=None):
    """Horizontal bar chart with direct value labels; largest at top."""
    labels = list(labels)
    values = np.asarray(values, dtype=float)
    y = np.arange(len(labels))[::-1]
    ax.barh(y, values, color=color, height=0.62, lw=0)
    ax.set_yticks(y, labels)
    ax.grid(axis="x")
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    vmax = values.max() if len(values) else 1
    for yi, v in zip(y, values):
        ax.text(v + vmax * 0.01, yi, fmt.format(v), va="center", fontsize=8, color=MUTED)
    ax.set_xlim(0, vmax * 1.12)
    if xlabel:
        ax.set_xlabel(xlabel)


def figure(h: float = 2.6, w: float = WIDTH, **kw):
    return plt.subplots(figsize=(w, h), **kw)


def save(fig, slug: str, name: str, *, dpi: int = DPI) -> Path:
    out = FIG_DIR / slug
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{name}.png"
    fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    return path
