import argparse
import json
from fractions import Fraction
from pathlib import Path


# hlm. 8: ordered arrays of college-student ages.
DAY_AGES = (16, 17, 17, 18, 18, 18, 19, 19, 20, 20, 21, 22, 22, 25, 27, 32, 38, 42)
NIGHT_AGES = (18, 18, 19, 19, 20, 21, 23, 28, 32, 33, 41, 45)

# hlm. 11: daily high temperatures on 20 randomly selected winter days
# (insulation manufacturer example), in the order printed by the source.
INSULATION_TEMPS = (
    24, 35, 17, 21, 24, 37, 26, 46, 58, 30,
    32, 13, 12, 38, 41, 43, 44, 27, 53, 27,
)
# hlm. 12-13: 5 classes, width 10, boundaries 10, 20, 30, 40, 50, 60.
CLASS_BOUNDARIES = (10, 20, 30, 40, 50, 60)

# Latihan Bagian II (blueprint): waktu pengiriman 20 pesanan e-commerce (jam),
# dalam urutan mentah seperti dicatat tim QC.
DELIVERY_HOURS = (
    8, 15, 22, 31, 12, 40, 18, 27, 35, 9,
    24, 29, 33, 14, 38, 21, 26, 44, 17, 30,
)
# 5 kelas, lebar 10, batas 0, 10, 20, 30, 40, 50.
DELIVERY_BOUNDARIES = (0, 10, 20, 30, 40, 50)


def stem_leaf(data):
    """Return {stem: [leaves]} using tens as stem and units as leaf."""
    groups = {}
    for value in sorted(data):
        stem, leaf = divmod(value, 10)
        groups.setdefault(stem, []).append(leaf)
    return groups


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
                "cumulative_freq": cumulative,
                "cumulative_percent": Fraction(100 * cumulative, len(data)),
            }
        )
    assert sum(row["freq"] for row in rows) == len(data)
    assert sum(row["relative"] for row in rows) == 1
    return rows


def formatted(values):
    return ", ".join(f"{float(value):g}" for value in values)


