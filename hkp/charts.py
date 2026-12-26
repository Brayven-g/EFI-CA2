"""Slide-ready charts, in the quant-research house colours."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

BLUE, ORANGE, GRAY, RED = "#2a78d6", "#eb6834", "#8a8984", "#e34948"
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e6e5e1", "#fcfcfb"
SHADES = ["#8db9ee", "#2a78d6", "#0d366b"]
plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE, "axes.edgecolor": GRID,
    "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "axes.labelcolor": INK2, "xtick.color": INK2,
    "ytick.color": INK2, "text.color": INK, "axes.titleweight": "bold", "axes.titlesize": 16,
    "axes.titlelocation": "left", "axes.titlepad": 14, "axes.spines.top": False, "axes.spines.right": False,
    "font.size": 12, "legend.frameon": False})


def _save(fig, path, demo):
    if demo:
        fig.text(0.995, 0.01, "SIMULATED DATA - do not present", ha="right", color=RED, fontsize=12, weight="bold")
    fig.savefig(path, dpi=160, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def weights(w, labels, path, demo):
    order = np.argsort(w)
    order = order[w[order] > 0.0005]
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.barh([labels[i] for i in order], w[order], color=BLUE, height=0.62)
    for y, i in enumerate(order):
        ax.text(w[i] + 0.003, y, f"{w[i]:.0%}", va="center")
    ax.set_title("Higher-risk portfolio")
    ax.xaxis.set_visible(False)
    ax.grid(False)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(length=0)
    _save(fig, path, demo)


def frontier(curve, assets, chosen, cap, path, demo):
    """assets: [(label, vol, ret)]"""
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter([a[1] for a in assets], [a[2] for a in assets], color=GRAY, s=45, zorder=3)
    placed = []
    span = ax.get_ylim()[1] - ax.get_ylim()[0]
    for name, v, m in sorted(assets, key=lambda a: a[2]):
        y = m
        while any(abs(y - q) < 0.045 * span and abs(v - p) < 0.09 for p, q in placed):
            y += 0.012 * span
        placed.append((v, y))
        ax.annotate(name, (v, y), xytext=(8, 0), textcoords="offset points", va="center", fontsize=10, color=INK2,
                    zorder=6, bbox={"facecolor": SURFACE, "edgecolor": "none", "pad": 1})
    ax.plot(curve[:, 0], curve[:, 1], color=BLUE, lw=2.5, label="Best portfolios within the limits")
    ax.scatter(*chosen, s=130, color=ORANGE, edgecolor=SURFACE, lw=2, zorder=5, label="Our portfolio")
    ax.axvline(cap, color=RED, lw=1.2, ls="--", label=f"Volatility cap ({cap:.0%})")
    ax.set(title="Risk against expected return", xlabel="Volatility a year", ylabel="Expected return a year")
    ax.set_xlim(left=0)
    ax.xaxis.set_major_formatter(PercentFormatter(1, 0))
    ax.yaxis.set_major_formatter(PercentFormatter(1, 0))
    ax.legend(loc="lower right")
    _save(fig, path, demo)


def growth(index, streams, dds, path, demo, split=None):
    cols = dict(zip(streams, [BLUE, ORANGE, GRAY]))
    fig, (a, b) = plt.subplots(2, 1, figsize=(11, 7.2), sharex=True, height_ratios=[2.2, 1])
    for k, r in streams.items():
        eq = 100 * np.cumprod(1 + r)
        a.plot(index, eq, color=cols[k], lw=2, label=f"{k}: {eq[-1]:,.0f}")
        b.plot(index, dds[k], color=cols[k], lw=1.5)
    if split is not None:
        for ax in (a, b):
            ax.axvline(split, color=RED, lw=1.2, ls="--")
        a.annotate(" Holdout", (split, 1), xycoords=("data", "axes fraction"), va="top", color=INK2)
    a.set_title("Growth of HK$100, after trading costs", pad=42)
    a.legend(loc="lower left", bbox_to_anchor=(-0.01, 1), ncol=3)
    b.set_title("Fall from previous peak", fontsize=13)
    b.yaxis.set_major_formatter(PercentFormatter(1, 0))
    _save(fig, path, demo)


def bell_curves(sims, labels, path, demo):
    """One small chart per asset: spread of the simulated return a year, with bear, base and bull marked."""
    rows = int(np.ceil(len(labels) / 2))
    fig, axes = plt.subplots(rows, 2, figsize=(11, 2.1 * rows))
    for ax, name, x in zip(axes.flat, labels, sims.T):
        lo, hi = np.quantile(x, [0.005, 0.995])
        ax.hist(x, bins=60, range=(lo, hi), color=SHADES[0])
        for q, c in ((0.25, RED), (0.5, INK), (0.75, BLUE)):
            v = np.quantile(x, q)
            ax.axvline(v, color=c, lw=1.8, label=f"{ {0.25: 'Bear', 0.5: 'Base', 0.75: 'Bull'}[q]} {v:.0%}")
        ax.set_title(name, fontsize=12, pad=6)
        ax.set_yticks([])
        ax.grid(False)
        ax.xaxis.set_major_formatter(PercentFormatter(1, 0))
        ax.legend(fontsize=9, loc="upper right", handlelength=1)
    for ax in list(axes.flat)[len(labels):]:
        ax.set_visible(False)
    fig.suptitle("Simulated return a year over 4 years (each chart has its own scale)", x=0.01, ha="left", weight="bold", fontsize=15)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.25 / (2.1 * rows)))
    _save(fig, path, demo)


def stress(table, path, demo):
    levels = [c for c in table.columns if c != "Type"]
    y = np.arange(len(table))[::-1]
    h = 0.8 / len(levels)
    fig, ax = plt.subplots(figsize=(11, 0.95 * len(table) + 1.6))
    for i, L in enumerate(levels):
        v = table[L].astype(float).values
        pos = y + 0.4 - h * (i + 0.5)
        ax.barh(pos, v, height=h * 0.88, color=SHADES[i % 3], label="No borrowing" if L == "1x" else f"{L} leverage")
        for p, val in zip(pos, v):
            ax.annotate(f"{val:.0%}", (val, p), xytext=(-5 if val < 0 else 5, 0), textcoords="offset points",
                        va="center", ha="right" if val < 0 else "left", fontsize=10)
    ax.set_yticks(y, [f"{k}\n({t})" for k, t in table["Type"].items()])
    ax.margins(x=0.1)
    ax.axvline(0, color=INK2, lw=1)
    ax.xaxis.set_major_formatter(PercentFormatter(1, 0))
    ax.set_title("What the portfolio would lose in a crisis")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.07), ncol=len(levels))
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    _save(fig, path, demo)
