import argparse
import json
from fractions import Fraction
from pathlib import Path


# hlm. 22: contingency table "Importance of Brand Name" by gender.
# Rows: More / Equal or Less. Columns: Male / Female.
CELLS = {
    ("More", "Male"): 450,
    ("More", "Female"): 300,
    ("Equal or Less", "Male"): 3300,
    ("Equal or Less", "Female"): 3450,
}
ROW_LABELS = ("More", "Equal or Less")
COL_LABELS = ("Male", "Female")

# hlm. 25: scatter example, (volume per day, cost per day), 9 paired observations.
SCATTER = (
    (23, 125), (26, 140), (29, 146), (33, 160), (38, 167),
    (42, 170), (50, 188), (55, 195), (60, 200),
)

# Latihan Bagian II (blueprint): QC e-commerce, 200 pesanan disilangkan
# menurut kurir (Reguler/Ekspres) dan status pengiriman (Tepat waktu/Terlambat).
QC_CELLS = {
    ("Reguler", "Tepat waktu"): 84,
    ("Reguler", "Terlambat"): 36,
    ("Ekspres", "Tepat waktu"): 72,
    ("Ekspres", "Terlambat"): 8,
}
QC_ROWS = ("Reguler", "Ekspres")
QC_COLS = ("Tepat waktu", "Terlambat")


def contingency():
    row_totals = {r: sum(CELLS[(r, c)] for c in COL_LABELS) for r in ROW_LABELS}
    col_totals = {c: sum(CELLS[(r, c)] for r in ROW_LABELS) for c in COL_LABELS}
    grand = sum(CELLS.values())
    assert sum(row_totals.values()) == grand == sum(col_totals.values())
    return row_totals, col_totals, grand


def pct(part, whole):
    return Fraction(100 * part, whole)


def formatted(values):
    return ", ".join(f"{float(value):g}" for value in values)


