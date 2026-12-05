import argparse
import json
from fractions import Fraction
from pathlib import Path


# hlm. 28: attendance (in millions) at USA amusement/theme parks, 2000-2005.
# (year, year number since 2000, attendance in millions)
ATTENDANCE = (
    (2000, 0, 317),
    (2001, 1, 319),
    (2002, 2, 324),
    (2003, 3, 322),
    (2004, 4, 328),
    (2005, 5, 335),
)

# hlm. 31: minimum wage pictogram values (chart junk example).
# (year, wage in dollars)
WAGE = (
    (1960, Fraction(100, 100)),
    (1970, Fraction(160, 100)),
    (1980, Fraction(310, 100)),
    (1990, Fraction(380, 100)),
)

# hlm. 33: quarterly sales, compressing the vertical axis.
# The source prints only the axis ranges (good 0-50, bad 0-200); the sales
# values below are a labeled adaptation used to quantify the visual effect.
QUARTERLY_SALES = (30, 35, 40, 45)
GOOD_AXIS_MAX = 50
BAD_AXIS_MAX = 200

# hlm. 34: monthly sales, no zero point on the vertical axis.
# The source prints only the axis ranges (bad starts at 36, good at 0, both
# end at 45); no monthly values are printed.
TRUNCATED_AXIS_MIN = 36
AXIS_MAX = 45

# hlm. 29: the source time-series plot itself uses a 316-336 vertical axis.
SOURCE_AXIS_MIN = 316
SOURCE_AXIS_MAX = 336

# Latihan Bagian II (studi kasus penjualan bulanan toko online, juta rupiah,
# Januari-Juni). The source hlm. 34 prints only the axis ranges (bad 36-45,
# good 0-45); the monthly values below are a labeled adaptation used to
# quantify the no-zero-point distortion.
MONTHLY_SALES = (38, 39, 41, 42, 44, 45)


def pct_change(new, old):
    return Fraction(100 * (new - old), old)


def formatted(values):
    return ", ".join(f"{float(value):g}" for value in values)


