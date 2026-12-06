"""Verification and editorial chart generation for MSP 11.1-11.2 — ANOVA satu arah."""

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


def anova_from_raw(groups: list[list[float]], alpha: float = 0.05) -> dict[str, float]:
    """One-way ANOVA from raw data. Checks SST = SSA + SSW internally."""
    c = len(groups)
    ns = [len(g) for g in groups]
    nt = sum(ns)
    means = [float(np.mean(g)) for g in groups]
    grand = sum(sum(g) for g in groups) / nt
    ssa = sum(n * (m - grand) ** 2 for n, m in zip(ns, means))
    ssw = sum(sum((x - m) ** 2 for x in g) for g, m in zip(groups, means))
    sst = sum(sum((x - grand) ** 2 for x in g) for g in groups)
    assert abs(sst - (ssa + ssw)) < 1e-9
    # Rumus hitung (setara dengan definisi): koreksi = (jumlah semua data)^2 / nT
    total = sum(sum(g) for g in groups)
    sum_sq = sum(sum(x * x for x in g) for g in groups)
    correction = total * total / nt
    sst_alt = sum_sq - correction
    ssa_alt = sum((sum(g) ** 2) / len(g) for g in groups) - correction
    assert abs(sst_alt - sst) < 1e-9
    assert abs(ssa_alt - ssa) < 1e-9
    df1 = c - 1
    df2 = nt - c
    msa = ssa / df1
    msw = ssw / df2
    f_hit = msa / msw
    f_crit = float(stats.f.ppf(1.0 - alpha, df1, df2))
    p_value = float(stats.f.sf(f_hit, df1, df2))
    out: dict[str, float] = {
        "c": float(c), "nt": float(nt), "grand": float(grand),
        "ssa": float(ssa), "ssw": float(ssw), "sst": float(sst),
        "sum_sq": float(sum_sq), "correction": float(correction),
        "sst_alt": float(sst_alt), "ssa_alt": float(ssa_alt),
        "df1": float(df1), "df2": float(df2), "df_total": float(nt - 1),
        "msa": float(msa), "msw": float(msw), "f_hit": float(f_hit),
        "f_crit": f_crit, "p_value": p_value,
    }
    for i, (n, m) in enumerate(zip(ns, means), start=1):
        out[f"n{i}"] = float(n)
        out[f"mean{i}"] = float(m)
    return out