def verify():
    row_totals, col_totals, grand = contingency()

    # hlm. 22 anchors: the printed table itself.
    assert row_totals == {"More": 750, "Equal or Less": 6750}
    assert col_totals == {"Male": 3750, "Female": 3750}
    assert grand == 7500

    # Row percentages (share within each answer row).
    row_pct = {(r, c): pct(CELLS[(r, c)], row_totals[r]) for r in ROW_LABELS for c in COL_LABELS}
    assert row_pct[("More", "Male")] == 60
    assert row_pct[("More", "Female")] == 40
    assert row_pct[("Equal or Less", "Male")] == Fraction(440, 9)    # 48.888...
    assert row_pct[("Equal or Less", "Female")] == Fraction(460, 9)  # 51.111...

    # Column percentages (share within each gender column).
    col_pct = {(r, c): pct(CELLS[(r, c)], col_totals[c]) for r in ROW_LABELS for c in COL_LABELS}
    assert col_pct[("More", "Male")] == 12
    assert col_pct[("More", "Female")] == 8
    assert col_pct[("Equal or Less", "Male")] == 88
    assert col_pct[("Equal or Less", "Female")] == 92

    # Total percentages (share of all 7500 respondents).
    tot_pct = {(r, c): pct(v, grand) for (r, c), v in CELLS.items()}
    assert tot_pct == {
        ("More", "Male"): 6, ("More", "Female"): 4,
        ("Equal or Less", "Male"): 44, ("Equal or Less", "Female"): 46,
    }
    assert sum(tot_pct.values()) == 100

    # Contoh 1 (mudah): cell Male-More and the grand total.
    ex1_cell = CELLS[("More", "Male")]
    assert ex1_cell == 450 and grand == 7500

    # Contoh 2 (sedang): column percent of Female answering More.
    ex2 = col_pct[("More", "Female")]
    assert ex2 == 8

    # Contoh 3 (sedang): row percent of Male within the More row.
    ex3 = row_pct[("More", "Male")]
    assert ex3 == 60

    # Contoh 4 (ujian): total percent Female & Equal or Less, plus the
    # column-percent gap for More between Male and Female (percentage points).
    ex4_tot = tot_pct[("Equal or Less", "Female")]
    ex4_gap = col_pct[("More", "Male")] - col_pct[("More", "Female")]
    assert ex4_tot == 46 and ex4_gap == 4

    # Soal 003 (isian): column percent of Male answering Equal or Less.
    s3 = col_pct[("Equal or Less", "Male")]
    assert s3 == 88

    # Soal 005 (isian): row percent of Female within Equal or Less, 4 decimals.
    s5 = row_pct[("Equal or Less", "Female")]
    assert abs(float(s5) - 51.1111) < 0.0001

    # Scatter anchors (hlm. 25): cost rises with volume; endpoint readings.
    assert len(SCATTER) == 9
    assert SCATTER[0] == (23, 125) and SCATTER[-1] == (60, 200)
    assert dict(SCATTER)[50] == 188
    costs = [c for _, c in SCATTER]
    volumes = [v for v, _ in SCATTER]
    assert costs == sorted(costs) and volumes == sorted(volumes)
    assert max(costs) - min(costs) == 75

    # Latihan Bagian II (blueprint): QC e-commerce 200 pesanan.
    qc_row_totals = {r: sum(QC_CELLS[(r, c)] for c in QC_COLS) for r in QC_ROWS}
    qc_col_totals = {c: sum(QC_CELLS[(r, c)] for r in QC_ROWS) for c in QC_COLS}
    qc_grand = sum(QC_CELLS.values())
    assert qc_row_totals == {"Reguler": 120, "Ekspres": 80}
    assert qc_col_totals == {"Tepat waktu": 156, "Terlambat": 44}
    assert qc_grand == 200
    # (a) persen baris terlambat Reguler, (b) persen baris terlambat Ekspres,
    # (c) selisih poin persen, (d) persen kolom Reguler di antara terlambat,
    # (e) persen total tepat waktu.
    qc_a = pct(QC_CELLS[("Reguler", "Terlambat")], qc_row_totals["Reguler"])
    qc_b = pct(QC_CELLS[("Ekspres", "Terlambat")], qc_row_totals["Ekspres"])
    qc_c = qc_a - qc_b
    qc_d = pct(QC_CELLS[("Reguler", "Terlambat")], qc_col_totals["Terlambat"])
    qc_e = pct(qc_col_totals["Tepat waktu"], qc_grand)
    assert qc_a == 30 and qc_b == 10 and qc_c == 20 and qc_e == 78
    assert qc_d == Fraction(900, 11)  # 81.8181...
    assert abs(float(qc_d) - 81.8182) < 0.0001

    return {
        # Contoh 1 (mudah): Male-More cell and grand total respondents.
        "ex-msp-02-04-001": formatted((ex1_cell, grand)),
        # Contoh 2 (sedang): column percent, Female answering More.
        "ex-msp-02-04-002": formatted((ex2,)),
        # Contoh 3 (sedang): row percent, Male within More row.
        "ex-msp-02-04-003": formatted((ex3,)),
        # Contoh 4 (ujian): total percent Female & Equal or Less; More gap (pp).
        "ex-msp-02-04-004": formatted((ex4_tot, ex4_gap)),
        "msp-02-04-003": formatted((s3,)),
        "msp-02-04-005": "51.1111",
        # Latihan Bagian II (blueprint): QC e-commerce — persen baris terlambat
        # Reguler; Ekspres; selisih poin persen; persen kolom Reguler di antara
        # terlambat (4 desimal); persen total tepat waktu.
        "ex-msp-02-04-007": (
            f"{formatted((qc_a,))}; {formatted((qc_b,))}; {formatted((qc_c,))}; "
            f"{float(qc_d):.4f}; {formatted((qc_e,))}"
        ),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    output = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    output.mkdir(parents=True, exist_ok=True)
    blue = "#245ba8"
    orange = "#d97706"

    # Chart 1: side-by-side bar chart of the hlm. 22 contingency table (hlm. 23).
    groups = ["More", "Less or Equal"]
    male = [CELLS[("More", "Male")], CELLS[("Equal or Less", "Male")]]
    female = [CELLS[("More", "Female")], CELLS[("Equal or Less", "Female")]]
    x = np.arange(len(groups))
    width = 0.36
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    bars_m = ax.bar(x - width / 2, male, width, color=blue, alpha=0.8, label="Male")
    bars_f = ax.bar(x + width / 2, female, width, color=orange, alpha=0.85, label="Female")
    ax.bar_label(bars_m, fmt="%d", padding=3, fontsize=11, fontweight="bold")
    ax.bar_label(bars_f, fmt="%d", padding=3, fontsize=11, fontweight="bold")
    ax.set(
        xlabel="Response (Importance of Brand Name)",
        ylabel="Number of Responses",
        xticks=x,
        xticklabels=groups,
        ylim=(0, 4000),
        yticks=range(0, 4001, 500),
    )
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", fontsize=10)
    ax.set_title(
        "Kepentingan merek menurut jenis kelamin",
        pad=10, fontsize=13, fontweight="bold",
    )
    fig.savefig(output / "kontingensi-batang-berdampingan.png", dpi=160)
    plt.close(fig)

    # Chart 2: scatter plot volume per day vs cost per day (hlm. 25).
    volumes = [v for v, _ in SCATTER]
    costs = [c for _, c in SCATTER]
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.scatter(volumes, costs, color=blue, s=70, zorder=3)
    for v, c in SCATTER:
        ax.annotate(f"({v}, {c})", (v, c), textcoords="offset points",
                    xytext=(6, 6), fontsize=9)
    ax.set(
        xlabel="Volume per Day",
        ylabel="Cost per Day",
        xlim=(20, 65),
        ylim=(100, 220),
        xticks=range(20, 71, 10),
        yticks=range(100, 251, 50),
    )
    ax.grid(axis="both", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    ax.set_title(
        "Diagram pencar: biaya per hari terhadap volume produksi per hari",
        pad=10, fontsize=13, fontweight="bold",
    )
    fig.savefig(output / "pencar-volume-biaya.png", dpi=160)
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