def verify():
    # hlm. 8 anchors: both arrays are already in rank order.
    assert tuple(sorted(DAY_AGES)) == DAY_AGES
    assert tuple(sorted(NIGHT_AGES)) == NIGHT_AGES
    day_range = max(DAY_AGES) - min(DAY_AGES)

    # hlm. 9 anchors: stem 1 leaves for day / night students.
    day_stems = stem_leaf(DAY_AGES)
    night_stems = stem_leaf(NIGHT_AGES)
    assert day_stems[1] == [6, 7, 7, 8, 8, 8, 9, 9]
    assert night_stems[1] == [8, 8, 9, 9]

    # hlm. 12 anchors: sorted insulation data, range, width, midpoints.
    assert sorted(INSULATION_TEMPS) == [
        12, 13, 17, 21, 24, 24, 26, 27, 27, 30,
        32, 35, 37, 38, 41, 43, 44, 46, 53, 58,
    ]
    data_range = max(INSULATION_TEMPS) - min(INSULATION_TEMPS)
    assert data_range == 46
    raw_width = Fraction(data_range, 5)
    assert raw_width == Fraction(46, 5)
    width = -(-raw_width.numerator // raw_width.denominator)  # round up
    assert width == 10

    # hlm. 13 anchors: the full frequency table.
    rows = class_table(INSULATION_TEMPS, CLASS_BOUNDARIES)
    assert [row["freq"] for row in rows] == [3, 6, 5, 4, 2]
    assert [row["midpoint"] for row in rows] == [15, 25, 35, 45, 55]
    assert [row["relative"] for row in rows] == [
        Fraction(3, 20), Fraction(6, 20), Fraction(5, 20),
        Fraction(4, 20), Fraction(2, 20),
    ]
    assert [row["cumulative_freq"] for row in rows] == [3, 9, 14, 18, 20]

    # Soal 003 (isian): width for min 5, max 45, 8 classes.
    soal_width = Fraction(45 - 5, 8)
    assert soal_width == 5

    # Latihan Bagian II (blueprint): waktu pengiriman 20 pesanan.
    assert sorted(DELIVERY_HOURS) == [
        8, 9, 12, 14, 15, 17, 18, 21, 22, 24,
        26, 27, 29, 30, 31, 33, 35, 38, 40, 44,
    ]
    delivery_range = max(DELIVERY_HOURS) - min(DELIVERY_HOURS)
    assert delivery_range == 36
    delivery_raw_width = Fraction(delivery_range, 5)
    assert delivery_raw_width == Fraction(36, 5)
    # 7,2 dibulatkan ke atas ke bilangan rapi terdekat (kelipatan 10) -> 10.
    delivery_width = -(-delivery_raw_width.numerator // (delivery_raw_width.denominator * 10)) * 10
    assert delivery_width == 10
    delivery_rows = class_table(DELIVERY_HOURS, DELIVERY_BOUNDARIES)
    assert [row["freq"] for row in delivery_rows] == [2, 5, 6, 5, 2]
    assert [row["midpoint"] for row in delivery_rows] == [5, 15, 25, 35, 45]
    assert [row["relative"] for row in delivery_rows] == [
        Fraction(2, 20), Fraction(5, 20), Fraction(6, 20),
        Fraction(5, 20), Fraction(2, 20),
    ]
    assert [row["cumulative_freq"] for row in delivery_rows] == [2, 7, 13, 18, 20]
    assert delivery_rows[2]["cumulative_percent"] == 65

    return {
        # Contoh 1 (mudah): range of the day-student ordered array.
        "ex-msp-02-02-001": formatted((day_range,)),
        # Contoh 2 (sedang): leaves on stem 1, day then night.
        "ex-msp-02-02-002": formatted((len(day_stems[1]), len(night_stems[1]))),
        # Contoh 3 (sedang): frequency and relative frequency of class 20-<30.
        "ex-msp-02-02-003": formatted((rows[1]["freq"], rows[1]["relative"])),
        # Contoh 4 (ujian): cumulative frequency and percent below 40.
        "ex-msp-02-02-004": formatted(
            (rows[2]["cumulative_freq"], rows[2]["cumulative_percent"])
        ),
        "msp-02-02-003": formatted((soal_width,)),
        # Soal 005 (isian): cumulative percent below 30 degrees.
        "msp-02-02-005": formatted((rows[1]["cumulative_percent"],)),
        # Latihan Bagian II (blueprint): rentang & lebar kelas; frekuensi &
        # relatif kelas 20-<30; kumulatif & persen di bawah 30 jam.
        "ex-msp-02-02-007": (
            f"{formatted((delivery_range, delivery_width))}; "
            f"{formatted((delivery_rows[2]['freq'], delivery_rows[2]['relative']))}; "
            f"{formatted((delivery_rows[2]['cumulative_freq'], delivery_rows[2]['cumulative_percent']))}"
        ),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    output.mkdir(parents=True, exist_ok=True)
    blue = "#245ba8"

    rows = class_table(INSULATION_TEMPS, CLASS_BOUNDARIES)
    labels = [f"{row['lower']}–<{row['upper']}" for row in rows]
    freqs = [row["freq"] for row in rows]

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    bars = ax.bar(labels, freqs, color=blue, width=0.55)
    ax.bar_label(bars, fmt="%d", padding=3, fontsize=11, fontweight="bold")
    ax.set(
        xlabel="Kelas suhu tertinggi harian",
        ylabel="Frekuensi (hari)",
        ylim=(0, max(freqs) + 1.2),
        yticks=range(0, max(freqs) + 2),
    )
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.set_title(
        "Frekuensi kelas suhu 20 hari musim dingin", pad=10, fontsize=13, fontweight="bold"
    )
    fig.savefig(output / "distribusi-frekuensi-suhu-kelas.png", dpi=160)
    plt.close(fig)

    day_stems = stem_leaf(DAY_AGES)
    night_stems = stem_leaf(NIGHT_AGES)
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.axis("off")
    lines = ["Batang | Daun (mahasiswa siang)        Batang | Daun (mahasiswa malam)"]
    for stem in sorted(set(day_stems) | set(night_stems)):
        day_leaves = "".join(str(leaf) for leaf in day_stems.get(stem, []))
        night_leaves = "".join(str(leaf) for leaf in night_stems.get(stem, []))
        lines.append(f"  {stem}    | {day_leaves:<28}  {stem}    | {night_leaves}")
    ax.text(
        0.02,
        0.92,
        "\n".join(lines),
        family="monospace",
        fontsize=12,
        va="top",
        ha="left",
        transform=ax.transAxes,
    )
    ax.set_title(
        "Diagram batang-daun usia mahasiswa (hlm. 9)", pad=10, fontsize=13, fontweight="bold"
    )
    fig.savefig(output / "batang-daun-usia-mahasiswa.png", dpi=160)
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