def verify():
    years = [row[0] for row in ATTENDANCE]
    values = [row[2] for row in ATTENDANCE]
    assert years == [2000, 2001, 2002, 2003, 2004, 2005]
    assert values == [317, 319, 324, 322, 328, 335]
    assert [row[1] for row in ATTENDANCE] == [0, 1, 2, 3, 4, 5]

    # Year-to-year changes (millions): +2, +5, -2, +6, +7.
    changes = [values[i + 1] - values[i] for i in range(len(values) - 1)]
    assert changes == [2, 5, -2, 6, 7]
    assert sum(changes) == values[-1] - values[0] == 18

    # Contoh 1 (mudah): total change 2000 -> 2005.
    ex1 = values[-1] - values[0]
    assert ex1 == 18

    # Contoh 2 (sedang): percent change 2000 -> 2005.
    ex2 = pct_change(values[-1], values[0])
    assert ex2 == Fraction(1800, 317)
    assert abs(float(ex2) - 5.6782) < 0.0001

    # Minimum wage anchors (hlm. 31).
    wage = dict(WAGE)
    assert wage[1960] == 1 and wage[1990] == Fraction(19, 5)

    # Contoh 3 (sedang): percent increase of the minimum wage 1960 -> 1990.
    ex3 = pct_change(wage[1990], wage[1960])
    assert ex3 == 280

    # Pictogram distortion: if the picture height scales with the value
    # (ratio 3.8), its area scales with the square of the ratio.
    height_ratio = wage[1990] / wage[1960]
    assert height_ratio == Fraction(19, 5)
    area_ratio = height_ratio * height_ratio
    assert area_ratio == Fraction(361, 25)  # 14.44

    # Contoh 4 (ujian): compressing the vertical axis (hlm. 33).
    # Adapted quarterly sales rise 30 -> 45, a 50% increase. On the good
    # 0-50 axis that rise fills 15/50 = 30% of the axis height; on the bad
    # 0-200 axis it fills only 15/200 = 7.5%. Compression ratio 200/50 = 4.
    rise = QUARTERLY_SALES[-1] - QUARTERLY_SALES[0]
    assert rise == 15
    assert pct_change(QUARTERLY_SALES[-1], QUARTERLY_SALES[0]) == 50
    good_fraction = Fraction(100 * rise, GOOD_AXIS_MAX)
    bad_fraction = Fraction(100 * rise, BAD_AXIS_MAX)
    assert good_fraction == 30 and bad_fraction == Fraction(15, 2)
    assert Fraction(BAD_AXIS_MAX, GOOD_AXIS_MAX) == 4

    # No zero point (hlm. 34): the truncated axis shows only the top
    # 45 - 36 = 9 units of a 0-45 scale, i.e. 20% of the full scale.
    visible = AXIS_MAX - TRUNCATED_AXIS_MIN
    assert visible == 9
    assert Fraction(100 * visible, AXIS_MAX) == 20

    # Source plot axis (hlm. 29): 316-336 spans 20 units while the data
    # range is 335 - 317 = 18, so the data fill 90% of the visible axis.
    assert SOURCE_AXIS_MAX - SOURCE_AXIS_MIN == 20
    assert Fraction(100 * (max(values) - min(values)), 20) == 90

    # Soal 003 (isian): attendance change 2003 -> 2004 (millions).
    s3 = changes[3]
    assert s3 == 6

    # Soal 005 (isian): pictogram area ratio for the 1990 vs 1960 wage.
    s5 = area_ratio
    assert abs(float(s5) - 14.44) < 0.0001

    # Yearly percent changes do NOT add up to the total percent change,
    # because each yearly percent uses a different denominator (the previous
    # year's value). Sum of the five yearly percents is about 5.5785, while
    # the 2000 -> 2005 total percent change is 5.6782.
    yearly_pcts = [pct_change(values[i + 1], values[i]) for i in range(len(values) - 1)]
    yearly_pct_sum = sum(yearly_pcts, Fraction(0))
    assert abs(float(yearly_pct_sum) - 5.5785) < 0.0001
    assert yearly_pct_sum != ex2

    # Latihan Bagian II (studi kasus): monthly online-store sales Jan -> Jun
    # rise 38 -> 45 (million rupiah), an absolute rise of 7 and a percent
    # rise of 700/38 = 18.4211%. On the truncated 36-45 axis (range 9) that
    # rise fills 700/9 = 77.7778% of the axis height; on the good 0-45 axis
    # (range 45) it fills 700/45 = 15.5556%. The truncated axis magnifies
    # the visual rise by a factor of 45/9 = 5.
    sales = MONTHLY_SALES
    sales_rise = sales[-1] - sales[0]
    assert sales_rise == 7
    sales_pct = pct_change(sales[-1], sales[0])
    assert sales_pct == Fraction(700, 38)
    assert abs(float(sales_pct) - 18.4211) < 0.0001
    truncated_range = AXIS_MAX - TRUNCATED_AXIS_MIN
    truncated_fraction = Fraction(100 * sales_rise, truncated_range)
    good_fraction_sales = Fraction(100 * sales_rise, AXIS_MAX)
    assert truncated_fraction == Fraction(700, 9)
    assert abs(float(truncated_fraction) - 77.7778) < 0.0001
    assert good_fraction_sales == Fraction(140, 9)
    assert abs(float(good_fraction_sales) - 15.5556) < 0.0001
    assert Fraction(AXIS_MAX, truncated_range) == 5

    return {
        # Contoh 1 (mudah): total attendance increase 2000 -> 2005 (millions).
        "ex-msp-02-05-001": formatted((ex1,)),
        # Contoh 2 (sedang): percent increase 2000 -> 2005.
        "ex-msp-02-05-002": "5.6782",
        # Contoh 3 (sedang): minimum wage percent increase 1960 -> 1990.
        "ex-msp-02-05-003": formatted((ex3,)),
        # Contoh 4 (ujian): rise as % of axis height, good axis then bad axis.
        "ex-msp-02-05-004": formatted((good_fraction, bad_fraction)),
        "msp-02-05-003": formatted((s3,)),
        "msp-02-05-005": "14.44",
        # Latihan Bagian II (studi kasus penjualan bulanan): kenaikan absolut
        # Jan -> Jun, persen kenaikan, kenaikan sebagai % tinggi sumbu
        # terpotong 36-45, lalu sebagai % tinggi sumbu baik 0-45.
        "ex-msp-02-05-007": "7; 18.4211; 77.7778; 15.5556",
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    output.mkdir(parents=True, exist_ok=True)
    blue = "#245ba8"
    orange = "#d97706"

    years = [row[1] for row in ATTENDANCE]
    values = [row[2] for row in ATTENDANCE]

    # Chart 1: time-series plot of theme park attendance, vertical axis
    # starting at zero (principle on hlm. 30).
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.plot(years, values, color=blue, linewidth=2.2, marker="o",
            markersize=7, markerfacecolor=orange, markeredgecolor=blue, zorder=3)
    for x, y in zip(years, values):
        ax.annotate(f"{y}", (x, y), textcoords="offset points",
                    xytext=(0, 10), ha="center", fontsize=10, fontweight="bold")
    ax.set(
        xlabel="Year (Since 2000)",
        ylabel="Attendance (in millions)",
        xticks=years,
        xticklabels=[str(row[0]) for row in ATTENDANCE],
        ylim=(0, 360),
        yticks=range(0, 361, 60),
    )
    ax.grid(axis="both", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.set_title(
        "Pengunjung taman hiburan AS 2000–2005 (sumbu tegak mulai nol)",
        pad=10, fontsize=13, fontweight="bold",
    )
    fig.savefig(output / "deret-waktu-pengunjung.png", dpi=160)
    plt.close(fig)

    # Chart 2: the same data on a truncated axis (316-336, as drawn on
    # hlm. 29) versus an axis starting at zero (hlm. 34 principle).
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5), layout="constrained")
    for ax, (lo, hi), title in (
        (axes[0], (SOURCE_AXIS_MIN, SOURCE_AXIS_MAX),
         "Sumbu terpotong 316–336\n(seperti gambar sumber hlm. 29)"),
        (axes[1], (0, 360), "Sumbu mulai nol\n(penyajian yang baik)"),
    ):
        ax.plot(years, values, color=blue, linewidth=2.2, marker="o",
                markersize=6, markerfacecolor=orange, markeredgecolor=blue, zorder=3)
        ax.set(
            xlabel="Year (Since 2000)",
            ylabel="Attendance (in millions)",
            xticks=years,
            ylim=(lo, hi),
        )
        ax.grid(axis="both", linestyle="--", alpha=0.35)
        ax.set_axisbelow(True)
        ax.set_title(title, pad=8, fontsize=12, fontweight="bold")
    axes[0].set_yticks(range(316, 337, 4))
    axes[1].set_yticks(range(0, 361, 60))
    fig.savefig(output / "sumbu-terpotong-vs-nol.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Verify results and optionally regenerate the lesson charts."
    )
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify()))
    if args.render_charts:
        render_charts()
