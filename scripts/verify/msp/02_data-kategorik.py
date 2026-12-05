import argparse
import json
from fractions import Fraction
from itertools import accumulate
from pathlib import Path


HOLIDAY_LABELS = (
    "Di rumah bersama keluarga",
    "Mengunjungi keluarga",
    "Berlibur",
    "Menyelesaikan pekerjaan",
    "Lainnya",
)
HOLIDAY_PERCENTAGES = (45, 38, 5, 5, 7)
PORTFOLIO_LABELS = ("Saham", "Obligasi", "Tabungan", "Sertifikat deposito")
# Heights on the left axis of slide 7, rounded to the nearest percentage point.
PORTFOLIO_PERCENTAGES = (42, 29, 15, 14)
# Latihan Bagian II (studi kasus QC e-commerce, gaya dosen): frekuensi keluhan.
QC_LABELS = ("Pengiriman lambat", "Produk rusak", "Salah kirim", "Harga", "Lainnya")
QC_FREQUENCIES = (80, 50, 30, 25, 15)


def percentages(values):
    total = sum(values)
    return tuple(Fraction(100 * value, total) for value in values)


def pareto(values, threshold):
    cumulative = tuple(accumulate(percentages(sorted(values, reverse=True))))
    reached = next(i for i, value in enumerate(cumulative, 1) if value >= threshold)
    assert cumulative[-1] == 100
    return f"{formatted(cumulative)}; {reached}"


def formatted(values):
    return ", ".join(f"{float(value):g}" for value in values)


def verify():
    angles = tuple(Fraction(value * 360, 100) for value in HOLIDAY_PERCENTAGES)
    assert sum(angles) == 360
    assert HOLIDAY_PERCENTAGES[2] == HOLIDAY_PERCENTAGES[3]
    first, second = sorted(HOLIDAY_PERCENTAGES, reverse=True)[:2]
    fraction_a = Fraction(5, 20)
    # Pareto keluhan (kemasan 12, pengiriman 20, label 8): kumulatif 2 teratas.
    complaint_cumulative = tuple(accumulate(percentages(sorted((12, 20, 8), reverse=True))))
    assert complaint_cumulative == (50, 80, 100)
    return {
        "ex-msp-02-01-001": formatted((sum(HOLIDAY_PERCENTAGES), first - second)),
        "ex-msp-02-01-002": formatted(angles),
        "ex-msp-02-01-003": pareto(PORTFOLIO_PERCENTAGES, 80),
        # Bank soal 2.1 pola baku (batch B-2): isian persentase, PG sudut, isian Pareto.
        "msp-02-01-003": formatted(percentages((12, 40 - 12))[:1]),
        "msp-02-01-004": formatted((fraction_a * 360,)),
        "msp-02-01-005": formatted(complaint_cumulative[1:2]),
        # Latihan Bagian II: persentase; sudut kategori terbesar; Pareto 80%.
        "ex-msp-02-01-006": (
            f"{formatted(percentages(QC_FREQUENCIES))}; "
            f"{formatted((max(percentages(QC_FREQUENCIES)) * Fraction(360, 100),))}; "
            f"{pareto(QC_FREQUENCIES, 80)}"
        ),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter

    output = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    output.mkdir(parents=True, exist_ok=True)
    blue = "#245ba8"

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    bars = ax.barh(HOLIDAY_LABELS, HOLIDAY_PERCENTAGES, color=blue, height=0.62)
    ax.bar_label(bars, fmt="%d%%", padding=5, fontsize=10)
    ax.set(xlabel="Persentase", xlim=(0, 52), xticks=range(0, 51, 5))
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.grid(axis="x", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.set_title("Kegiatan saat libur", pad=10, fontsize=13, fontweight="bold")
    fig.savefig(output / "kegiatan-libur-batang.png", dpi=160)
    plt.close(fig)

    fig = plt.figure(figsize=(9, 4.5))
    ax = fig.add_axes([0.04, 0.08, 0.48, 0.78])
    wedges, _, _ = ax.pie(
        HOLIDAY_PERCENTAGES,
        startangle=90,
        counterclock=False,
        autopct="%1.0f%%",
        pctdistance=1.16,
        colors=[blue, "#ad461b", "#358358", "#a65a90", "#c6a12b"],
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
        textprops={"fontsize": 10},
    )
    labels = [f"{label} ({value}%)" for label, value in zip(HOLIDAY_LABELS, HOLIDAY_PERCENTAGES)]
    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.08, 0.5),
        frameon=False,
        fontsize=10,
    )
    fig.suptitle("Kegiatan saat libur", y=0.95, fontsize=13, fontweight="bold")
    fig.savefig(output / "kegiatan-libur-lingkaran.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    bars = ax.bar(PORTFOLIO_LABELS, PORTFOLIO_PERCENTAGES, color=blue, width=0.52, label="Per kategori")
    for bar, val in zip(bars, PORTFOLIO_PERCENTAGES):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            3.5,
            f"{val}%",
            ha="center",
            va="bottom",
            color="white",
            fontweight="bold",
            fontsize=10.5,
        )
    ax.set(ylabel="Alokasi per kategori", ylim=(0, 50), yticks=range(0, 51, 5))
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.grid(axis="y", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)

    other = ax.twinx()
    cumulative = tuple(accumulate(PORTFOLIO_PERCENTAGES))
    (line,) = other.plot(
        PORTFOLIO_LABELS,
        cumulative,
        "D-",
        color="#7c2d12",
        linewidth=2,
        markersize=6,
        label="Kumulatif",
    )
    other.set(ylabel="Persentase kumulatif", ylim=(0, 114), yticks=range(0, 101, 20))
    other.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    for x_idx, y_val in enumerate(cumulative):
        other.annotate(
            f"{y_val}%",
            xy=(x_idx, y_val),
            xytext=(0, 8),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
            color="#7c2d12",
            bbox={"boxstyle": "round,pad=0.15", "fc": "white", "ec": "none", "alpha": 0.85},
        )
    ax.legend([bars, line], ["Per kategori", "Kumulatif"], loc="upper center", ncol=2, frameon=False)
    ax.set_title("Pareto alokasi portofolio pada slide", pad=10, fontsize=13, fontweight="bold")
    fig.savefig(output / "portofolio-pareto.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify results and optionally regenerate the lesson charts.")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify()))
    if args.render_charts:
        render_charts()
