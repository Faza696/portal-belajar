import argparse
import json
from fractions import Fraction
from pathlib import Path


# hlm. 11: daily high temperatures on 20 randomly selected winter days
# (insulation manufacturer example), in the order printed by the source.
INSULATION_TEMPS = (
    24, 35, 17, 21, 24, 37, 26, 46, 58, 30,
    32, 13, 12, 38, 41, 43, 44, 27, 53, 27,
)
# hlm. 12-13 / 15 / 19: 5 classes, width 10, boundaries 10, 20, 30, 40, 50, 60.
CLASS_BOUNDARIES = (10, 20, 30, 40, 50, 60)

# Latihan Bagian II (blueprint): waktu pengiriman 20 pesanan e-commerce (jam),
# data yang sama dengan Latihan Bagian II subbab 2.2, dalam urutan mentah.
DELIVERY_HOURS = (
    8, 15, 22, 31, 12, 40, 18, 27, 35, 9,
    24, 29, 33, 14, 38, 21, 26, 44, 17, 30,
)
# 5 kelas, lebar 10, batas 0, 10, 20, 30, 40, 50.
DELIVERY_BOUNDARIES = (0, 10, 20, 30, 40, 50)


def class_table(data, boundaries):
    """Count data into [lower, upper) classes; return rows of exact values."""
    rows = []
    cumulative = 0
    for lower, upper in zip(boundaries, boundaries[1:]):
        freq = sum(1 for value in data if lower <= value < upper)
        cumulative += freq
        rows.append(
            {
                "lower": lower,
                "upper": upper,
                "midpoint": Fraction(lower + upper, 2),
                "freq": freq,
                "relative": Fraction(freq, len(data)),
                "percent": Fraction(100 * freq, len(data)),
                "cumulative_freq": cumulative,
                "cumulative_percent": Fraction(100 * cumulative, len(data)),
            }
        )
    assert sum(row["freq"] for row in rows) == len(data)
    assert sum(row["relative"] for row in rows) == 1
    assert sum(row["percent"] for row in rows) == 100
    return rows


def less_than_ogive_points(rows, boundaries):
    """Ogive points (hlm. 20): % less than each lower boundary, plus 100% at top."""
    points = [(boundaries[0], Fraction(0))]
    for row in rows:
        points.append((row["upper"], row["cumulative_percent"]))
    return points


def greater_than_points(less_points):
    """Derived complement: % greater than or equal to each boundary."""
    return [(x, Fraction(100) - pct) for x, pct in less_points]


def formatted(values):
    return ", ".join(f"{float(value):g}" for value in values)


