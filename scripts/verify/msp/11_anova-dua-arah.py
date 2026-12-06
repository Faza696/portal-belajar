"""Verification and editorial chart generation for MSP 11.4 — ANOVA dua arah.

Balanced two-way ANOVA with replication, following Chapter 11.pdf hlm. 35-48:
r = levels of factor A, c = levels of factor B, n' = replications per cell,
n = r*c*n'. Partition SST = SSA + SSB + SSAB + SSE; all three F statistics
use MSE as denominator (hlm. 44-45).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def twoway_from_raw(cells: list[list[list[float]]], alpha: float = 0.05) -> dict[str, Any]:
    """Two-way ANOVA with replication from raw cell data.

    cells[i][j] = list of observations at level i of A, level j of B.
    Balanced design: every cell has the same n' (checked).
    """
    r = len(cells)
    c = len(cells[0])
    reps = [len(cells[i][j]) for i in range(r) for j in range(c)]
    assert len(set(reps)) == 1, "desain harus seimbang (n' sama di semua sel)"
    nrep = reps[0]
    n = r * c * nrep

    cell_means = [[float(np.mean(cells[i][j])) for j in range(c)] for i in range(r)]
    row_means = [float(np.mean([cells[i][j][k] for j in range(c) for k in range(nrep)])) for i in range(r)]
    col_means = [float(np.mean([cells[i][j][k] for i in range(r) for k in range(nrep)])) for j in range(c)]
    grand = float(np.mean([cells[i][j][k] for i in range(r) for j in range(c) for k in range(nrep)]))

    ssa = c * nrep * sum((m - grand) ** 2 for m in row_means)
    ssb = r * nrep * sum((m - grand) ** 2 for m in col_means)
    ssab = nrep * sum(
        (cell_means[i][j] - row_means[i] - col_means[j] + grand) ** 2
        for i in range(r) for j in range(c)
    )
    sse = sum(
        sum((x - cell_means[i][j]) ** 2 for x in cells[i][j])
        for i in range(r) for j in range(c)
    )
    sst = sum(
        sum((x - grand) ** 2 for x in cells[i][j])
        for i in range(r) for j in range(c)
    )
    assert abs(sst - (ssa + ssb + ssab + sse)) < 1e-9

    # Rumus hitung (setara definisi): koreksi = (jumlah semua data)^2 / n
    total = sum(cells[i][j][k] for i in range(r) for j in range(c) for k in range(nrep))
    sum_sq = sum(cells[i][j][k] ** 2 for i in range(r) for j in range(c) for k in range(nrep))
    correction = total * total / n
    sst_alt = sum_sq - correction
    ssa_alt = sum((sum(cells[i][j][k] for j in range(c) for k in range(nrep)) ** 2) / (c * nrep) for i in range(r)) - correction
    ssb_alt = sum((sum(cells[i][j][k] for i in range(r) for k in range(nrep)) ** 2) / (r * nrep) for j in range(c)) - correction
    assert abs(sst_alt - sst) < 1e-9
    assert abs(ssa_alt - ssa) < 1e-9
    assert abs(ssb_alt - ssb) < 1e-9

    df_a, df_b = r - 1, c - 1
    df_ab = (r - 1) * (c - 1)
    df_e = r * c * (nrep - 1)
    assert df_a + df_b + df_ab + df_e == n - 1
    msa, msb, msab, mse = ssa / df_a, ssb / df_b, ssab / df_ab, sse / df_e
    f_a, f_b, f_ab = msa / mse, msb / mse, msab / mse
    out: dict[str, Any] = {
        "r": float(r), "c": float(c), "nrep": float(nrep), "n": float(n),
        "grand": grand, "cell_means": cell_means,
        "row_means": row_means, "col_means": col_means,
        "ssa": float(ssa), "ssb": float(ssb), "ssab": float(ssab),
        "sse": float(sse), "sst": float(sst),
        "sum_sq": float(sum_sq), "correction": float(correction),
        "sst_alt": float(sst_alt), "ssa_alt": float(ssa_alt), "ssb_alt": float(ssb_alt),
        "df_a": float(df_a), "df_b": float(df_b), "df_ab": float(df_ab),
        "df_e": float(df_e), "df_total": float(n - 1),
        "msa": float(msa), "msb": float(msb), "msab": float(msab), "mse": float(mse),
        "f_a": float(f_a), "f_b": float(f_b), "f_ab": float(f_ab),
        "f_crit_a": float(stats.f.ppf(1.0 - alpha, df_a, df_e)),
        "f_crit_b": float(stats.f.ppf(1.0 - alpha, df_b, df_e)),
        "f_crit_ab": float(stats.f.ppf(1.0 - alpha, df_ab, df_e)),
        "p_a": float(stats.f.sf(f_a, df_a, df_e)),
        "p_b": float(stats.f.sf(f_b, df_b, df_e)),
        "p_ab": float(stats.f.sf(f_ab, df_ab, df_e)),
    }
    return out


def twoway_from_table(ssa: float, df_a: int, ssb: float, df_b: int,
                      ssab: float, df_ab: int, sse: float, df_e: int,
                      alpha: float = 0.05) -> dict[str, float]:
    """Two-way ANOVA from a summary table (SS and df given)."""
    msa, msb, msab, mse = ssa / df_a, ssb / df_b, ssab / df_ab, sse / df_e
    f_a, f_b, f_ab = msa / mse, msb / mse, msab / mse
    return {
        "ssa": float(ssa), "ssb": float(ssb), "ssab": float(ssab), "sse": float(sse),
        "sst": float(ssa + ssb + ssab + sse),
        "df_a": float(df_a), "df_b": float(df_b), "df_ab": float(df_ab),
        "df_e": float(df_e), "df_total": float(df_a + df_b + df_ab + df_e),
        "msa": float(msa), "msb": float(msb), "msab": float(msab), "mse": float(mse),
        "f_a": float(f_a), "f_b": float(f_b), "f_ab": float(f_ab),
        "f_crit_a": float(stats.f.ppf(1.0 - alpha, df_a, df_e)),
        "f_crit_b": float(stats.f.ppf(1.0 - alpha, df_b, df_e)),
        "f_crit_ab": float(stats.f.ppf(1.0 - alpha, df_ab, df_e)),
        "p_a": float(stats.f.sf(f_a, df_a, df_e)),
        "p_b": float(stats.f.sf(f_b, df_b, df_e)),
        "p_ab": float(stats.f.sf(f_ab, df_ab, df_e)),
    }


def twoway_from_cell_means(cell_means: list[list[float]], nrep: int, sse: float,
                           alpha: float = 0.05) -> dict[str, Any]:
    """Two-way ANOVA from cell means + SSE (for reading a ready-made table)."""
    r = len(cell_means)
    c = len(cell_means[0])
    row_means = [float(np.mean(row)) for row in cell_means]
    col_means = [float(np.mean([cell_means[i][j] for i in range(r)])) for j in range(c)]
    grand = float(np.mean([cell_means[i][j] for i in range(r) for j in range(c)]))
    ssa = c * nrep * sum((m - grand) ** 2 for m in row_means)
    ssb = r * nrep * sum((m - grand) ** 2 for m in col_means)
    ssab = nrep * sum(
        (cell_means[i][j] - row_means[i] - col_means[j] + grand) ** 2
        for i in range(r) for j in range(c)
    )
    df_a, df_b = r - 1, c - 1
    df_ab = (r - 1) * (c - 1)
    df_e = r * c * (nrep - 1)
    base = twoway_from_table(ssa, df_a, ssb, df_b, ssab, df_ab, sse, df_e, alpha)
    base.update({
        "r": float(r), "c": float(c), "nrep": float(nrep), "n": float(r * c * nrep),
        "grand": grand, "cell_means": cell_means,
        "row_means": row_means, "col_means": col_means,
    })
    return base


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): 2x2, n'=2. A=Metode, B=Media.
    # Sel: A1B1 4,6 (5); A1B2 8,10 (9); A2B1 6,8 (7); A2B2 10,12 (11)
    # Baris 7,9; kolom 6,10; grand 8. SSA=8, SSB=32, SSAB=0, SSE=8, SST=48
    # MSE=2; FA=4 (gagal), FB=16 (tolak), FAB=0 (gagal). Hasil: FB.
    # ------------------------------------------------------------------
    ex1 = twoway_from_raw([[[4, 6], [8, 10]], [[6, 8], [10, 12]]])
    assert abs(ex1["grand"] - 8.0) < 1e-9
    assert abs(ex1["ssa"] - 8.0) < 1e-9
    assert abs(ex1["ssb"] - 32.0) < 1e-9
    assert abs(ex1["ssab"] - 0.0) < 1e-9
    assert abs(ex1["sse"] - 8.0) < 1e-9
    assert abs(ex1["sst"] - 48.0) < 1e-9
    assert abs(ex1["f_a"] - 4.0) < 1e-9
    assert abs(ex1["f_b"] - 16.0) < 1e-9
    assert abs(ex1["f_ab"] - 0.0) < 1e-9
    assert ex1["f_a"] < ex1["f_crit_a"] and ex1["f_b"] > ex1["f_crit_b"] and ex1["f_ab"] < ex1["f_crit_ab"]
    results["ex-msp-11-04-001"] = f"{ex1['f_b']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Adaptasi): 2x3 aditif tanpa interaksi, n'=2.
    # A=Pupuk (Rendah,Tinggi), B=Varietas (V1,V2,V3). Rataan sel:
    # A1: 15,18,21 (baris 18); A2: 19,22,25 (baris 22); kolom 17,20,23; grand 20
    # Data = rataan sel +/-1. SSA=48, SSB=72, SSAB=0, SSE=12, SST=132
    # MSE=2; FA=24 (tolak), FB=18 (tolak), FAB=0 (gagal). Hasil: FA.
    # ------------------------------------------------------------------
    ex2_cells = [
        [[14, 16], [17, 19], [20, 22]],
        [[18, 20], [21, 23], [24, 26]],
    ]
    ex2 = twoway_from_raw(ex2_cells)
    assert abs(ex2["grand"] - 20.0) < 1e-9
    assert abs(ex2["ssa"] - 48.0) < 1e-9
    assert abs(ex2["ssb"] - 72.0) < 1e-9
    assert abs(ex2["ssab"] - 0.0) < 1e-9
    assert abs(ex2["sse"] - 12.0) < 1e-9
    assert abs(ex2["sst"] - 132.0) < 1e-9
    assert abs(ex2["f_a"] - 24.0) < 1e-9
    assert abs(ex2["f_b"] - 18.0) < 1e-9
    assert abs(ex2["f_ab"] - 0.0) < 1e-9
    assert ex2["f_a"] > ex2["f_crit_a"] and ex2["f_b"] > ex2["f_crit_b"] and ex2["f_ab"] < ex2["f_crit_ab"]
    results["ex-msp-11-04-002"] = f"{ex2['f_a']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, Adaptasi): membaca rataan sel + tabel jadi.
    # r=3, c=2, n'=3. Rataan sel: A1 8,12; A2 10,14; A3 12,17. SSE=36.
    # Baris 10,12,14.5; kolom 10, 43/3; grand 73/6. SSA=61, SSB=84.5, SSAB=1
    # MSE=3; FA=30.5/3, FB=84.5/3, FAB=0.5/3 (gagal). Hasil: FAB.
    # ------------------------------------------------------------------
    ex3 = twoway_from_cell_means([[8, 12], [10, 14], [12, 17]], nrep=3, sse=36.0)
    assert abs(ex3["grand"] - 73.0 / 6.0) < 1e-9
    assert abs(ex3["ssa"] - 61.0) < 1e-9
    assert abs(ex3["ssb"] - 84.5) < 1e-9
    assert abs(ex3["ssab"] - 1.0) < 1e-9
    assert abs(ex3["sst"] - 182.5) < 1e-9
    assert abs(ex3["f_ab"] - (0.5 / 3.0)) < 1e-9
    assert ex3["f_a"] > ex3["f_crit_a"] and ex3["f_b"] > ex3["f_crit_b"] and ex3["f_ab"] < ex3["f_crit_ab"]
    results["ex-msp-11-04-003"] = f"{ex3['f_ab']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Adaptasi): interaksi menyilang kuat, 2x3, n'=3.
    # A=Suhu (Rendah,Tinggi), B=Katalis (K1,K2,K3). Rataan sel:
    # A1: 10,14,18; A2: 18,14,10. Baris & kolom semua 14; grand 14.
    # Data = rataan-1, rataan, rataan+1. SSA=SSB=0, SSAB=192, SSE=12, SST=204
    # MSE=1; FA=FB=0, FAB=96 (tolak interaksi). Hasil: FAB.
    # ------------------------------------------------------------------
    ex4_cells = [
        [[9, 10, 11], [13, 14, 15], [17, 18, 19]],
        [[17, 18, 19], [13, 14, 15], [9, 10, 11]],
    ]
    ex4 = twoway_from_raw(ex4_cells)
    assert abs(ex4["grand"] - 14.0) < 1e-9
    assert abs(ex4["ssa"] - 0.0) < 1e-9
    assert abs(ex4["ssb"] - 0.0) < 1e-9
    assert abs(ex4["ssab"] - 192.0) < 1e-9
    assert abs(ex4["sse"] - 12.0) < 1e-9
    assert abs(ex4["sst"] - 204.0) < 1e-9
    assert abs(ex4["f_ab"] - 96.0) < 1e-9
    assert ex4["f_ab"] > ex4["f_crit_ab"]
    results["ex-msp-11-04-004"] = f"{ex4['f_ab']:.4f}"

    # ------------------------------------------------------------------
    # Latihan Bagian II (B-16, Adaptasi): kemasan x promo 2x2, n'=3
    # A=Kemasan (Lama, Baru), B=Promo (Tanpa, Dengan). Rataan sel:
    # A1: 20, 26 (baris 23); A2: 24, 38 (baris 31); kolom 22, 32; grand 27
    # Data = rataan sel -1, rataan sel, rataan sel +1.
    # SSA=192, SSB=300, SSAB=48, SSE=8, SST=548, MSE=1
    # FA=192, FB=300, FAB=48 (semua tolak). Hasil: FAB.
    # ------------------------------------------------------------------
    ex5_cells = [
        [[19, 20, 21], [25, 26, 27]],
        [[23, 24, 25], [37, 38, 39]],
    ]
    ex5 = twoway_from_raw(ex5_cells)
    assert abs(ex5["grand"] - 27.0) < 1e-9
    assert abs(ex5["ssa"] - 192.0) < 1e-9
    assert abs(ex5["ssb"] - 300.0) < 1e-9
    assert abs(ex5["ssab"] - 48.0) < 1e-9
    assert abs(ex5["sse"] - 8.0) < 1e-9
    assert abs(ex5["sst"] - 548.0) < 1e-9
    assert abs(ex5["f_a"] - 192.0) < 1e-9
    assert abs(ex5["f_b"] - 300.0) < 1e-9
    assert abs(ex5["f_ab"] - 48.0) < 1e-9
    assert ex5["f_a"] > ex5["f_crit_a"] and ex5["f_b"] > ex5["f_crit_b"] and ex5["f_ab"] > ex5["f_crit_ab"]
    results["ex-msp-11-04-006"] = f"{ex5['f_ab']:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 11.4 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-11-03-003 (isian): tabel SSA=90 df2, SSE=120 df12 -> FA=45/10=4.50
    q3 = twoway_from_table(90.0, 2, 0.0, 1, 0.0, 2, 120.0, 12)
    assert abs(q3["f_a"] - 4.5) < 1e-9
    results["msp-11-04-003"] = f"{q3['f_a']:.2f}"

    # msp-11-03-004 (pg): tabel SSAB=60 df2, SSE=90 df18 -> FAB=30/5=6.00 tolak
    q4 = twoway_from_table(0.0, 2, 0.0, 2, 60.0, 2, 90.0, 18)
    assert abs(q4["f_ab"] - 6.0) < 1e-9
    assert q4["f_ab"] > q4["f_crit_ab"]
    results["msp-11-04-004"] = f"{q4['f_ab']:.2f}"

    # msp-11-03-005 (isian): data mentah 2x2 n'=2 -> FA=4.00
    # Sel: A1B1 2,4 (3); A1B2 6,8 (7); A2B1 4,6 (5); A2B2 8,10 (9)
    # Baris 5,7; kolom 4,8; grand 6. SSA=8, SSE=8, MSE=2, MSA=8 -> FA=4
    q5 = twoway_from_raw([[[2, 4], [6, 8]], [[4, 6], [8, 10]]])
    assert abs(q5["ssa"] - 8.0) < 1e-9
    assert abs(q5["sse"] - 8.0) < 1e-9
    assert abs(q5["f_a"] - 4.0) < 1e-9
    results["msp-11-04-005"] = f"{q5['f_a']:.2f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": {"cells": [[[4, 6], [8, 10]], [[6, 8], [10, 12]]], **ex1},
            "ex2_sedang": {"cells": ex2_cells, **ex2},
            "ex3_tabel": {"cell_means_in": [[8, 12], [10, 14], [12, 17]], "sse_in": 36.0, **ex3},
            "ex4_ujian": {"cells": ex4_cells, **ex4},
            "latihan_bagian2": {"cells": ex5_cells, **ex5},
            "q3": q3,
            "q4": q4,
            "q5": {"cells": [[[2, 4], [6, 8]], [[4, 6], [8, 10]]], **q5},
        },
    }


def _fmt(v: float, nd: int = 3) -> str:
    return f"{v:.{nd}f}".replace(".", "{,}")


def _f_right_panel(ax, d1: int, d2: int, f_crit: float, f_hit: float,
                   paper: str, ink: str, crimson: str, hit_color: str,
                   x_max: float) -> None:
    x = np.linspace(0.01, x_max, 1200)
    y = stats.f.pdf(x, d1, d2)
    ax.set_facecolor(paper)
    ax.plot(x, y, color=ink, lw=2.0)
    mask = x >= f_crit
    ax.fill_between(x[mask], 0, y[mask], color=crimson, alpha=0.28)
    ycrit = float(stats.f.pdf(f_crit, d1, d2))
    ax.plot([f_crit, f_crit], [0, ycrit], color=crimson, lw=1.25, ls="--", zorder=3)
    yhit = float(stats.f.pdf(f_hit, d1, d2))
    ax.plot([f_hit, f_hit], [0, max(yhit, float(np.max(y)) * 0.18)], color=hit_color, lw=2.2, zorder=4)
    ax.scatter([f_hit], [0], color=hit_color, s=24, clip_on=False, zorder=5)
    ax.set_xlim(0, x_max)
    ax.set_ylim(0, float(np.max(y)) * 1.25)
    ax.set_yticks([])
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)


def render_charts(details: dict[str, Any]) -> None:
    root = Path(__file__).resolve().parents[3]
    out_dir = root / "content" / "statistika" / "aset-berbayar" / "msp"
    out_dir.mkdir(parents=True, exist_ok=True)

    paper = "#faf8f4"
    ink = "#1e293b"
    emerald = "#0f766e"
    crimson = "#be123c"
    blue = "#2563eb"
    amber = "#b45309"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    # ------------------------------------------------------------------
    # Chart 1: plot interaksi — sejajar (Contoh 2) vs menyilang (Contoh 4)
    # ------------------------------------------------------------------
    ex2 = details["ex2_sedang"]
    ex4 = details["ex4_ujian"]
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.16}, constrained_layout=True
    )
    xs = [1, 2, 3]
    for ax, det, title, labels in [
        (ax1, ex2, "Contoh 2: Garis Sejajar — Tanpa Interaksi\nEfek pupuk sama di semua varietas ($F_{AB}=0{,}0000$)",
         ("Pupuk Rendah", "Pupuk Tinggi")),
        (ax2, ex4, "Contoh 4: Garis Menyilang — Interaksi Kuat\nEfek suhu berbalik antar katalis ($F_{AB}=96{,}0000$)",
         ("Suhu Rendah", "Suhu Tinggi")),
    ]:
        ax.set_facecolor(paper)
        cm = det["cell_means"]
        ax.plot(xs, cm[0], color=emerald, lw=2.4, marker="o", ms=6, label=labels[0])
        ax.plot(xs, cm[1], color=crimson, lw=2.4, marker="s", ms=6, label=labels[1])
        for row, col in zip(cm, [emerald, crimson]):
            for x, y in zip(xs, row):
                ax.annotate(f"${_fmt(y, 1)}$", xy=(x, y), xytext=(x, y + 0.55),
                            ha="center", fontsize=7.8, fontweight="bold", color=col)
        ax.set_xticks(xs)
        ax.set_title(title, fontsize=9.2, fontweight="bold", color=ink, pad=8)
        ax.set_ylabel("Rataan sel", color=ink)
        ax.legend(fontsize=7.8, frameon=True, facecolor="white", edgecolor=ink, loc="best")
        for spine in ("top", "right"):
            ax.spines[spine].set_visible(False)
    ax1.set_xticklabels(["V1", "V2", "V3"], fontsize=8.6)
    ax1.set_xlabel("Faktor B: Varietas", color=ink, labelpad=4)
    ax1.set_ylim(12.5, 28.5)
    ax2.set_xticklabels(["K1", "K2", "K3"], fontsize=8.6)
    ax2.set_xlabel("Faktor B: Katalis", color=ink, labelpad=4)
    ax2.set_ylim(7.5, 21.5)
    fig.savefig(out_dir / "anova-dua-arah-interaksi-plot.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: kurva F interaksi — Contoh 4 (tolak) & Contoh 3 (gagal tolak)
    # ------------------------------------------------------------------
    ex3 = details["ex3_tabel"]
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )
    _f_right_panel(ax1, 2, 12, ex4["f_crit_ab"], ex4["f_ab"], paper, ink, crimson, emerald, x_max=110.0)
    ymax1 = float(np.max(stats.f.pdf(np.linspace(0.01, 110, 400), 2, 12)))
    ax1.annotate(
        f"$F_{{AB}} = {_fmt(ex4['f_ab'])}$\n(Tolak $H_{{0AB}}$!)",
        xy=(ex4["f_ab"], ymax1 * 0.18),
        xytext=(62.0, 0.62), ha="center", fontsize=8.0, fontweight="bold", color=emerald,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax1.text(28.0, 0.48, "Gagal Tolak $H_{0AB}$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax1.text(38.0, 0.10, "Tolak $H_{0AB}$ ($\\alpha=0{,}05$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax1.set_xticks([ex4["f_crit_ab"], 40.0, 80.0, ex4["f_ab"]])
    ax1.set_xticklabels([f"$F_U={_fmt(ex4['f_crit_ab'])}$", "$40$", "$80$", f"${_fmt(ex4['f_ab'])}$"], fontsize=7.8)
    ax1.set_title("Contoh 4: Interaksi (Ekor Kanan, $\\alpha=0{,}05$)\nTolak $H_{0AB}$ ($96{,}000 > 3{,}885$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $F_{AB}$ (db pembilang $2$, db penyebut $12$)", color=ink, labelpad=4)

    _f_right_panel(ax2, 2, 12, ex3["f_crit_ab"], ex3["f_ab"], paper, ink, crimson, blue, x_max=8.0)
    ax2.annotate(
        f"$F_{{AB}} = {_fmt(ex3['f_ab'])}$\n(di kiri $F_U$: gagal menolak)",
        xy=(ex3["f_ab"], float(stats.f.pdf(ex3["f_ab"], 2, 12)) + 0.01),
        xytext=(5.4, 0.62), ha="center", fontsize=7.9, fontweight="bold", color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(1.7, 0.42, "Gagal Tolak $H_{0AB}$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax2.text(5.6, 0.10, "Tolak $H_{0AB}$ ($\\alpha=0{,}05$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax2.set_xticks([1.0, ex3["f_crit_ab"], 6.0])
    ax2.set_xticklabels(["$1$", f"$F_U={_fmt(ex3['f_crit_ab'])}$", "$6$"], fontsize=7.8)
    ax2.text(ex3["f_ab"], -0.055, f"${_fmt(ex3['f_ab'])}$", ha="center", va="top", fontsize=8.0, color=blue, fontweight="bold")
    ax2.set_title("Contoh 3: Interaksi (Ekor Kanan, $\\alpha=0{,}05$)\nGagal Tolak $H_{0AB}$ ($0{,}167 < 3{,}885$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $F_{AB}$ (db pembilang $2$, db penyebut $12$)", color=ink, labelpad=4)

    fig.savefig(out_dir / "anova-dua-arah-kurva-f.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 11.4 two-way ANOVA and render charts.")
    parser.add_argument("--render-charts", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.details:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out["verify_map"]))
    if args.render_charts:
        render_charts(out["details"])
