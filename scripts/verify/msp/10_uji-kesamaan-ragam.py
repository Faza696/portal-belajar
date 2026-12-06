"""Verification and editorial chart generation for MSP 10.5 — Uji kesamaan ragam (uji F)."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def f_two_sided(n1: int, s1: float, n2: int, s2: float, alpha: float = 0.05) -> dict[str, float]:
    """F = s1^2/s2^2 with FIXED labels (population 1 numerator, population 2 denominator)."""
    v1 = n1 - 1
    v2 = n2 - 1
    s1_sq = s1 ** 2
    s2_sq = s2 ** 2
    f_hit = s1_sq / s2_sq
    fu = float(stats.f.ppf(1.0 - alpha / 2.0, v1, v2))
    fl = float(stats.f.ppf(alpha / 2.0, v1, v2))
    fu_star = float(stats.f.ppf(1.0 - alpha / 2.0, v2, v1))  # swapped df
    cdf = float(stats.f.cdf(f_hit, v1, v2))
    sf = float(stats.f.sf(f_hit, v1, v2))
    p_two = float(2.0 * min(cdf, sf))
    return {
        "v1": float(v1), "v2": float(v2), "s1_sq": s1_sq, "s2_sq": s2_sq,
        "f_hit": f_hit, "fu": fu, "fl": fl, "fu_star": fu_star,
        "fl_reciprocal": 1.0 / fu_star, "cdf": cdf, "sf": sf, "p_two": p_two,
    }


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah, Adaptasi): dua lini pengisian, uji dua sisi
    # Pop 1: n1=11, s1=2.00 (s1^2=4); Pop 2: n2=11, s2=1.00 (s2^2=1)
    # F = 4.00, df (10,10), FU~3.7168, FL~0.2690 -> tolak H0 (ekor atas)
    # ------------------------------------------------------------------
    ex1 = f_two_sided(11, 2.00, 11, 1.00)
    assert abs(ex1["f_hit"] - 4.0) < 1e-12
    assert abs(ex1["fu"] - 3.7167918645973654) < 1e-9
    assert abs(ex1["fl"] - 0.26904923289491983) < 1e-9
    assert abs(ex1["fl"] - ex1["fl_reciprocal"]) < 1e-9
    assert ex1["f_hit"] > ex1["fu"]
    results["ex-msp-10-05-001"] = f"{ex1['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang, Sumber): NYSE vs NASDAQ dividend yields
    # Chapter 10.pdf hlm. 49-51. NYSE n1=21, mean 3.27, s1=1.30;
    # NASDAQ n2=25, mean 2.53, s2=1.16. Dua sisi alpha=0.05.
    # Sumber: FU=2.33, FL=0.41, F=1.256, gagal tolak H0.
    # ------------------------------------------------------------------
    ex2 = f_two_sided(21, 1.30, 25, 1.16)
    assert abs(ex2["s1_sq"] - 1.69) < 1e-9
    assert abs(ex2["s2_sq"] - 1.3456) < 1e-9
    assert abs(ex2["f_hit"] - 1.255945303210464) < 1e-9
    assert abs(ex2["fu"] - 2.327271444608616) < 1e-9
    assert abs(ex2["fl"] - 0.41535801939856615) < 1e-9
    assert ex2["fl"] < ex2["f_hit"] < ex2["fu"]
    # Konvensi ragam lebih besar di atas (Pengujian Hipotesis.pptx slide 21):
    # F yang sama (NYSE lebih besar), batas ekor atas alpha=0.05 df (20,24)
    ex2_fu_alpha = float(stats.f.ppf(0.95, 20, 24))
    assert abs(ex2_fu_alpha - 2.0266639715539485) < 1e-9
    assert ex2["f_hit"] < ex2_fu_alpha
    results["ex-msp-10-05-002"] = f"{ex2['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang, Adaptasi): mesin baru vs lama, ekor kiri
    # Pop 1 mesin baru: n1=21, s1=1.20 (1.44); Pop 2 mesin lama: n2=21, s2=2.00 (4.00)
    # H1: sigma1^2 < sigma2^2, alpha=0.05. F=0.36, FL(0.05;20,20)~0.4708 -> tolak H0
    # ------------------------------------------------------------------
    ex3_v1, ex3_v2 = 20, 20
    ex3_f = (1.20 ** 2) / (2.00 ** 2)
    ex3_fl = float(stats.f.ppf(0.05, ex3_v1, ex3_v2))
    ex3_p = float(stats.f.cdf(ex3_f, ex3_v1, ex3_v2))
    assert abs(ex3_f - 0.36) < 1e-12
    assert abs(ex3_fl - 0.47077539057301776) < 1e-9
    assert ex3_f < ex3_fl
    results["ex-msp-10-05-003"] = f"{ex3_f:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian, Adaptasi): uji F lalu implikasi pooled t (10.2)
    # Pop 1: n1=20, xbar1=108, s1=12 (144); Pop 2: n2=20, xbar2=100, s2=10 (100)
    # F=1.44 gagal tolak kesamaan ragam -> pooled t: t~2.2904 tolak H0 rataan.
    # Welch memberi SE/t sama (n1=n2), df_eff~36.80, keputusan sama.
    # ------------------------------------------------------------------
    ex4 = f_two_sided(20, 12.0, 20, 10.0)
    assert abs(ex4["f_hit"] - 1.44) < 1e-12
    assert ex4["fl"] < ex4["f_hit"] < ex4["fu"]
    sp2 = (19 * 144.0 + 19 * 100.0) / 38.0
    sp = math.sqrt(sp2)
    se_pooled = sp * math.sqrt(1.0 / 20 + 1.0 / 20)
    t_pooled = (108.0 - 100.0) / se_pooled
    tcrit38 = float(stats.t.ppf(0.975, 38))
    p_t = float(2.0 * stats.t.sf(abs(t_pooled), 38))
    assert abs(sp2 - 122.0) < 1e-12
    assert abs(t_pooled - 2.290393337255473) < 1e-9
    assert t_pooled > tcrit38
    se_welch = math.sqrt(144.0 / 20 + 100.0 / 20)
    t_welch = 8.0 / se_welch
    df_eff = (144.0 / 20 + 100.0 / 20) ** 2 / ((144.0 / 20) ** 2 / 19 + (100.0 / 20) ** 2 / 19)
    tcrit_welch = float(stats.t.ppf(0.975, math.floor(df_eff)))
    assert abs(se_welch - se_pooled) < 1e-9
    results["ex-msp-10-05-004"] = f"{ex4['f_hit']:.4f}"

    # ------------------------------------------------------------------
    # Bagian II (latihan blueprint): dua mesin pengemas
    # n1 = 13, s1^2 = 4.0; n2 = 11, s2^2 = 1.0 -> F = 4.0, db (12, 10), dua sisi
    # ------------------------------------------------------------------
    b2_f = 4.0 / 1.0
    b2_fu = float(stats.f.ppf(0.975, 12, 10))  # 3.62094548
    b2_fl = 1.0 / float(stats.f.ppf(0.975, 10, 12))  # 0.29642339
    b2_pval = float(2.0 * min(stats.f.sf(b2_f, 12, 10), stats.f.cdf(b2_f, 12, 10)))
    assert abs(b2_f - 4.0) < 1e-12 and b2_f > b2_fu
    assert abs(b2_pval - 0.03565144272322838) < 1e-9
    results["ex-msp-10-05-006"] = f"{b2_f:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 10.5 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-10-05-003 (isian): s1=1.80, s2=1.20 -> F = 3.24/1.44 = 2.25
    q3_f = (1.80 ** 2) / (1.20 ** 2)
    assert abs(q3_f - 2.25) < 1e-9
    results["msp-10-05-003"] = f"{q3_f:.2f}"

    # msp-10-05-004 (pg): n1=n2=21, s1=3.00, s2=1.50 -> F=4.00, df(20,20)
    # dua sisi alpha=0.05: FU~2.4645, FL~0.4058 -> tolak H0
    q4 = f_two_sided(21, 3.00, 21, 1.50)
    assert abs(q4["f_hit"] - 4.0) < 1e-12
    assert q4["f_hit"] > q4["fu"]
    results["msp-10-05-004"] = f"{q4['f_hit']:.2f}"

    # msp-10-05-005 (isian): FL dua sisi alpha=0.05, df (20,24) = 0.4154
    q5_fl = float(stats.f.ppf(0.025, 20, 24))
    q5_fu_star = float(stats.f.ppf(0.975, 24, 20))
    assert abs(q5_fl - 0.41535801939856615) < 1e-9
    assert abs(q5_fl - 1.0 / q5_fu_star) < 1e-9
    results["msp-10-05-005"] = f"{q5_fl:.4f}"

    # Konsistensi dengan rujukan F di MDX 10.2 (bukan kunci konten 10.5)
    ref_11_14 = float(stats.f.ppf(0.975, 11, 14))
    ref_9_9 = float(stats.f.ppf(0.975, 9, 9))
    assert abs(ref_11_14 - 3.094589790898802) < 1e-9
    assert abs(ref_9_9 - 4.025994158282978) < 1e-9

    return {
        "verify_map": results,
        "details": {
            "ex1_mudah": {"n1": 11, "s1": 2.00, "n2": 11, "s2": 1.00, **ex1},
            "ex2_nyse_nasdaq": {
                "n1": 21, "mean1": 3.27, "s1": 1.30,
                "n2": 25, "mean2": 2.53, "s2": 1.16,
                **ex2, "fu_alpha_005": ex2_fu_alpha,
                "source_fu": 2.33, "source_fl": 0.41, "source_f": 1.256,
            },
            "ex3_ekor_kiri": {
                "n1": 21, "s1": 1.20, "n2": 21, "s2": 2.00,
                "s1_sq": 1.44, "s2_sq": 4.00, "f_hit": ex3_f,
                "v1": float(ex3_v1), "v2": float(ex3_v2),
                "fl_alpha": ex3_fl, "p_lower": ex3_p,
            },
            "ex4_ujian": {
                "n1": 20, "mean1": 108.0, "s1": 12.0,
                "n2": 20, "mean2": 100.0, "s2": 10.0,
                **ex4, "sp2": sp2, "sp": sp, "se_pooled": se_pooled,
                "t_pooled": t_pooled, "tcrit38": tcrit38, "p_t_two": p_t,
                "se_welch": se_welch, "t_welch": t_welch,
                "df_eff": df_eff, "tcrit_welch": tcrit_welch,
            },
            "q3": {"s1": 1.80, "s2": 1.20, "f_hit": q3_f},
            "q4": {"n1": 21, "s1": 3.00, "n2": 21, "s2": 1.50, **q4},
            "q5": {"v1": 20.0, "v2": 24.0, "fl": q5_fl, "fu_star": q5_fu_star},
            "ref_10_2": {"f_025_11_14": ref_11_14, "f_025_9_9": ref_9_9},
        },
    }


def _f_panel(ax, d1: int, d2: int, fl: float | None, fu: float | None,
             f_hit: float, paper: str, ink: str, crimson: str, hit_color: str,
             x_max: float = 6.0) -> None:
    x = np.linspace(0.01, x_max, 900)
    y = stats.f.pdf(x, d1, d2)
    ax.set_facecolor(paper)
    ax.plot(x, y, color=ink, lw=2.0)
    if fl is not None:
        ax.fill_between(x[x <= fl], 0, y[x <= fl], color=crimson, alpha=0.28)
        yfl = float(stats.f.pdf(fl, d1, d2))
        ax.plot([fl, fl], [0, yfl], color=crimson, lw=1.25, ls="--", zorder=3)
    if fu is not None:
        ax.fill_between(x[x >= fu], 0, y[x >= fu], color=crimson, alpha=0.28)
        yfu = float(stats.f.pdf(fu, d1, d2))
        ax.plot([fu, fu], [0, yfu], color=crimson, lw=1.25, ls="--", zorder=3)
    yh = float(stats.f.pdf(f_hit, d1, d2))
    ax.plot([f_hit, f_hit], [0, yh], color=hit_color, lw=2.2, zorder=4)
    ax.scatter([f_hit], [0], color=hit_color, s=24, clip_on=False, zorder=5)
    ax.set_xlim(0, x_max)
    ax.set_ylim(0, float(np.max(y)) * 1.22)
    ax.set_yticks([])
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)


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

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    # ------------------------------------------------------------------
    # Chart 1: Contoh 1 (mudah, tolak) & Contoh 2 (NYSE/NASDAQ, gagal tolak)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.14}, constrained_layout=True
    )
    ex1 = details["ex1_mudah"]
    _f_panel(ax1, 10, 10, ex1["fl"], ex1["fu"], ex1["f_hit"], paper, ink, crimson, emerald)
    ax1.annotate(
        f"$F_{{\\mathrm{{hit}}}} = {_fmt(ex1['f_hit'])}$\n(Tolak $H_0$!)",
        xy=(ex1["f_hit"], float(stats.f.pdf(ex1["f_hit"], 10, 10)) + 0.01),
        xytext=(4.55, 0.52), ha="center", fontsize=8.0, fontweight="bold", color=emerald,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax1.text(1.55, 0.30, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax1.text(0.14, 0.16, "Tolak $H_0$\n($\\alpha/2$)", ha="center", fontsize=7.2, color=crimson, fontweight="bold")
    ax1.text(5.25, 0.10, "Tolak $H_0$\n($\\alpha/2$)", ha="center", fontsize=7.4, color=crimson, fontweight="bold")
    ax1.set_xticks([ex1["fl"], 1.0, ex1["fu"]])
    ax1.set_xticklabels([f"$F_L={_fmt(ex1['fl'])}$", "$1$", f"$F_U={_fmt(ex1['fu'])}$"], fontsize=7.8)
    ax1.text(ex1["f_hit"], -0.06, f"${_fmt(ex1['f_hit'])}$", ha="center", va="top", fontsize=8.0, color=emerald, fontweight="bold")
    ax1.set_title("Contoh 1: Dua Lini Pengisian (Dua Sisi, $\\alpha=0{,}05$)\nKeputusan: Tolak $H_0$ ($4{,}000 > 3{,}717$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $F$ (db pembilang $10$, db penyebut $10$)", color=ink, labelpad=4)

    ex2 = details["ex2_nyse_nasdaq"]
    _f_panel(ax2, 20, 24, ex2["fl"], ex2["fu"], ex2["f_hit"], paper, ink, crimson, blue)
    ax2.annotate(
        f"$F_{{\\mathrm{{hit}}}} = {_fmt(ex2['f_hit'])}$\n(di dalam daerah terima)",
        xy=(ex2["f_hit"], float(stats.f.pdf(ex2["f_hit"], 20, 24)) + 0.01),
        xytext=(3.15, 0.78), ha="center", fontsize=8.0, fontweight="bold", color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(1.55, 0.42, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax2.text(0.18, 0.22, "Tolak $H_0$\n($\\alpha/2$)", ha="center", fontsize=7.2, color=crimson, fontweight="bold")
    ax2.text(3.45, 0.12, "Tolak $H_0$\n($\\alpha/2$)", ha="center", fontsize=7.4, color=crimson, fontweight="bold")
    ax2.set_xticks([ex2["fl"], 1.0, ex2["fu"]])
    ax2.set_xticklabels([f"$F_L={_fmt(ex2['fl'])}$", "$1$", f"$F_U={_fmt(ex2['fu'])}$"], fontsize=7.8)
    ax2.text(ex2["f_hit"], -0.07, f"${_fmt(ex2['f_hit'])}$", ha="center", va="top", fontsize=8.0, color=blue, fontweight="bold")
    ax2.set_title("Contoh 2: NYSE vs NASDAQ (Dua Sisi, $\\alpha=0{,}05$)\nKeputusan: Gagal Tolak $H_0$ ($0{,}415 < 1{,}256 < 2{,}327$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $F$ (db pembilang $20$, db penyebut $24$)", color=ink, labelpad=4)
    ax2.set_xlim(0, 4.6)

    fig.savefig(out_dir / "uji-f-dua-ragam-dua-sisi.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: Contoh 3 (ekor kiri, tolak) & Contoh 4 (ujian, gagal tolak ragam)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.0, 4.35), facecolor=paper,
        gridspec_kw={"wspace": 0.16}, constrained_layout=True
    )
    ex3 = details["ex3_ekor_kiri"]
    _f_panel(ax1, 20, 20, ex3["fl_alpha"], None, ex3["f_hit"], paper, ink, crimson, emerald, x_max=4.6)
    ax1.annotate(
        f"$F_{{\\mathrm{{hit}}}} = {_fmt(ex3['f_hit'])}$\n(Tolak $H_0$ ekor kiri!)",
        xy=(ex3["f_hit"], float(stats.f.pdf(ex3["f_hit"], 20, 20)) + 0.01),
        xytext=(1.85, 0.82), ha="center", fontsize=8.0, fontweight="bold", color=emerald,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#ecfdf5", "ec": emerald, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": emerald, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax1.text(2.15, 0.40, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax1.text(0.20, 0.30, "Tolak $H_0$\n($\\alpha=0{,}05$)", ha="center", fontsize=7.3, color=crimson, fontweight="bold")
    ax1.set_xticks([ex3["fl_alpha"], 1.0, 2.0, 3.0, 4.0])
    ax1.set_xticklabels([f"$F_L={_fmt(ex3['fl_alpha'])}$", "$1$", "$2$", "$3$", "$4$"], fontsize=7.8)
    ax1.text(ex3["f_hit"], -0.08, f"${_fmt(ex3['f_hit'])}$", ha="center", va="top", fontsize=8.0, color=emerald, fontweight="bold")
    ax1.set_title("Contoh 3: Mesin Baru vs Lama (Ekor Kiri, $\\alpha=0{,}05$)\nKeputusan: Tolak $H_0$ ($0{,}360 < 0{,}471$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji $F$ (db pembilang $20$, db penyebut $20$)", color=ink, labelpad=4)

    ex4 = details["ex4_ujian"]
    _f_panel(ax2, 19, 19, ex4["fl"], ex4["fu"], ex4["f_hit"], paper, ink, crimson, blue, x_max=4.6)
    ax2.annotate(
        f"$F_{{\\mathrm{{hit}}}} = {_fmt(ex4['f_hit'])}$\n(ragam kompatibel: lanjut pooled $t$)",
        xy=(ex4["f_hit"], float(stats.f.pdf(ex4["f_hit"], 19, 19)) + 0.01),
        xytext=(3.05, 0.82), ha="center", fontsize=7.9, fontweight="bold", color=blue,
        bbox={"boxstyle": "round,pad=0.3", "fc": "#eff6ff", "ec": blue, "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.2, "connectionstyle": "arc3,rad=0.14"},
    )
    ax2.text(1.60, 0.42, "Gagal Tolak $H_0$\n$(1-\\alpha = 0{,}95)$", ha="center", va="center", fontsize=8.2, color=ink)
    ax2.text(0.17, 0.22, "Tolak $H_0$\n($\\alpha/2$)", ha="center", fontsize=7.2, color=crimson, fontweight="bold")
    ax2.text(3.55, 0.12, "Tolak $H_0$\n($\\alpha/2$)", ha="center", fontsize=7.4, color=crimson, fontweight="bold")
    ax2.set_xticks([ex4["fl"], 1.0, ex4["fu"]])
    ax2.set_xticklabels([f"$F_L={_fmt(ex4['fl'])}$", "$1$", f"$F_U={_fmt(ex4['fu'])}$"], fontsize=7.8)
    ax2.text(ex4["f_hit"], -0.07, f"${_fmt(ex4['f_hit'])}$", ha="center", va="top", fontsize=8.0, color=blue, fontweight="bold")
    ax2.set_title("Contoh 4: Ujian — Uji $F$ Dua Sisi ($\\alpha=0{,}05$)\nGagal Tolak $H_0$ ragam ($0{,}396 < 1{,}440 < 2{,}526$)", fontsize=9.2, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji $F$ (db pembilang $19$, db penyebut $19$)", color=ink, labelpad=4)

    fig.savefig(out_dir / "uji-f-dua-ragam-ekor-kiri-ujian.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 10.5 F-test for two variances and render charts.")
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
