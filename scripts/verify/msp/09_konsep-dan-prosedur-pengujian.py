import argparse
import json
from fractions import Fraction
from pathlib import Path
from scipy.stats import norm, t


def fmt(values):
    return ", ".join(f"{float(v):g}" for v in values)


def verify():
    alpha_1 = Fraction(5, 100)
    half_alpha_1 = alpha_1 / 2
    conf_1 = 1 - alpha_1
    table_area_1 = Fraction(1, 2) - half_alpha_1
    z_crit_1 = round(float(norm.ppf(1 - float(half_alpha_1))), 2)

    alpha_2 = Fraction(5, 100)
    beta_2 = Fraction(18, 100)
    conf_2 = 1 - alpha_2
    power_2 = 1 - beta_2

    n_1a = 10
    df_1a = n_1a - 1
    t_crit_1a = round(float(t.ppf(1 - 0.05, df_1a)), 4)

    alpha_q2 = Fraction(2, 100)
    half_alpha_q2 = alpha_q2 / 2

    alpha_q3 = Fraction(1, 100)
    beta_q3 = Fraction(15, 100)
    conf_q3 = 1 - alpha_q3
    power_q3 = 1 - beta_q3

    n_1b = 10
    df_1b = n_1b - 1
    t_crit_1b = round(float(t.ppf(1 - 0.01, df_1b)), 4)

    # ex-msp-09-01-005: Bagian II studi kasus waktu layanan (right-tail Z test, alpha=0.05)
    mu_b2, xbar_b2, sigma_b2, n_b2 = 5.0, 5.45, 1.2, 36
    se_b2 = sigma_b2 / (n_b2 ** 0.5)
    z_crit_b2 = round(float(norm.ppf(1 - 0.05)), 3)
    z_stat_b2 = round((xbar_b2 - mu_b2) / se_b2, 2)

    return {
        "ex-msp-09-01-001": fmt((half_alpha_1, conf_1, table_area_1, z_crit_1)),
        "ex-msp-09-01-002": fmt((conf_2, power_2)),
        "ex-msp-09-01-003": f"{df_1a}, {t_crit_1a:.4f}",
        "ex-msp-09-01-005": fmt((z_crit_b2, z_stat_b2)),
        "msp-09-01-003": fmt((half_alpha_q2,)),
        "msp-09-01-005": fmt((conf_q3 * power_q3,)),
        "msp-09-01-006": f"{df_1b}, {t_crit_1b:.4f}",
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

    # Chart 1: Hypothesis testing logic (hlm. 9) & critical values (hlm. 11)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3), layout="constrained")
    fig.patch.set_facecolor(paper)

    # Panel 1: Sampling distribution of Xbar under H0: mu = 50
    mu = 50.0
    se = 9.0
    x1 = np.linspace(15, 85, 400)
    y1 = norm.pdf(x1, loc=mu, scale=se)
    ax1.set_facecolor(paper)
    ax1.plot(x1, y1, color=teal, linewidth=2.3)
    ax1.fill_between(x1[x1 <= 26], 0, y1[x1 <= 26], color=crimson, alpha=0.22)
    ax1.axvline(mu, color=muted, linestyle="--", linewidth=1.2)
    ax1.scatter([20], [0], color=crimson, s=55, zorder=5)
    ax1.annotate(
        r"$\bar{X} = 20$" + "\n(sangat jarang terjadi\njika $\\mu = 50$)\n→ Tolak $H_0$",
        xy=(20, 0.0005),
        xytext=(16, 0.024),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.3},
        fontsize=9,
        fontweight="bold",
        color=crimson,
    )
    ax1.annotate(
        r"$\mu_0 = 50$" + "\n(jika $H_0$ benar)",
        xy=(50, norm.pdf(50, mu, se) * 0.55),
        xytext=(54, 0.032),
        arrowprops={"arrowstyle": "->", "color": muted, "lw": 1.1},
        fontsize=9,
        color=ink,
    )
    ax1.set_title("1. Logika Keputusan ($H_0: \\mu = 50$)", fontsize=11, fontweight="bold", color=ink, pad=8)
    ax1.set_xlabel(r"Rataan sampel ($\bar{X}$)", color=ink)
    ax1.set_yticks([])
    ax1.set_ylim(0, 0.052)
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)
    ax1.spines["bottom"].set_color(ink)

    # Panel 2: Test statistic & critical values
    z = np.linspace(-3.6, 3.6, 400)
    yz = norm.pdf(z)
    zc = 1.96
    ax2.set_facecolor(paper)
    ax2.plot(z, yz, color=teal, linewidth=2.3)
    ax2.fill_between(z[(z >= -zc) & (z <= zc)], 0, yz[(z >= -zc) & (z <= zc)], color=teal, alpha=0.10)
    ax2.fill_between(z[z <= -zc], 0, yz[z <= -zc], color=crimson, alpha=0.28)
    ax2.fill_between(z[z >= zc], 0, yz[z >= zc], color=crimson, alpha=0.28)
    ax2.axvline(0, color=muted, linestyle=":", linewidth=1.1)
    ax2.scatter([-zc, zc], [0, 0], color=amber, marker="D", s=48, zorder=5)
    ax2.text(0, 0.16, "Daerah Gagal\nTolak $H_0$", ha="center", va="center", fontsize=9.5, fontweight="bold", color=teal)
    ax2.annotate(
        "Daerah Tolak $H_0$",
        xy=(-2.45, 0.015),
        xytext=(-3.5, 0.14),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
        fontsize=8.5,
        fontweight="bold",
        color=crimson,
    )
    ax2.annotate(
        "Daerah Tolak $H_0$",
        xy=(2.45, 0.015),
        xytext=(1.75, 0.14),
        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.2},
        fontsize=8.5,
        fontweight="bold",
        color=crimson,
    )
    ax2.text(-zc, 0.08, "$-z_{\\text{kritis}}$", ha="center", fontsize=8.5, fontweight="bold", color=amber,
             bbox={"boxstyle": "round,pad=0.15", "fc": paper, "ec": "none", "alpha": 0.9})
    ax2.text(zc, 0.08, "$+z_{\\text{kritis}}$", ha="center", fontsize=8.5, fontweight="bold", color=amber,
             bbox={"boxstyle": "round,pad=0.15", "fc": paper, "ec": "none", "alpha": 0.9})
    ax2.set_title("2. Statistik Uji & Garis Nilai Kritis", fontsize=11, fontweight="bold", color=ink, pad=8)
    ax2.set_xlabel("Statistik uji ($Z$)", color=ink)
    ax2.set_yticks([])
    ax2.set_ylim(0, 0.45)
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)
    ax2.spines["bottom"].set_color(ink)

    fig.savefig(output / "hipotesis-proses-dan-kritis.png", dpi=160, facecolor=paper)
    plt.close(fig)

    # Chart 2: Three tail tests for alpha = 0.05 (hlm. 14)
    fig, axes = plt.subplots(1, 3, figsize=(10.8, 3.7), layout="constrained")
    fig.patch.set_facecolor(paper)
    panels = [
        ("Uji Dua Sisi ($H_1: \\mu \\ne 50$)", -1.96, 1.96, r"$\alpha/2=0{,}025$"),
        ("Uji Ekor Kanan ($H_1: \\mu > 50$)", None, 1.645, r"$\alpha=0{,}05$"),
        ("Uji Ekor Kiri ($H_1: \\mu < 50$)", -1.645, None, r"$\alpha=0{,}05$"),
    ]
    z = np.linspace(-3.6, 3.6, 400)
    yz = norm.pdf(z)

    for ax, (title, left_c, right_c, alpha_lbl) in zip(axes, panels):
        ax.set_facecolor(paper)
        ax.plot(z, yz, color=teal, linewidth=2.2)
        ax.axvline(0, color=muted, linestyle=":", linewidth=1.0)
        if left_c is not None:
            ax.fill_between(z[z <= left_c], 0, yz[z <= left_c], color=crimson, alpha=0.30)
            ax.scatter([left_c], [0], color=amber, marker="D", s=44, zorder=5)
            ax.text(left_c, -0.055, f"{left_c:g}".replace(".", ","), ha="center", va="top", fontsize=8.5, fontweight="bold", color=amber)
            ax.annotate(alpha_lbl, xy=(left_c - 0.45, 0.025), xytext=(-3.45, 0.19),
                        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.1},
                        fontsize=8.5, fontweight="bold", color=crimson)
        if right_c is not None:
            ax.fill_between(z[z >= right_c], 0, yz[z >= right_c], color=crimson, alpha=0.30)
            ax.scatter([right_c], [0], color=amber, marker="D", s=44, zorder=5)
            ax.text(right_c, -0.055, f"+{right_c:g}".replace(".", ","), ha="center", va="top", fontsize=8.5, fontweight="bold", color=amber)
            ax.annotate(alpha_lbl, xy=(right_c + 0.45, 0.025), xytext=(1.55, 0.19),
                        arrowprops={"arrowstyle": "->", "color": crimson, "lw": 1.1},
                        fontsize=8.5, fontweight="bold", color=crimson)
        ax.set_title(title, fontsize=10, fontweight="bold", color=ink, pad=8)
        ax.set_xticks([0])
        ax.set_xticklabels(["0"], color=ink)
        ax.set_yticks([])
        ax.set_ylim(0, 0.44)
        for spine in ("top", "right", "left"):
            ax.spines[spine].set_visible(False)
        ax.spines["bottom"].set_color(ink)

    fig.suptitle(r"Daerah Penolakan dan Nilai Kritis Baku untuk $\alpha = 0{,}05$", fontsize=12, fontweight="bold", color=ink)
    fig.savefig(output / "hipotesis-tiga-arah-uji.png", dpi=160, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify results and optionally render hypothesis testing charts.")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify()))
    if args.render_charts:
        render_charts()
