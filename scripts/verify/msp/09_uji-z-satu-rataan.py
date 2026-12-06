import argparse
import json
import math
from pathlib import Path
from scipy.stats import norm


def fmt(values):
    return ", ".join(f"{float(v):g}" for v in values)


def table_tail_from_z(z_val: float) -> float:
    """One-tail area beyond |z| using 4-decimal 0-to-z standard normal table convention."""
    area_0_to_z = round(float(norm.cdf(abs(z_val))) - 0.5, 4)
    return round(0.5 - area_0_to_z, 4)


def verify():
    # ex-msp-09-02-001: Berat cokelat (two-sided, alpha=0.05)
    mu_1, xbar_1, sigma_1, n_1, alpha_1 = 3.0, 2.84, 0.8, 100, 0.05
    se_1 = sigma_1 / math.sqrt(n_1)
    z_stat_1 = round((xbar_1 - mu_1) / se_1, 2)
    p_val_1 = round(2 * table_tail_from_z(z_stat_1), 4)
    z_crit_1 = round(float(norm.ppf(1 - alpha_1 / 2)), 2)
    ci_low_1 = round(xbar_1 - z_crit_1 * se_1, 4)
    ci_high_1 = round(xbar_1 + z_crit_1 * se_1, 4)

    # ex-msp-09-02-002: Tagihan ponsel (right-tail, alpha=0.10)
    mu_2, xbar_2, sigma_2, n_2, alpha_2 = 52.0, 53.1, 10.0, 64, 0.10
    se_2 = sigma_2 / math.sqrt(n_2)
    z_crit_2 = round(float(norm.ppf(1 - alpha_2)), 2)
    z_stat_2 = round((xbar_2 - mu_2) / se_2, 2)
    p_val_2 = table_tail_from_z(z_stat_2)

    # ex-msp-09-02-003: Air minum kemasan gelas (Slide 10, two-sided, alpha=0.05)
    mu_3, xbar_3, sigma_3, n_3, alpha_3 = 220.0, 218.0, 2.5, 50, 0.05
    se_3 = sigma_3 / math.sqrt(n_3)
    z_stat_3 = round((xbar_3 - mu_3) / se_3, 2)
    z_crit_3 = round(float(norm.ppf(1 - alpha_3 / 2)), 2)

    # ex-msp-09-02-004: Pengeluaran mahasiswa UNPAD (Slide 9, left-tail)
    mu_4, xbar_batas_4, sigma_4, n_4 = 500.0, 475.0, 200.0, 36
    se_4 = sigma_4 / math.sqrt(n_4)
    z_batas_4 = round((xbar_batas_4 - mu_4) / se_4, 2)
    alpha_tersirat_4 = table_tail_from_z(z_batas_4)
    xbar_5pct_4 = round(mu_4 - 1.645 * se_4, 2)

    # msp-09-02-002: Soal isian kopi
    z_q2 = round((247.5 - 250.0) / (6.0 / math.sqrt(36)), 2)

    # msp-09-02-003: Soal isian p-value dua sisi dari Z = -1.80
    p_val_q3 = round(2 * table_tail_from_z(-1.80), 4)

    # msp-09-02-005: Soal PG hitungan antrean bank
    z_q5 = round((13.9 - 15.0) / (4.0 / math.sqrt(64)), 2)

    # msp-09-02-006: Soal isian karung beras
    z_q6 = round((49.1 - 50.0) / (2.4 / math.sqrt(16)), 2)
    alpha_q6 = table_tail_from_z(z_q6)

    # ex-msp-09-02-006: Bagian II studi kasus QC berat kemasan (left-tail, alpha=0.05)
    mu_b2, xbar_b2, sigma_b2, n_b2 = 500.0, 497.5, 8.0, 64
    se_b2 = sigma_b2 / math.sqrt(n_b2)
    z_stat_b2 = round((xbar_b2 - mu_b2) / se_b2, 2)
    p_val_b2 = table_tail_from_z(z_stat_b2)

    return {
        "ex-msp-09-02-001": fmt((z_stat_1, p_val_1, ci_low_1, ci_high_1)),
        "ex-msp-09-02-002": fmt((z_crit_2, z_stat_2, p_val_2)),
        "ex-msp-09-02-003": fmt((z_stat_3, z_crit_3)),
        "ex-msp-09-02-004": fmt((z_batas_4, alpha_tersirat_4, xbar_5pct_4)),
        "ex-msp-09-02-006": fmt((z_stat_b2, p_val_b2)),
        "msp-09-02-002": fmt((z_q2,)),
        "msp-09-02-003": fmt((p_val_q3,)),
        "msp-09-02-005": fmt((z_q5,)),
        "msp-09-02-006": fmt((alpha_q6,)),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    output = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    output.mkdir(parents=True, exist_ok=True)

    paper = "#fffdf9"
    ink = "#161e2b"
    muted = "#4e5d70"
    teal = "#0b6e66"
    crimson = "#b91c1c"
    amber = "#b45309"

    z = np.linspace(-3.7, 3.7, 600)
    yz = norm.pdf(z)

    # -------------------------------------------------------------------------
    # Chart 1: uji-z-dua-sisi-cokelat.png (2 panels)
    # -------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5), layout="constrained")
    fig.patch.set_facecolor(paper)

    # Panel 1: Critical Value Approach
    zc = 1.96
    z_obs = -2.0
    ax1.set_facecolor(paper)
    ax1.plot(z, yz, color=teal, linewidth=2.3)
    ax1.fill_between(z[(z >= -zc) & (z <= zc)], 0, yz[(z >= -zc) & (z <= zc)], color=teal, alpha=0.10)
    ax1.fill_between(z[z <= -zc], 0, yz[z <= -zc], color=crimson, alpha=0.28)
    ax1.fill_between(z[z >= zc], 0, yz[z >= zc], color=crimson, alpha=0.28)
    ax1.axvline(0, color=muted, linestyle=":", linewidth=1.1)
    ax1.axvline(-zc, color=amber, linestyle="--", linewidth=1.2)
    ax1.axvline(zc, color=amber, linestyle="--", linewidth=1.2)
    ax1.scatter([-zc, zc], [0, 0], color=amber, marker="D", s=46, zorder=5, clip_on=False)
    ax1.scatter([z_obs], [0], color=crimson, s=62, zorder=6, clip_on=False)

    ax1.text(0, 0.19, "Daerah Gagal\nTolak $H_0$", ha="center", va="center", fontsize=9.5, fontweight="bold", color=teal,
             bbox={"boxstyle": "round,pad=0.2", "fc": paper, "ec": "none", "alpha": 0.85})
    ax1.text(-zc, 0.35, "$-1{,}96$", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=amber,
             bbox={"boxstyle": "round,pad=0.18", "fc": paper, "ec": amber, "lw": 0.7})
    ax1.text(zc, 0.35, "$+1{,}96$", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=amber,
             bbox={"boxstyle": "round,pad=0.18", "fc": paper, "ec": amber, "lw": 0.7})

    ax1.annotate(
        r"$Z_{\mathrm{hitung}} = -2{,}0$" + "\n(Tolak $H_0$)",
        xy=(-2.08, 0.020),
        xytext=(-3.58, 0.18),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.4},
        fontsize=8.8,
        fontweight="bold",
        color=crimson,
    )
    ax1.annotate(
        r"$\alpha/2 = 0{,}025$" + "\n(Tolak $H_0$)",
        xy=(2.32, 0.016),
        xytext=(2.10, 0.16),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
        fontsize=8.5,
        fontweight="bold",
        color=crimson,
    )
    ax1.set_title("1. Pendekatan Nilai Kritis ($\\alpha = 0{,}05$)", fontsize=10.8, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji ($Z$)", color=ink)
    ax1.set_xticks([-3, -2, 0, 2, 3])
    ax1.set_yticks([])
    ax1.set_ylim(0, 0.46)
    ax1.set_xlim(-3.7, 3.7)
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)
    ax1.spines["bottom"].set_color(ink)

    # Panel 2: p-value Approach
    ax2.set_facecolor(paper)
    ax2.plot(z, yz, color=teal, linewidth=2.3)
    ax2.fill_between(z[z <= -2.0], 0, yz[z <= -2.0], color=crimson, alpha=0.32)
    ax2.fill_between(z[z >= 2.0], 0, yz[z >= 2.0], color=crimson, alpha=0.32)
    ax2.axvline(0, color=muted, linestyle=":", linewidth=1.1)
    ax2.axvline(-zc, color=amber, linestyle="--", linewidth=1.1, alpha=0.8)
    ax2.axvline(zc, color=amber, linestyle="--", linewidth=1.1, alpha=0.8)
    ax2.scatter([-2.0, 2.0], [0, 0], color=crimson, s=54, zorder=6, clip_on=False)
    ax2.text(-zc, 0.35, "$-1{,}96$", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=amber,
             bbox={"boxstyle": "round,pad=0.15", "fc": paper, "ec": amber, "lw": 0.6})
    ax2.text(zc, 0.35, "$+1{,}96$", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=amber,
             bbox={"boxstyle": "round,pad=0.15", "fc": paper, "ec": amber, "lw": 0.6})

    ax2.text(
        0, 0.135,
        "$p\\text{-value} = 0{,}0228 + 0{,}0228$\n$= 0{,}0456 < 0{,}05$\n$\\rightarrow$ Tolak $H_0$",
        ha="center", va="center", fontsize=8.4, fontweight="bold", color=ink,
        bbox={"boxstyle": "round,pad=0.28", "fc": paper, "ec": crimson, "lw": 1.0},
    )
    ax2.annotate(
        r"$P(Z < -2{,}0)$" + "\n$= 0{,}0228$",
        xy=(-2.35, 0.014),
        xytext=(-3.60, 0.14),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
        fontsize=8.5,
        fontweight="bold",
        color=crimson,
    )
    ax2.annotate(
        r"$P(Z > 2{,}0)$" + "\n$= 0{,}0228$",
        xy=(2.35, 0.014),
        xytext=(2.05, 0.14),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
        fontsize=8.5,
        fontweight="bold",
        color=crimson,
    )
    ax2.set_title("2. Pendekatan $p$-value (Dua Ekor Luar $\\pm 2{,}0$)", fontsize=10.8, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji ($Z$)", color=ink)
    ax2.set_xticks([-3, -2, 0, 2, 3])
    ax2.set_yticks([])
    ax2.set_ylim(0, 0.46)
    ax2.set_xlim(-3.7, 3.7)
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)
    ax2.spines["bottom"].set_color(ink)

    fig.suptitle("Contoh 1: Uji Z Dua Sisi Berat Cokelat ($\\mu_0 = 3$, $\\bar{X} = 2{,}84$, $\\sigma = 0{,}8$, $n = 100$)",
                 fontsize=11.5, fontweight="bold", color=ink)
    fig.savefig(output / "uji-z-dua-sisi-cokelat.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 2: uji-z-ekor-kanan-ponsel.png (2 panels)
    # -------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5), layout="constrained")
    fig.patch.set_facecolor(paper)

    zc2 = 1.28
    z_obs2 = 0.88

    # Panel 1: Critical Value Approach
    ax1.set_facecolor(paper)
    ax1.plot(z, yz, color=teal, linewidth=2.3)
    ax1.fill_between(z[z <= zc2], 0, yz[z <= zc2], color=teal, alpha=0.10)
    ax1.fill_between(z[z >= zc2], 0, yz[z >= zc2], color=crimson, alpha=0.28)
    ax1.axvline(0, color=muted, linestyle=":", linewidth=1.1)
    ax1.axvline(zc2, color=amber, linestyle="--", linewidth=1.2)
    ax1.scatter([zc2], [0], color=amber, marker="D", s=46, zorder=5, clip_on=False)
    ax1.scatter([z_obs2], [0], color=teal, s=62, zorder=6, clip_on=False)

    ax1.text(-0.55, 0.14, "Daerah Gagal\nTolak $H_0$\n($1-\\alpha = 0{,}90$)", ha="center", va="center",
             fontsize=9.0, fontweight="bold", color=teal)
    ax1.text(zc2 + 0.15, 0.35, "$Z_{\\mathrm{kritis}} = +1{,}28$", ha="left", va="bottom", fontsize=8.6, fontweight="bold", color=amber,
             bbox={"boxstyle": "round,pad=0.18", "fc": paper, "ec": amber, "lw": 0.7})
    ax1.annotate(
        r"$Z_{\mathrm{hitung}} = 0{,}88$" + "\n(Gagal Tolak $H_0$)",
        xy=(z_obs2, norm.pdf(z_obs2)),
        xytext=(-2.45, 0.35),
        arrowprops={"arrowstyle": "->", "color": teal, "lw": 1.4},
        fontsize=8.6,
        fontweight="bold",
        color=teal,
    )
    ax1.annotate(
        r"$\alpha = 0{,}10$" + "\n(Tolak $H_0$)",
        xy=(1.82, 0.035),
        xytext=(1.95, 0.19),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
        fontsize=8.6,
        fontweight="bold",
        color=crimson,
    )
    ax1.set_title("1. Pendekatan Nilai Kritis Ekor Kanan ($\\alpha = 0{,}10$)", fontsize=10.8, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel("Statistik uji ($Z$)", color=ink)
    ax1.set_xticks([-3, -2, -1, 0, 1, 2, 3])
    ax1.set_yticks([])
    ax1.set_ylim(0, 0.48)
    ax1.set_xlim(-3.7, 3.7)
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)
    ax1.spines["bottom"].set_color(ink)

    # Panel 2: p-value Approach
    ax2.set_facecolor(paper)
    ax2.plot(z, yz, color=teal, linewidth=2.3)
    ax2.fill_between(z[(z >= z_obs2) & (z <= zc2)], 0, yz[(z >= z_obs2) & (z <= zc2)], color=amber, alpha=0.25)
    ax2.fill_between(z[z >= zc2], 0, yz[z >= zc2], color=crimson, alpha=0.30)
    ax2.plot([0, 0], [0, norm.pdf(0)], color=muted, linestyle=":", linewidth=1.1)
    ax2.plot([z_obs2, z_obs2], [0, norm.pdf(z_obs2)], color=teal, linestyle="-", linewidth=1.5)
    ax2.plot([zc2, zc2], [0, norm.pdf(zc2)], color=amber, linestyle="--", linewidth=1.3)
    ax2.scatter([z_obs2], [0], color=teal, s=56, zorder=6, clip_on=False)
    ax2.scatter([zc2], [0], color=amber, marker="D", s=44, zorder=5, clip_on=False)

    ax2.text(
        -2.05, 0.34,
        "$p\\text{-value} = 0{,}1894 > \\alpha = 0{,}10$\n$\\rightarrow$ Gagal Tolak $H_0$",
        ha="center", va="center", fontsize=8.4, fontweight="bold", color=ink,
        bbox={"boxstyle": "round,pad=0.30", "fc": paper, "ec": teal, "lw": 1.0},
    )
    ax2.annotate(
        r"$P(Z \geq 0{,}88) = 0{,}1894$",
        xy=(1.06, 0.14),
        xytext=(0.75, 0.39),
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.3},
        fontsize=8.5,
        fontweight="bold",
        color=amber,
    )
    ax2.annotate(
        r"$\alpha = 0{,}10$ ($Z \geq 1{,}28$)",
        xy=(1.82, 0.035),
        xytext=(1.75, 0.19),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
        fontsize=8.5,
        fontweight="bold",
        color=crimson,
    )
    ax2.set_title("2. Pendekatan $p$-value ($0{,}1894 > 0{,}10$)", fontsize=10.8, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji ($Z$)", color=ink)
    ax2.set_xticks([-3, -2, -1, 0, 1, 2, 3])
    ax2.set_yticks([])
    ax2.set_ylim(0, 0.48)
    ax2.set_xlim(-3.7, 3.7)
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)
    ax2.spines["bottom"].set_color(ink)

    fig.suptitle("Contoh 2: Uji Z Ekor Kanan Tagihan Ponsel ($\\mu_0 = 52$, $\\bar{X} = 53{,}1$, $\\sigma = 10$, $n = 64$)",
                 fontsize=11.5, fontweight="bold", color=ink)
    fig.savefig(output / "uji-z-ekor-kanan-ponsel.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 3: uji-z-ekor-kiri-unpad.png (1 wide panel, dual x-axis)
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9.8, 4.7), layout="constrained")
    fig.patch.set_facecolor(paper)
    ax.set_facecolor(paper)

    mu4 = 500.0
    se4 = 200.0 / math.sqrt(36)
    x_grid = mu4 + z * se4
    y_x = norm.pdf(x_grid, loc=mu4, scale=se4)

    x_slide = 475.0
    z_slide = (x_slide - mu4) / se4  # -0.75
    z_5pct = -1.645
    x_5pct = mu4 + z_5pct * se4  # 445.1667

    ax.plot(x_grid, y_x, color=teal, linewidth=2.4)
    ax.fill_between(x_grid[x_grid <= x_slide], 0, y_x[x_grid <= x_slide], color=amber, alpha=0.22,
                    label=r"Luas kiri batas slide ($\alpha_{\mathrm{tersirat}} = 0{,}2266$)")
    ax.fill_between(x_grid[x_grid <= x_5pct], 0, y_x[x_grid <= x_5pct], color=crimson, alpha=0.30,
                    label=r"Batas standar $\alpha = 0{,}05$ ($Z \leq -1{,}645$)")

    ax.axvline(mu4, color=muted, linestyle=":", linewidth=1.2)
    ax.axvline(x_slide, color=amber, linestyle="-", linewidth=1.6)
    ax.axvline(x_5pct, color=crimson, linestyle="--", linewidth=1.5)
    ax.scatter([x_slide], [0], color=amber, marker="D", s=50, zorder=6, clip_on=False)
    ax.scatter([x_5pct], [0], color=crimson, marker="o", s=50, zorder=6, clip_on=False)

    ax.text(mu4 + 5, 0.0055, "$\\mu_0 = 500$\n($Z = 0$)",
            fontsize=9.0, fontweight="bold", color=ink, ha="left")
    ax.annotate(
        "Batas aturan slide:\n$\\bar{X} = 475$ ($Z = -0{,}75$)\n$\\alpha_{\\mathrm{tersirat}} = 0{,}2266$ ($22{,}66\\%$)",
        xy=(466, 0.0052),
        xytext=(383, 0.0096),
        arrowprops={"arrowstyle": "->", "color": amber, "lw": 1.3},
        fontsize=8.6,
        fontweight="bold",
        color=amber,
        bbox={"boxstyle": "round,pad=0.3", "fc": paper, "ec": amber, "lw": 0.9},
    )
    ax.annotate(
        "Batas standar $\\alpha = 5\\%$:\n$\\bar{X} = 445{,}17$ ($Z = -1{,}645$)",
        xy=(432, 0.0012),
        xytext=(383, 0.0048),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.3},
        fontsize=8.6,
        fontweight="bold",
        color=crimson,
        bbox={"boxstyle": "round,pad=0.3", "fc": paper, "ec": crimson, "lw": 0.9},
    )

    ax.set_title("Contoh 4 (UNPAD): Evaluasi Batas Uji Ekor Kiri ($\\mu_0 = 500$, $\\sigma = 200$, $n = 36$)",
                 fontsize=11.3, fontweight="bold", color=ink, pad=10)
    ax.set_xlabel("Rata-rata sampel pengeluaran $\\bar{X}$ (ribu Rp)", color=ink, labelpad=6)
    ax.set_xlim(mu4 - 3.6 * se4, mu4 + 3.6 * se4)
    ax.set_ylim(0, 0.0138)
    ax.set_yticks([])
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(ink)

    # Secondary bottom axis for Z
    def x_to_z(x):
        return (x - mu4) / se4

    def z_to_x(zv):
        return mu4 + zv * se4

    secax = ax.secondary_xaxis(-0.18, functions=(x_to_z, z_to_x))
    secax.set_xlabel("Skor baku ($Z$)", color=muted, labelpad=4)
    secax.set_xticks([-3, -2, -1.645, -0.75, 0, 1, 2, 3])
    secax.set_xticklabels(["-3", "-2", "-1,645", "-0,75", "0", "1", "2", "3"], fontsize=8.3, color=muted)
    secax.spines["bottom"].set_color(muted)

    fig.savefig(output / "uji-z-ekor-kiri-unpad.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 9.2 Z-test results and optionally render charts.")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify()))
    if args.render_charts:
        render_charts()