def verify():
    rows = class_table(INSULATION_TEMPS, CLASS_BOUNDARIES)

    # hlm. 15 / 19 anchors: the full frequency table behind the graphs.
    assert [row["freq"] for row in rows] == [3, 6, 5, 4, 2]
    assert [row["midpoint"] for row in rows] == [15, 25, 35, 45, 55]
    assert [row["relative"] for row in rows] == [
        Fraction(3, 20), Fraction(6, 20), Fraction(5, 20),
        Fraction(4, 20), Fraction(2, 20),
    ]
    assert [row["percent"] for row in rows] == [15, 30, 25, 20, 10]

    # Histogram anchors (hlm. 14-15): tallest bar is class 20-<30.
    tallest = max(rows, key=lambda row: row["freq"])
    assert (tallest["lower"], tallest["upper"]) == (20, 30)
    assert tallest["freq"] == 6 and tallest["percent"] == 30

    # Polygon anchors (hlm. 18-19): points at midpoints, frequency heights.
    polygon = [(row["midpoint"], row["freq"], row["percent"]) for row in rows]
    assert polygon == [
        (15, 3, 15), (25, 6, 30), (35, 5, 25), (45, 4, 20), (55, 2, 10),
    ]

    # Ogive anchors (hlm. 20): % less than lower boundary 10..60.
    less = less_than_ogive_points(rows, CLASS_BOUNDARIES)
    assert less == [
        (10, 0), (20, 15), (30, 45), (40, 70), (50, 90), (60, 100),
    ]
    greater = greater_than_points(less)
    assert greater == [
        (10, 100), (20, 85), (30, 55), (40, 30), (50, 10), (60, 0),
    ]

    less_by_boundary = dict(less)
    # Contoh 3 (sedang): % and count below 40 degrees.
    below40_pct = less_by_boundary[40]
    below40_count = rows[2]["cumulative_freq"]
    assert below40_pct == 70 and below40_count == 14

    # Contoh 4 (ujian): % and count at 40 degrees or more (ogive complement).
    at_least40_pct = Fraction(100) - below40_pct
    at_least40_count = len(INSULATION_TEMPS) - below40_count
    assert at_least40_pct == 30 and at_least40_count == 6

    # Soal 003 (isian): cumulative percent below 30 degrees.
    below30_pct = less_by_boundary[30]
    assert below30_pct == 45

    # Soal 005 (isian): percent between 20 (incl.) and 40 (excl.) degrees.
    between20_40 = less_by_boundary[40] - less_by_boundary[20]
    assert between20_40 == 55

    # Latihan Bagian II (blueprint): waktu pengiriman 20 pesanan.
    assert sorted(DELIVERY_HOURS) == [
        8, 9, 12, 14, 15, 17, 18, 21, 22, 24,
        26, 27, 29, 30, 31, 33, 35, 38, 40, 44,
    ]
    delivery_rows = class_table(DELIVERY_HOURS, DELIVERY_BOUNDARIES)
    assert [row["freq"] for row in delivery_rows] == [2, 5, 6, 5, 2]
    assert [row["midpoint"] for row in delivery_rows] == [5, 15, 25, 35, 45]
    assert [row["percent"] for row in delivery_rows] == [10, 25, 30, 25, 10]

    # (a) Tallest histogram bar: class 20-<30 hours.
    delivery_tallest = max(delivery_rows, key=lambda row: row["freq"])
    assert (delivery_tallest["lower"], delivery_tallest["upper"]) == (20, 30)
    assert delivery_tallest["freq"] == 6 and delivery_tallest["percent"] == 30

    # (b) Polygon point of class 30-<40: midpoint 35, frequency 5.
    assert delivery_rows[3]["midpoint"] == 35 and delivery_rows[3]["freq"] == 5

    # (c)-(e) Delivery ogive: % less than lower boundary 0..50.
    delivery_less = less_than_ogive_points(delivery_rows, DELIVERY_BOUNDARIES)
    assert delivery_less == [
        (0, 0), (10, 10), (20, 35), (30, 65), (40, 90), (50, 100),
    ]
    delivery_by_boundary = dict(delivery_less)
    delivery_below30_pct = delivery_by_boundary[30]
    delivery_below30_count = delivery_rows[2]["cumulative_freq"]
    assert delivery_below30_pct == 65 and delivery_below30_count == 13
    delivery_at_least40_pct = Fraction(100) - delivery_by_boundary[40]
    delivery_at_least40_count = len(DELIVERY_HOURS) - delivery_rows[3]["cumulative_freq"]
    assert delivery_at_least40_pct == 10 and delivery_at_least40_count == 2
    delivery_between20_40 = delivery_by_boundary[40] - delivery_by_boundary[20]
    delivery_between20_40_count = (
        delivery_rows[3]["cumulative_freq"] - delivery_rows[1]["cumulative_freq"]
    )
    assert delivery_between20_40 == 55 and delivery_between20_40_count == 11

    return {
        # Contoh 1 (mudah): tallest histogram bar, frequency and percent.
        "ex-msp-02-03-001": formatted((tallest["freq"], tallest["percent"])),
        # Contoh 2 (sedang): polygon point of class 30-<40 (midpoint, frequency).
        "ex-msp-02-03-002": formatted((rows[2]["midpoint"], rows[2]["freq"])),
        # Contoh 3 (sedang): ogive % less than 40 and its day count.
        "ex-msp-02-03-003": formatted((below40_pct, below40_count)),
        # Contoh 4 (ujian): % and count at 40 degrees or more.
        "ex-msp-02-03-004": formatted((at_least40_pct, at_least40_count)),
        "msp-02-03-003": formatted((below30_pct,)),
        "msp-02-03-005": formatted((between20_40,)),
        # Latihan Bagian II (blueprint): batang tertinggi (frekuensi & %);
        # titik poligon kelas 30-<40; ogive < 30 jam (% & cacah);
        # komplemen >= 40 jam (% & cacah); antara 20 dan 40 jam (% & cacah).
        "ex-msp-02-03-007": (
            f"{formatted((delivery_tallest['freq'], delivery_tallest['percent']))}; "
            f"{formatted((delivery_rows[3]['midpoint'], delivery_rows[3]['freq']))}; "
            f"{formatted((delivery_below30_pct, delivery_below30_count))}; "
            f"{formatted((delivery_at_least40_pct, delivery_at_least40_count))}; "
            f"{formatted((delivery_between20_40, delivery_between20_40_count))}"
        ),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    output.mkdir(parents=True, exist_ok=True)
    blue = "#245ba8"
    orange = "#d97706"

    rows = class_table(INSULATION_TEMPS, CLASS_BOUNDARIES)
    boundaries = list(CLASS_BOUNDARIES)
    freqs = [row["freq"] for row in rows]
    midpoints = [float(row["midpoint"]) for row in rows]

    # Chart 1: histogram (adjacent bars on class boundaries) + frequency polygon.
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    bars = ax.bar(
        midpoints, freqs, width=10, color=blue, alpha=0.55,
        edgecolor="white", linewidth=1.2,
    )
    ax.bar_label(bars, fmt="%d", padding=3, fontsize=11, fontweight="bold")
    poly_x = [5] + midpoints + [65]
    poly_y = [0] + freqs + [0]
    ax.plot(poly_x, poly_y, color=orange, marker="o", linewidth=2.2,
            markersize=6, label="Poligon frekuensi (titik tengah kelas)")
    ax.set(
        xlabel="Suhu tertinggi harian (tepi kelas 10–60; titik tengah 15, 25, 35, 45, 55)",
        ylabel="Frekuensi (hari)",
        xlim=(0, 70),
        ylim=(0, max(freqs) + 1.2),
        xticks=boundaries,
        yticks=range(0, max(freqs) + 2),
    )
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", fontsize=10)
    ax.set_title(
        "Histogram dan poligon frekuensi suhu 20 hari musim dingin",
        pad=10, fontsize=13, fontweight="bold",
    )
    fig.savefig(output / "histogram-poligon-suhu.png", dpi=160)
    plt.close(fig)

    # Chart 2: ogive less-than (source) and greater-than (derived complement).
    less = less_than_ogive_points(rows, CLASS_BOUNDARIES)
    greater = greater_than_points(less)
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.plot(
        [x for x, _ in less], [float(p) for _, p in less],
        color=blue, marker="o", linewidth=2.2, markersize=6,
        label="Ogive kurang dari (% < batas bawah)",
    )
    ax.plot(
        [x for x, _ in greater], [float(p) for _, p in greater],
        color=orange, marker="s", linewidth=2.2, markersize=6,
        label="Kumulatif lebih dari (% ≥ batas bawah, turunan komplemen)",
    )
    for x, p in less:
        offset = (0, -16) if x == 30 else (0, 8)
        ax.annotate(f"{float(p):g}", (x, float(p)), textcoords="offset points",
                    xytext=offset, ha="center", fontsize=10, fontweight="bold")
    ax.set(
        xlabel="Batas kelas suhu tertinggi harian",
        ylabel="Persentase kumulatif (%)",
        xlim=(5, 65),
        ylim=(0, 112),
        xticks=boundaries,
        yticks=range(0, 101, 20),
    )
    ax.grid(axis="both", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.legend(loc="center right", fontsize=10)
    ax.set_title(
        "Ogive suhu 20 hari musim dingin (kurang dari dan lebih dari)",
        pad=10, fontsize=13, fontweight="bold",
    )
    fig.savefig(output / "ogive-suhu-kurang-lebih.png", dpi=160)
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
