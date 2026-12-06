"""Verification and editorial chart generation for MSP 11.3 — Uji lanjut Tukey dan asumsi."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.stats import studentized_range


def anova_from_raw(groups: list[list[float]], alpha: float = 0.05) -> dict[str, float]:
    """One-way ANOVA from raw data (same definitions as 11_anova-satu-arah.py)."""
    c = len(groups)
    ns = [len(g) for g in groups]
    nt = sum(ns)
    means = [float(np.mean(g)) for g in groups]
    grand = sum(sum(g) for g in groups) / nt
    ssa = sum(n * (m - grand) ** 2 for n, m in zip(ns, means))
    ssw = sum(sum((x - m) ** 2 for x in g) for g, m in zip(groups, means))
    sst = sum(sum((x - grand) ** 2 for x in g) for g in groups)
    assert abs(sst - (ssa + ssw)) < 1e-9
    df1, df2 = c - 1, nt - c
    msa, msw = ssa / df1, ssw / df2
    f_hit = msa / msw
    out: dict[str, float] = {
        "c": float(c), "nt": float(nt), "grand": float(grand),
        "ssa": float(ssa), "ssw": float(ssw), "sst": float(sst),
        "df1": float(df1), "df2": float(df2), "df_total": float(nt - 1),
        "msa": float(msa), "msw": float(msw), "f_hit": float(f_hit),
        "f_crit": float(stats.f.ppf(1.0 - alpha, df1, df2)),
        "p_value": float(stats.f.sf(f_hit, df1, df2)),
    }
    for i, (n, m) in enumerate(zip(ns, means), start=1):
        out[f"n{i}"] = float(n)
        out[f"mean{i}"] = float(m)
    return out


def tukey_kramer(means: list[float], ns: list[int], msw: float,
                 df_error: int, alpha: float = 0.05,
                 q_table: float | None = None) -> dict[str, Any]:
    """Tukey-Kramer: CR = QU * sqrt(MSW/2 * (1/ni + 1/nj)) per pair.

    QU from scipy studentized_range (exact) and, if given, from the lecturer
    table (appendix E.9) for cross-checking rounding.
    """
    c = len(means)
    q_scipy = float(studentized_range.ppf(1.0 - alpha, c, df_error))
    pairs: list[dict[str, float]] = []
    for i, j in itertools.combinations(range(c), 2):
        diff = abs(means[i] - means[j])
        se_factor = float(np.sqrt(msw / 2.0 * (1.0 / ns[i] + 1.0 / ns[j])))
        cr = q_scipy * se_factor
        row: dict[str, float] = {
            "i": float(i + 1), "j": float(j + 1), "diff": float(diff),
            "se_factor": se_factor, "cr_scipy": float(cr),
            "sig_scipy": 1.0 if diff > cr else 0.0,
        }
        if q_table is not None:
            cr_t = q_table * se_factor
            row["cr_table"] = float(cr_t)
            row["sig_table"] = 1.0 if diff > cr_t else 0.0
        pairs.append(row)
    return {"q_scipy": q_scipy, "q_table": q_table, "pairs": pairs,
            "c": float(c), "df_error": float(df_error), "msw": float(msw)}


def levene_manual(groups: list[list[float]], center: str = "median",
                  alpha: float = 0.05) -> dict[str, Any]:
    """Levene test by hand: one-way ANOVA on |Xij - centre_j|.

    Source (Chapter 11.pdf hlm. 34, Chapter11.ppt slide 41, JUNA lembar-01)
    uses the group MEDIAN (Brown-Forsythe form). centre='mean' is kept only
    as an explicit bridge comparison. Cross-checked against scipy.stats.levene.
    """
    if center == "median":
        centres = [float(np.median(g)) for g in groups]
    elif center == "mean":
        centres = [float(np.mean(g)) for g in groups]
    else:
        raise ValueError(center)
    z = [[abs(x - cen) for x in g] for g, cen in zip(groups, centres)]
    aov = anova_from_raw(z, alpha=alpha)
    sp = stats.levene(*groups, center=center)
    assert abs(aov["f_hit"] - float(sp.statistic)) < 1e-9
    assert abs(aov["p_value"] - float(sp.pvalue)) < 1e-9
    return {"centres": centres, "z": z, "center": center,
            "scipy_f": float(sp.statistic), "scipy_p": float(sp.pvalue), **aov}


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): critical range terpandu, data 11.1 Contoh 1
    # A 5,6,7 (mean 6); B 8,9,10 (mean 9); C 11,12,13 (mean 12); n=3, MSW=1
    # ANOVA F=27.00 tolak H0 -> Tukey: q(0.05;3,6)=4.3392 (tabel 4.34)
    # CR = q*sqrt(1/3) = 2.5052; selisih 3, 6, 3 -> semua pasangan signifikan
    # ------------------------------------------------------------------
    g1 = [[5, 6, 7], [8, 9, 10], [11, 12, 13]]
    a1 = anova_from_raw(g1)
    assert abs(a1["f_hit"] - 27.0) < 1e-9 and a1["f_hit"] > a1["f_crit"]
    t1 = tukey_kramer([a1["mean1"], a1["mean2"], a1["mean3"]], [3, 3, 3],
                      a1["msw"], 6, q_table=4.34)
    assert abs(t1["q_scipy"] - 4.3391954765202785) < 1e-9
    assert abs(t1["pairs"][0]["cr_scipy"] - 2.505235676435389) < 1e-9
    assert all(p["sig_scipy"] == 1.0 and p["sig_table"] == 1.0 for p in t1["pairs"])
    results["ex-msp-11-03-001"] = f"{t1['pairs'][0]['cr_scipy']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Sumber): Tukey-Kramer tiga club golf
    # Chapter 11.pdf hlm. 29-32 + JUNA lembar-01 baris 42-59
    # means 249.2/226.0/205.8, MSW=93.3, n=5, df error 12
    # q tabel 5% = 3.77 -> CR sumber 16.285; q scipy 3.7729 -> CR 16.2980
    # selisih 23.2 / 43.4 / 20.2 -> semua signifikan pada 5%
    # cek 1%: q tabel 5.05 -> CR 21.8146; q scipy 5.0459 -> CR 21.7970
    #   pasangan Club2-Club3 (20.2) TIDAK signifikan pada 1%
    # ------------------------------------------------------------------
    club = [[254, 263, 241, 237, 251], [234, 218, 235, 227, 216], [200, 222, 197, 206, 204]]
    a2 = anova_from_raw(club)
    assert abs(a2["msw"] - 93.3) < 1e-9 and abs(a2["f_hit"] - 25.27545551982851) < 1e-9
    t2 = tukey_kramer([249.2, 226.0, 205.8], [5, 5, 5], 93.3, 12, q_table=3.77)
    assert abs(t2["q_scipy"] - 3.772928965726967) < 1e-9
    assert abs(t2["pairs"][0]["cr_scipy"] - 16.298004) < 1e-5
    assert abs(t2["pairs"][0]["cr_table"] - 16.285352744107204) < 1e-9
    assert [round(p["diff"], 1) for p in t2["pairs"]] == [23.2, 43.4, 20.2]
    assert all(p["sig_scipy"] == 1.0 and p["sig_table"] == 1.0 for p in t2["pairs"])
    t2_01 = tukey_kramer([249.2, 226.0, 205.8], [5, 5, 5], 93.3, 12,
                         alpha=0.01, q_table=5.05)
    assert abs(t2_01["q_scipy"] - 5.045935) < 1e-5
    assert abs(t2_01["pairs"][0]["cr_table"] - 21.814597177119726) < 1e-9
    assert t2_01["pairs"][0]["sig_scipy"] == 1.0 and t2_01["pairs"][1]["sig_scipy"] == 1.0
    assert t2_01["pairs"][2]["sig_scipy"] == 0.0 and t2_01["pairs"][2]["sig_table"] == 0.0
    results["ex-msp-11-03-002"] = f"{t2['pairs'][0]['cr_scipy']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, Sumber/JUNA): Levene (median) pada data club
    # median 251/227/204; z means 7.8/7.0/6.2; grand z 7.0
    # SSA*=6.4, SSW*=415.6, MSA*=3.2, MSW*=34.6333, F=0.0924, p=0.9124
    # Fcrit(0.05;2,12)=3.8853 -> gagal menolak H0 ragam sama
    # Jembatan pusat rataan (bukan cara sumber): F=0.1246, keputusan sama
    # ------------------------------------------------------------------
    l3 = levene_manual(club, center="median")
    assert l3["centres"] == [251.0, 227.0, 204.0]
    assert abs(l3["ssa"] - 6.4) < 1e-9 and abs(l3["ssw"] - 415.6) < 1e-9
    assert abs(l3["f_hit"] - 0.09239653512993258) < 1e-9
    assert abs(l3["p_value"] - 0.9123858211461706) < 1e-9
    assert l3["f_hit"] < l3["f_crit"]
    l3_mean = levene_manual(club, center="mean")
    assert abs(l3_mean["f_hit"] - 0.12459654695424982) < 1e-9
    assert l3_mean["f_hit"] < l3_mean["f_crit"]
    results["ex-msp-11-03-003"] = f"{l3['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Adaptasi): alur ANOVA -> Tukey-Kramer -> Levene, n tak sama
    # Data 11.1 Contoh 4: A n=4 mean 13.5; B n=5 mean 17.0; C n=6 mean 21.0
    # ANOVA F=33.20 tolak H0; MSW=2.0833, df error 12, q=3.7729
    # CR per pasangan BERBEDA: A-B 2.5831, A-C 2.4856, B-C 2.3317
    # selisih 3.5 / 7.5 / 4.0 -> semua signifikan pada 5%
    # Levene median: F=0.1026, p=0.9033 -> gagal menolak H0 ragam sama
    # Hasil terkunci = CR pasangan A-B (terbesar, titik Kramer n tak sama)
    # ------------------------------------------------------------------
    g4 = [[12, 14, 13, 15], [16, 18, 17, 19, 15], [20, 22, 21, 19, 23, 21]]
    a4 = anova_from_raw(g4)
    assert abs(a4["f_hit"] - 33.2) < 1e-9 and a4["f_hit"] > a4["f_crit"]
    t4 = tukey_kramer([13.5, 17.0, 21.0], [4, 5, 6], a4["msw"], 12, q_table=3.77)
    assert abs(t4["pairs"][0]["cr_scipy"] - 2.583148) < 1e-5
    assert abs(t4["pairs"][1]["cr_scipy"] - 2.485635) < 1e-5
    assert abs(t4["pairs"][2]["cr_scipy"] - 2.331733) < 1e-5
    assert all(p["sig_scipy"] == 1.0 for p in t4["pairs"])
    l4 = levene_manual(g4, center="median")
    assert abs(l4["f_hit"] - 0.10256410256410252) < 1e-9
    assert l4["f_hit"] < l4["f_crit"]
    results["ex-msp-11-03-004"] = f"{t4['pairs'][0]['cr_scipy']:.4f}"

    # ------------------------------------------------------------------
    # Latihan Bagian II (B-16, Adaptasi): tiga mesin pengisi, n=4 sama
    # A 496,500,504,500 (500); B 502,506,510,506 (506); C 508,512,516,512 (512)
    # SSA=288, SSW=96, MSW=10.6667, F=13.5 tolak H0; q(0.05;3,9)=3.9485
    # CR=6.4479; selisih 6/12/6 -> hanya pasangan A-C signifikan. Hasil: CR.
    # ------------------------------------------------------------------
    g5 = [[496, 500, 504, 500], [502, 506, 510, 506], [508, 512, 516, 512]]
    a5 = anova_from_raw(g5)
    assert abs(a5["ssa"] - 288.0) < 1e-9 and abs(a5["ssw"] - 96.0) < 1e-9
    assert abs(a5["f_hit"] - 13.5) < 1e-9 and a5["f_hit"] > a5["f_crit"]
    t5 = tukey_kramer([500.0, 506.0, 512.0], [4, 4, 4], a5["msw"], 9)
    assert abs(t5["q_scipy"] - 3.948492203457504) < 1e-9
    assert abs(t5["pairs"][0]["cr_scipy"] - 6.44786076788567) < 1e-9
    assert [p["sig_scipy"] for p in t5["pairs"]] == [0.0, 1.0, 0.0]
    results["ex-msp-11-03-006"] = f"{t5['pairs'][0]['cr_scipy']:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 11.3 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-11-02-003 (isian): CR dengan QU tabel diberikan di soal
    # MSW=20, n=5 sama, QU=3.77 -> CR = 3.77*sqrt(20/5) = 7.54
    q3_cr = 3.77 * float(np.sqrt(20.0 / 5.0))
    assert abs(q3_cr - 7.54) < 1e-9
    results["msp-11-03-003"] = f"{q3_cr:.2f}"

    # msp-11-02-004 (pg): CR club-style dengan QU tabel diberikan di soal
    # MSW=93.3, n=5, QU=3.77 -> CR=16.2853 -> 16.29; selisih 20.2 -> signifikan
    q4_cr = 3.77 * float(np.sqrt(93.3 / 5.0))
    assert abs(q4_cr - 16.285352744107204) < 1e-9
    assert 20.2 > q4_cr
    results["msp-11-03-004"] = f"{q4_cr:.2f}"

    # msp-11-02-005 (isian): Levene median data kecil
    # A 1,2,3 (median 2); B 1,2,9 (median 2); C 4,5,6 (median 5)
    # z: A 1,0,1; B 1,0,7; C 1,0,1 -> F=0.80, p=0.4921
    q5 = levene_manual([[1, 2, 3], [1, 2, 9], [4, 5, 6]], center="median")
    assert abs(q5["f_hit"] - 0.8) < 1e-9
    results["msp-11-03-005"] = f"{q5['f_hit']:.2f}"

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": {"groups": g1, "anova": a1, "tukey": t1},
            "ex2_club_tukey": {"groups": club, "anova": a2, "tukey05": t2,
                               "tukey01": t2_01,
                               "source": {"q05": 3.77, "cr05": 16.285,
                                          "q01": 5.05, "cr01": 21.814597177119726}},
            "ex3_club_levene": {"groups": club, "levene_median": l3,
                                "levene_mean_bridge": l3_mean},
            "ex4_ujian": {"groups": g4, "anova": a4, "tukey": t4, "levene": l4},
            "latihan_bagian2": {"groups": g5, "anova": a5, "tukey": t5},
            "q3": {"cr": q3_cr},
            "q4": {"cr": q4_cr},
            "q5": {"levene": q5},
        },
    }


def _fmt(v: float, nd: int = 3) -> str:
    return f"{v:.{nd}f}".replace(".", "{,}")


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
    grey = "#64748b"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    # ------------------------------------------------------------------
    # Chart 1: selisih pasangan Club vs critical range (5% dan 1%)
    # ------------------------------------------------------------------
    ex2 = details["ex2_club_tukey"]
    pairs = ex2["tukey05"]["pairs"]
    cr05 = pairs[0]["cr_scipy"]
    cr01 = ex2["tukey01"]["pairs"][0]["cr_scipy"]
    labels = ["Club 1 – Club 2", "Club 1 – Club 3", "Club 2 – Club 3"]
    diffs = [p["diff"] for p in pairs]
    colors = [emerald, emerald, amber]

    fig, ax = plt.subplots(figsize=(11.0, 4.35), facecolor=paper, constrained_layout=True)
    ax.set_facecolor(paper)
    xs = np.arange(1, 4)
    ax.bar(xs, diffs, width=0.52, color=colors, edgecolor="white", linewidth=1.0, zorder=3)
    for x, d in zip(xs, diffs):
        ax.annotate(f"${_fmt(d, 1)}$", xy=(x, d), xytext=(x, d + 1.4),
                    ha="center", fontsize=9.0, fontweight="bold", color=ink)
    ax.axhline(cr05, color=crimson, lw=2.0, ls="-", zorder=4)
    ax.axhline(cr01, color=grey, lw=1.6, ls="--", zorder=4)
    ax.text(3.62, cr05 + 0.6, f"Critical range 5%: ${_fmt(cr05)}$\n(sumber tabel: $16{{,}}285$)",
            ha="right", va="bottom", fontsize=8.0, color=crimson, fontweight="bold",
            bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": crimson, "lw": 0.8})
    ax.text(3.62, cr01 + 0.6, f"Critical range 1%: ${_fmt(cr01)}$",
            ha="right", va="bottom", fontsize=8.0, color=grey, fontweight="bold",
            bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": grey, "lw": 0.8})
    ax.annotate("Semua pasangan signifikan pada 5%\n(Club 2–3 tidak signifikan pada 1%)",
                xy=(3, diffs[2]), xytext=(1.55, 38.5), ha="center", fontsize=8.2,
                fontweight="bold", color=emerald,
                bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
                arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2,
                            "connectionstyle": "arc3,rad=0.12"})
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=9.2)
    ax.set_xlim(0.35, 3.65)
    ax.set_ylim(0, 50)
    ax.set_ylabel("Selisih absolut rataan sampel", color=ink)
    ax.set_title("Contoh 2 (Sumber): Tukey–Kramer Tiga Club Golf\nBatang di atas garis critical range berarti pasangan itu berbeda signifikan",
                 fontsize=9.4, fontweight="bold", color=ink, pad=8)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.savefig(out_dir / "tukey-kramer-selisih-club.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: simpangan absolut Levene (median) per club + rataan z
    # ------------------------------------------------------------------
    ex3 = details["ex3_club_levene"]["levene_median"]
    zgroups = ex3["z"]
    zmeans = [ex3["mean1"], ex3["mean2"], ex3["mean3"]]
    zgrand = ex3["grand"]
    labels3 = ["Club 1\n(median $251$)", "Club 2\n(median $227$)", "Club 3\n(median $204$)"]
    colors3 = [emerald, blue, amber]

    fig, ax = plt.subplots(figsize=(11.0, 4.35), facecolor=paper, constrained_layout=True)
    ax.set_facecolor(paper)
    rng = np.random.default_rng(11)
    for i, (g, m, col) in enumerate(zip(zgroups, zmeans, colors3)):
        xs3 = np.full(len(g), i + 1, dtype=float) + rng.uniform(-0.13, 0.13, size=len(g))
        ax.scatter(xs3, g, s=56, color=col, edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([i + 0.72, i + 1.28], [m, m], color=col, lw=2.6, zorder=5)
        ax.annotate(f"$\\bar{{z}}_{i+1}={_fmt(m, 1)}$", xy=(i + 1, m), xytext=(i + 1, m + 1.6),
                    ha="center", fontsize=8.4, fontweight="bold", color=col)
    ax.axhline(zgrand, color=ink, lw=1.6, ls="--", zorder=3)
    ax.text(0.52, zgrand - 1.9, f"Grand mean $z$: ${_fmt(zgrand, 1)}$",
            ha="left", va="top", fontsize=8.4, color=ink, fontweight="bold",
            bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": ink, "lw": 0.8})
    ax.annotate(f"$F_{{\\mathrm{{Levene}}}} = {_fmt(ex3['f_hit'], 4)}$  (gagal menolak $H_0$ ragam sama)",
                xy=(2, zmeans[1]), xytext=(2.0, 15.8), ha="center", fontsize=8.4,
                fontweight="bold", color=emerald,
                bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
                arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2,
                            "connectionstyle": "arc3,rad=0.12"})
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(labels3, fontsize=9.0)
    ax.set_xlim(0.45, 3.55)
    ax.set_ylim(-0.8, 19.5)
    ax.set_ylabel("Simpangan absolut $|X_{ij} - \\mathrm{median}_j|$", color=ink)
    ax.set_title("Contoh 3 (Sumber/JUNA): Uji Levene Berbasis Median pada Data Club\nRataan simpangan absolut ketiga club berdekatan — belum ada bukti ragam berbeda",
                 fontsize=9.4, fontweight="bold", color=ink, pad=8)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.savefig(out_dir / "levene-club-simpangan-absolut.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 11.3 Tukey-Kramer & Levene and render charts.")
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