def anova_from_table(ssa: float, df1: int, ssw: float, df2: int,
                     alpha: float = 0.05) -> dict[str, float]:
    """One-way ANOVA from a summary table (SS and df given)."""
    msa = ssa / df1
    msw = ssw / df2
    f_hit = msa / msw
    return {
        "ssa": float(ssa), "ssw": float(ssw), "sst": float(ssa + ssw),
        "df1": float(df1), "df2": float(df2), "df_total": float(df1 + df2),
        "msa": float(msa), "msw": float(msw), "f_hit": float(f_hit),
        "f_crit": float(stats.f.ppf(1.0 - alpha, df1, df2)),
        "p_value": float(stats.f.sf(f_hit, df1, df2)),
    }


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): tiga metode belajar, data kecil terpandu
    # A: 5,6,7 (mean 6); B: 8,9,10 (mean 9); C: 11,12,13 (mean 12)
    # Grand mean 9; SSA=54, SSW=6, SST=60; MSA=27, MSW=1; F=27, df(2,6)
    # Fcrit(0.05;2,6)~5.1433 -> tolak H0
    # ------------------------------------------------------------------
    ex1 = anova_from_raw([[5, 6, 7], [8, 9, 10], [11, 12, 13]])
    assert abs(ex1["ssa"] - 54.0) < 1e-9
    assert abs(ex1["ssw"] - 6.0) < 1e-9
    assert abs(ex1["sst"] - 60.0) < 1e-9
    assert abs(ex1["f_hit"] - 27.0) < 1e-9
    assert abs(ex1["f_crit"] - 5.143252849784718) < 1e-9
    assert ex1["f_hit"] > ex1["f_crit"]
    results["ex-msp-11-02-001"] = f"{ex1['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Sumber): tiga club golf, Chapter 11.pdf hlm. 23-28
    # Club1: 254,263,241,237,251 (mean 249.2); Club2: 234,218,235,227,216
    # (mean 226.0); Club3: 200,222,197,206,204 (mean 205.8); grand 227.0
    # SSA=4716.4, SSW=1119.6, SST=5836.0; MSA=2358.2, MSW=93.3
    # F=25.2755, df(2,12), Fcrit~3.8853 (sumber 3.89), p~4.99E-05 -> tolak H0
    # Ragam per kelompok (Excel hlm. 28): 108.2, 77.5, 94.2
    # ------------------------------------------------------------------
    club = [[254, 263, 241, 237, 251], [234, 218, 235, 227, 216], [200, 222, 197, 206, 204]]
    ex2 = anova_from_raw(club)
    assert abs(ex2["grand"] - 227.0) < 1e-9
    assert abs(ex2["ssa"] - 4716.4) < 1e-9
    assert abs(ex2["ssw"] - 1119.6) < 1e-9
    assert abs(ex2["sst"] - 5836.0) < 1e-9
    assert abs(ex2["msa"] - 2358.2) < 1e-9
    assert abs(ex2["msw"] - 93.3) < 1e-9
    assert abs(ex2["f_hit"] - 25.27545551982851) < 1e-9
    assert abs(ex2["f_crit"] - 3.8852938346523933) < 1e-9
    assert ex2["f_hit"] > ex2["f_crit"]
    club_vars = [float(np.var(g, ddof=1)) for g in club]
    assert abs(club_vars[0] - 108.2) < 1e-9
    assert abs(club_vars[1] - 77.5) < 1e-9
    assert abs(club_vars[2] - 94.2) < 1e-9
    results["ex-msp-11-02-002"] = f"{ex2['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, Adaptasi): membaca tabel ANOVA jadi (gaya Excel)
    # c=4, nT=20; SSA=180 (df 3), SSW=320 (df 16); MSA=60, MSW=20
    # F=3.00, Fcrit(0.05;3,16)~3.2389 -> gagal menolak H0
    # ------------------------------------------------------------------
    ex3 = anova_from_table(180.0, 3, 320.0, 16)
    assert abs(ex3["msa"] - 60.0) < 1e-9
    assert abs(ex3["msw"] - 20.0) < 1e-9
    assert abs(ex3["f_hit"] - 3.0) < 1e-9
    assert abs(ex3["f_crit"] - 3.238871517453585) < 1e-9
    assert ex3["f_hit"] < ex3["f_crit"]
    results["ex-msp-11-02-003"] = f"{ex3['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Adaptasi): data mentah n tak sama (grand mean tertimbang)
    # A n=4: 12,14,13,15 (mean 13.5); B n=5: 16,18,17,19,15 (mean 17.0);
    # C n=6: 20,22,21,19,23,21 (mean 21.0); nT=15, grand=265/15=17.6667
    # SSA=138.3333, SSW=25, SST=163.3333; MSA=69.1667, MSW=2.0833
    # F=33.20, df(2,12), Fcrit~3.8853 -> tolak H0 (tanpa klaim pasangan mana)
    # ------------------------------------------------------------------
    ex4 = anova_from_raw([[12, 14, 13, 15], [16, 18, 17, 19, 15], [20, 22, 21, 19, 23, 21]])
    assert abs(ex4["grand"] - 265.0 / 15.0) < 1e-9
    assert abs(ex4["ssa"] - 138.33333333333334) < 1e-9
    assert abs(ex4["ssw"] - 25.0) < 1e-9
    assert abs(ex4["f_hit"] - 33.2) < 1e-9
    assert ex4["f_hit"] > ex4["f_crit"]
    # Grand mean tak tertimbang (rata-rata dari tiga rataan) sebagai jebakan:
    unweighted = (13.5 + 17.0 + 21.0) / 3.0
    assert abs(unweighted - 17.166666666666668) < 1e-9
    results["ex-msp-11-02-004"] = f"{ex4['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Bagian II (latihan blueprint): tiga lini produksi, n = 4/lini
    # A 20,22,24,26; B 26,28,30,32; C 32,34,36,38 -> SSA=288, SSW=60, F=21.60
    # ------------------------------------------------------------------
    b2 = anova_from_raw([[20, 22, 24, 26], [26, 28, 30, 32], [32, 34, 36, 38]])
    assert abs(b2["ssa"] - 288.0) < 1e-9
    assert abs(b2["ssw"] - 60.0) < 1e-9
    assert abs(b2["f_hit"] - 21.6) < 1e-9
    assert abs(b2["f_crit"] - 4.25649472909375) < 1e-9
    assert b2["f_hit"] > b2["f_crit"]
    results["ex-msp-11-02-006"] = f"{b2['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 11.2 (auto-verifiable; ID digeser dari 11-01 pada B-14)
    # ------------------------------------------------------------------
    # msp-11-01-003 (isian): A 2,4,6; B 5,7,9; C 8,10,12
    # SSA=54, SSW=24, MSA=27, MSW=4 -> F=6.75
    q3 = anova_from_raw([[2, 4, 6], [5, 7, 9], [8, 10, 12]])
    assert abs(q3["f_hit"] - 6.75) < 1e-9
    results["msp-11-02-003"] = f"{q3['f_hit']:.2f}"

    # msp-11-01-004 (pg): tabel SSA=120 df2, SSW=180 df9
    # MSA=60, MSW=20 -> F=3.00; Fcrit(0.05;2,9)~4.2565 -> gagal menolak H0
    q4 = anova_from_table(120.0, 2, 180.0, 9)
    assert abs(q4["f_hit"] - 3.0) < 1e-9
    assert abs(q4["f_crit"] - 4.25649472909375) < 1e-9
    assert q4["f_hit"] < q4["f_crit"]
    results["msp-11-02-004"] = f"{q4['f_hit']:.2f}"

    # msp-11-01-005 (isian): n tak sama A 10,12,14; B 15,17,19,21; C 20,22
    # grand=150/9; SSA=110, SSW=30, MSA=55, MSW=5 -> F=11.00
    q5 = anova_from_raw([[10, 12, 14], [15, 17, 19, 21], [20, 22]])
    assert abs(q5["ssa"] - 110.0) < 1e-9
    assert abs(q5["ssw"] - 30.0) < 1e-9
    assert abs(q5["f_hit"] - 11.0) < 1e-9
    results["msp-11-02-005"] = f"{q5['f_hit']:.2f}"

    # Ilustrasi peluang galat keluarga uji t berulang (bukan kunci konten):
    fw3 = 1.0 - 0.95 ** 3
    fw6 = 1.0 - 0.95 ** 6
    assert abs(fw3 - 0.142625) < 1e-9
    assert abs(fw6 - 0.264908109375) < 1e-9

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": {"groups": [[5, 6, 7], [8, 9, 10], [11, 12, 13]], **ex1},
            "ex2_club": {
                "groups": club, "variances": club_vars,
                "source_f": 25.275, "source_fcrit": 3.89, "source_p": 4.99e-05,
                **ex2,
            },
            "ex3_tabel": {"c": 4.0, "nt": 20.0, **ex3},
            "ex4_ujian": {
                "groups": [[12, 14, 13, 15], [16, 18, 17, 19, 15], [20, 22, 21, 19, 23, 21]],
                "unweighted_grand": unweighted, **ex4,
            },
            "q3": {"groups": [[2, 4, 6], [5, 7, 9], [8, 10, 12]], **q3},
            "q4": {"c": 3.0, "nt": 12.0, **q4},
            "q5": {"groups": [[10, 12, 14], [15, 17, 19, 21], [20, 22]], **q5},
            "familywise": {"fw_3_tests": fw3, "fw_6_tests": fw6},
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
    # Chart 1: sebaran data Club per kelompok + rataan & grand mean
    # ------------------------------------------------------------------
    ex2 = details["ex2_club"]
    groups = ex2["groups"]
    means = [ex2["mean1"], ex2["mean2"], ex2["mean3"]]
    grand = ex2["grand"]
    labels = ["Club 1", "Club 2", "Club 3"]
    colors = [emerald, blue, amber]

    fig, ax = plt.subplots(figsize=(11.0, 4.35), facecolor=paper, constrained_layout=True)
    ax.set_facecolor(paper)
    rng = np.random.default_rng(11)
    for i, (g, m, col) in enumerate(zip(groups, means, colors)):
        xs = np.full(len(g), i + 1, dtype=float) + rng.uniform(-0.13, 0.13, size=len(g))
        ax.scatter(xs, g, s=52, color=col, edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([i + 0.72, i + 1.28], [m, m], color=col, lw=2.6, zorder=5)
        ax.annotate(f"$\\bar{{x}}_{i+1}={_fmt(m, 1)}$", xy=(i + 1, m), xytext=(i + 1, m + 9),
                    ha="center", fontsize=8.4, fontweight="bold", color=col)
    ax.axhline(grand, color=ink, lw=1.6, ls="--", zorder=3)
    ax.text(3.42, grand + 1.2, f"Grand mean $\\bar{{x}}={_fmt(grand, 1)}$",
            ha="right", va="bottom", fontsize=8.4, color=ink, fontweight="bold",
            bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": ink, "lw": 0.8})
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(labels, fontsize=9.2)
    ax.set_xlim(0.45, 3.55)
    ax.set_ylabel("Jarak pukulan (satuan sumber)", color=ink)
    ax.set_title("Contoh 2 (Sumber): Sebaran Jarak Tiga Club Golf\nRataan kelompok berjauhan terhadap grand mean $227{,}0$ — sinyal variasi antar kelompok besar",
                 fontsize=9.4, fontweight="bold", color=ink, pad=8)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.savefig(out_dir / "anova-satu-arah-sebaran-club.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: kurva F ekor kanan — Club (tolak) & tabel Contoh 3 (gagal tolak)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )
    _f_right_panel(ax1, 2, 12, ex2["f_crit"], ex2["f_hit"], paper, ink, crimson, emerald, x_max=30.0)
    ax1.annotate(
        f"$F_{{\\mathrm{{hit}}}} = {_fmt(ex2['f_hit'])}$\n(Tolak $H_0$!)",
        xy=(ex2["f_hit"], float(np.max(stats.f.pdf(np.linspace(0.01, 30, 400), 2, 12))) * 0.18),
        xytext=(19.0, 0.62), ha="center", fontsize=8.0, fontweight="bold", color=emerald,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax1.text(8.0, 0.48, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax1.text(10.5, 0.10, "Tolak $H_0$ ($\\alpha=0{,}05$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax1.set_xticks([ex2["f_crit"], 10.0, 20.0, ex2["f_hit"]])
    ax1.set_xticklabels([f"$F_U={_fmt(ex2['f_crit'])}$", "$10$", "$20$", f"${_fmt(ex2['f_hit'])}$"], fontsize=7.8)
    ax1.set_title("Contoh 2: Club Golf (Ekor Kanan, $\\alpha=0{,}05$)\nKeputusan: Tolak $H_0$ ($25{,}275 > 3{,}885$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $F$ (db pembilang $2$, db penyebut $12$)", color=ink, labelpad=4)

    ex3 = details["ex3_tabel"]
    _f_right_panel(ax2, 3, 16, ex3["f_crit"], ex3["f_hit"], paper, ink, crimson, blue, x_max=8.0)
    ax2.annotate(
        f"$F_{{\\mathrm{{hit}}}} = {_fmt(ex3['f_hit'])}$\n(di kiri $F_U$: gagal menolak)",
        xy=(ex3["f_hit"], float(stats.f.pdf(ex3["f_hit"], 3, 16)) + 0.01),
        xytext=(5.6, 0.62), ha="center", fontsize=7.9, fontweight="bold", color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(1.55, 0.42, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax2.text(5.4, 0.10, "Tolak $H_0$ ($\\alpha=0{,}05$)", ha="center", fontsize=7.6, color=crimson, fontweight="bold")
    ax2.set_xticks([1.0, ex3["f_crit"], 6.0])
    ax2.set_xticklabels(["$1$", f"$F_U={_fmt(ex3['f_crit'])}$", "$6$"], fontsize=7.8)
    ax2.text(ex3["f_hit"], -0.055, f"${_fmt(ex3['f_hit'])}$", ha="center", va="top", fontsize=8.0, color=blue, fontweight="bold")
    ax2.set_title("Contoh 3: Tabel ANOVA Jadi (Ekor Kanan, $\\alpha=0{,}05$)\nGagal Tolak $H_0$ ($3{,}000 < 3{,}239$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $F$ (db pembilang $3$, db penyebut $16$)", color=ink, labelpad=4)

    fig.savefig(out_dir / "anova-satu-arah-kurva-f.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 11.1-11.2 one-way ANOVA and render charts.")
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
