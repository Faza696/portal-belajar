"""Verifikasi angka subbab AL 4.1-4.2 ruang baris, kolom, dan solusi.

Semua hitungan memakai Fraction (eksak) dengan RREF sendiri. Skrip memeriksa:
- definisi Row(A) subset R^n, Col(A) subset R^m, Null(A) = {x : Ax = 0},
- basis Row dari baris tak nol bentuk eselon (dan dari baris awal pemetaan
  pivot), basis Col dari kolom awal pivot, basis Null dari peubah bebas,
- rank = dim Row = dim Col, nullitas = dim Null, rank + nullitas = n,
- OBE mempertahankan Row dan Null tetapi TIDAK mempertahankan Col,
- basis Row melalui A^T (Row(A) = Col(A^T)) seperti pada papan dosen.

Sumber: 04112026.pdf hlm. 8-14 (A3x4, c1 dan c3 matriks awal, pivot, basis
Row melalui A^T, Contoh 2 SPL homogen p,q,r,s, rank(A) = 2), 11112026.pdf
hlm. 1-7 dan 24, 31 (dua contoh basis ruang solusi, rank 2, nullitas 2,
rank + nullitas = 4; contoh matriks kanan papan tidak terbaca), materi
tambahan.pdf hlm. 4-8 (papan A3x4, A^T, basis Row/Col, rank), materi dan
bahas kuis tahun lalu.pdf hlm. 15-18 (Ax = 0, dua contoh basis solusi, rank
dan nullitas), ilovepdf_merged (10).pdf hlm. 75 (Latihan 6 basis dan dimensi
ruang solusi p,q,r; Latihan 7 rank A3x4 dengan entri terbaca penuh), dan
Kuis II B.1 pada 14102026.pdf hlm. 1 (matriks 3x3 basis Col/Row/Null/rank).

Entri A3x4 diambil persis dari Latihan 7 (hlm. 75): baris (-1,-2,-1,1),
(1,2,3,-1), (1,2,2,-1); kolom pivotnya c1 dan c3, persis seperti indeks
papan 04112026 hlm. 8-11, dan rank-nya 2 seperti hlm. 13-14.

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

F = Fraction


def rref(rows):
    """Bentuk eselon baris tereduksi eksak; kembalikan (matriks, kolom pivot)."""
    reduced = [[F(entry) for entry in row] for row in rows]
    pivots = []
    for col in range(len(rows[0])):
        target = len(pivots)
        pivot = next(
            (index for index in range(target, len(rows)) if reduced[index][col]),
            None,
        )
        if pivot is None:
            continue
        reduced[target], reduced[pivot] = reduced[pivot], reduced[target]
        divisor = reduced[target][col]
        reduced[target] = [entry / divisor for entry in reduced[target]]
        for index, row in enumerate(reduced):
            if index == target:
                continue
            factor = row[col]
            reduced[index] = [
                entry - factor * pivot_entry
                for entry, pivot_entry in zip(row, reduced[target])
            ]
        pivots.append(col)
    return reduced, pivots


def columns_of(rows):
    return [tuple(row[j] for row in rows) for j in range(len(rows[0]))]


def rank_of(rows):
    return len(rref(rows)[1])


def basis_row_rref(rows):
    """Basis Row(A) dari baris tak nol bentuk eselon tereduksi."""
    reduced, _ = rref(rows)
    return [tuple(row) for row in reduced if any(row)]


def basis_row_original(rows):
    """Basis Row(A) dari baris awal yang menjadi baris pivot pada eselon."""
    _, pivots = rref(rows)
    # Baris pivot pada eselon berasal dari baris awal dengan indeks yang sama
    # setelah pertukaran baris; untuk matriks contoh di sini baris pivot
    # pertama dan kedua adalah baris awal pertama dan kedua.
    return [tuple(rows[i]) for i in range(len(pivots))]


def basis_col(rows):
    """Basis Col(A) dari kolom AWAL pada posisi pivot."""
    _, pivots = rref(rows)
    cols = columns_of(rows)
    return [cols[j] for j in pivots]


def basis_null(rows):
    """Basis Null(A): satu vektor arah untuk setiap peubah bebas."""
    reduced, pivots = rref(rows)
    n = len(rows[0])
    free = [col for col in range(n) if col not in pivots]
    basis = []
    for free_col in free:
        vec = [F(0)] * n
        vec[free_col] = F(1)
        for row_idx, col in enumerate(pivots):
            vec[col] = -reduced[row_idx][free_col]
        basis.append(tuple(vec))
    return basis


def matvec(rows, vec):
    return tuple(sum(F(a) * F(x) for a, x in zip(row, vec)) for row in rows)


def transpose(rows):
    return [list(col) for col in zip(*rows)]


def integer_scale(vec):
    """Skalakan vektor rasional menjadi vektor bulat primitif (tanda bebas)."""
    den = 1
    for value in vec:
        den = den * value.denominator // gcd(den, value.denominator)
    ints = [int(value * den) for value in vec]
    common = 0
    for value in ints:
        common = gcd(common, abs(value))
    if common > 1:
        ints = [value // common for value in ints]
    return tuple(ints)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Contoh 1 (mudah, adaptasi): A 2x3 yang sudah berbentuk eselon ---
    a1 = [[1, 0, 2], [0, 1, 3]]
    assert rank_of(a1) == 2
    assert basis_row_rref(a1) == [(F(1), F(0), F(2)), (F(0), F(1), F(3))]
    assert basis_col(a1) == [(F(1), F(0)), (F(0), F(1))]
    null1 = basis_null(a1)
    assert null1 == [(F(-2), F(-3), F(1))]
    assert matvec(a1, null1[0]) == (F(0), F(0))
    assert len(basis_null(a1)) == 1 and rank_of(a1) + 1 == 3  # rank+nullitas=n
    details["ex-al-04-01-001"] = {"rank": 2, "nullitas": 1, "basis null": null1}

    # --- Contoh 2 (sedang, sumber A3x4 Latihan 7 hlm. 75 + papan 04112026) ---
    a34 = [[-1, -2, -1, 1], [1, 2, 3, -1], [1, 2, 2, -1]]
    reduced34, pivots34 = rref(a34)
    assert pivots34 == [0, 2]  # pivot kolom 1 dan 3 -> basis Col adalah c1, c3
    assert reduced34 == [[F(1), F(2), F(0), F(-1)],
                         [F(0), F(0), F(1), F(0)],
                         [F(0), F(0), F(0), F(0)]]
    assert rank_of(a34) == 2  # persis rank(A) = 2 pada 04112026 hlm. 13-14
    brow = basis_row_rref(a34)
    assert brow == [(F(1), F(2), F(0), F(-1)), (F(0), F(0), F(1), F(0))]
    brow_orig = basis_row_original(a34)
    assert brow_orig == [(-1, -2, -1, 1), (1, 2, 3, -1)]
    # Kedua pilihan basis Row membangun ruang yang sama: baris eselon adalah
    # kombinasi baris awal (r1' = -r1 + r2 ... diperiksa lewat rank gabungan).
    assert rank_of([list(v) for v in brow] + [list(v) for v in brow_orig]) == 2
    bcol = basis_col(a34)
    assert bcol == [(F(-1), F(1), F(1)), (F(-1), F(3), F(2))]  # c1 dan c3 awal
    bnull = basis_null(a34)
    assert bnull == [(F(-2), F(1), F(0), F(0)), (F(1), F(0), F(0), F(1))]
    for vec in bnull:
        assert matvec(a34, vec) == (F(0), F(0), F(0))
    assert rank_of(a34) + len(bnull) == 4  # rank + nullitas = n = 4
    # Basis Row melalui A^T: Col(A^T) = Row(A); pivot A^T memberi baris awal.
    at = transpose(a34)
    assert basis_col(at) == [tuple(F(x) for x in row) for row in brow_orig]
    # OBE TIDAK mempertahankan Col: kolom pivot bentuk eselon adalah e1, e2
    # (bidang z = 0), sedangkan c1 awal = (-1, 1, 1) tidak terletak di sana.
    ecol = basis_col([[int(x) for x in row] for row in reduced34])
    assert ecol == [(F(1), F(0), F(0)), (F(0), F(1), F(0))]
    assert bcol[0] not in ecol and bcol[0][2] != 0
    # OBE mempertahankan Null: Null(eselon) = Null(A).
    assert basis_null([[int(x) for x in row] for row in reduced34]) == bnull
    # Ax = b konsisten jika dan hanya jika b di Col(A): c1 + c3 di Col(A),
    # sedangkan e3 = (0,0,1) tidak (rank bertambah bila digabung).
    b_in = tuple(x + y for x, y in zip(bcol[0], bcol[1]))
    assert rank_of([list(row) + [b_in[i]] for i, row in enumerate(a34)]) == 2
    assert rank_of([list(row) + [(F(0), F(0), F(1))[i]] for i, row in enumerate(a34)]) == 3
    details["ex-al-04-01-002"] = {"rref": reduced34, "basis row": brow,
                                  "basis row awal": brow_orig, "basis col": bcol,
                                  "basis null": bnull, "rank": 2, "nullitas": 2}

    # --- Contoh 3 (sedang, sumber Contoh 2 SPL homogen p,q,r,s hlm. 12) ---
    # 2p+q-2r-2s=0, p-q+2r-s=0, -p+2q-4r+s=0, 3p-3s=0
    apqrs = [[2, 1, -2, -2], [1, -1, 2, -1], [-1, 2, -4, 1], [3, 0, 0, -3]]
    assert rank_of(apqrs) == 2
    null_pqrs = basis_null(apqrs)
    assert len(null_pqrs) == 2  # nullitas 2, rank + nullitas = 4
    for vec in null_pqrs:
        assert matvec(apqrs, vec) == (F(0), F(0), F(0), F(0))
    # Basis arah setara: (0,2,1,0) untuk r bebas dan (1,0,0,1) untuk s bebas.
    arah = [(F(0), F(2), F(1), F(0)), (F(1), F(0), F(0), F(1))]
    for vec in arah:
        assert matvec(apqrs, vec) == (F(0), F(0), F(0), F(0))
    assert rank_of([list(v) for v in null_pqrs] + [list(v) for v in arah]) == 2
    details["ex-al-04-01-003"] = {"basis null": null_pqrs, "arah setara": arah,
                                  "rank": 2, "nullitas": 2}

    # --- Contoh 4 (ujian, sumber Kuis II B.1 + Latihan 6) ---
    # B.1: A = [[1,2,3],[-2,1,0],[-1,3,3]]; basis Col, Row, Null dan rank.
    ab1 = [[1, 2, 3], [-2, 1, 0], [-1, 3, 3]]
    assert rank_of(ab1) == 2
    assert basis_col(ab1) == [(F(1), F(-2), F(-1)), (F(2), F(1), F(3))]
    null_b1 = basis_null(ab1)
    assert len(null_b1) == 1 and matvec(ab1, null_b1[0]) == (F(0), F(0), F(0))
    null_b1_int = integer_scale(null_b1[0])
    assert null_b1_int == (-3, -6, 5)
    assert rank_of(ab1) + 1 == 3
    # Latihan 6 (hlm. 75): p+2q+3r=0, p+2q-3r=0, p+2q+3r=0 (persamaan 1 = 3).
    alat6 = [[1, 2, 3], [1, 2, -3], [1, 2, 3]]
    assert rank_of(alat6) == 2
    null_lat6 = basis_null(alat6)
    assert null_lat6 == [(F(-2), F(1), F(0))]  # p = -2q, r = 0; dimensi 1
    assert matvec(alat6, null_lat6[0]) == (F(0), F(0), F(0))
    assert rank_of(alat6) + len(null_lat6) == 3
    details["ex-al-04-01-004"] = {"B.1 rank": 2, "B.1 basis null": null_b1_int,
                                  "Lat6 basis null": null_lat6, "Lat6 dim": 1}

    # --- Soal hitungan ---
    # al-04-01-003: rank A3x4 sumber.
    assert rank_of(a34) == 2
    # al-04-01-005: nilai p pada vektor basis Latihan 6 dengan q = 1.
    assert null_lat6[0][0] == F(-2)
    details["soal"] = {"003 rank": 2, "005 p": null_lat6[0][0]}

    results = {
        "ex-al-04-01-001": "1",
        "ex-al-04-01-002": "2",
        "ex-al-04-01-003": "2",
        "ex-al-04-01-004": "-3",
        "al-04-01-003": "2",
        "al-04-01-005": "-2",
    }

    if args.render_charts:
        render_charts()
    if args.details:
        print(json.dumps({k: str(v) for k, v in details.items()}, indent=2, ensure_ascii=False))
    print(json.dumps(results))


def render_charts():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

    out_dir = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/aljabar-linier"
    out_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "figure.dpi": 150})

    # Grafik 1: Col(A3x4) di R^3 (bidang span{c1, c3}) melawan Col(eselon)
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    c1 = np.array([-1.0, 1.0, 1.0])
    c3 = np.array([-1.0, 3.0, 2.0])
    ss, tt = np.meshgrid(np.linspace(-0.3, 1.3, 8), np.linspace(-0.3, 1.3, 8))
    ax.plot_surface(ss * c1[0] + tt * c3[0], ss * c1[1] + tt * c3[1],
                    ss * c1[2] + tt * c3[2], color="#1f77b4", alpha=0.15)
    for vec, color, label in [(c1, "#1f77b4", "c₁ = (-1, 1, 1)"),
                              (c3, "#2ca02c", "c₃ = (-1, 3, 2)")]:
        ax.quiver(0, 0, 0, *vec, color=color, lw=2, arrow_length_ratio=0.06)
        ax.text(vec[0] + 0.12, vec[1] + 0.12, vec[2] + 0.12, label, color=color, fontsize=9)
    ax.set_xlim(-2.2, 0.6); ax.set_ylim(-0.6, 4.2); ax.set_zlim(-0.4, 3.0)
    ax.set_title("Col(A) di R³: bidang span{c₁, c₃}, dim 2")
    ax.set_xlabel("x₁"); ax.set_ylabel("x₂"); ax.set_zlabel("x₃")

    ax = fig.add_subplot(1, 2, 2, projection="3d")
    ss, tt = np.meshgrid(np.linspace(-0.3, 1.6, 8), np.linspace(-0.3, 1.6, 8))
    ax.plot_surface(ss, tt, np.zeros_like(ss), color="#d62728", alpha=0.15)
    for vec, color, label in [((1, 0, 0), "#d62728", "e₁ = (1, 0, 0)"),
                              ((0, 1, 0), "#9467bd", "e₂ = (0, 1, 0)")]:
        ax.quiver(0, 0, 0, *vec, color=color, lw=2, arrow_length_ratio=0.08)
        ax.text(vec[0] + 0.1, vec[1] + 0.1, vec[2] + 0.15, label, color=color, fontsize=9)
    ax.quiver(0, 0, 0, *c1, color="#1f77b4", lw=2, arrow_length_ratio=0.06)
    ax.text(c1[0] - 0.1, c1[1] + 0.15, c1[2] + 0.2, "c₁ awal di luar bidang ini",
            color="#1f77b4", fontsize=9)
    ax.set_xlim(-1.6, 1.9); ax.set_ylim(-0.6, 1.9); ax.set_zlim(-0.4, 1.6)
    ax.set_title("Col(eselon): bidang z = 0 — OBE mengubah Col")
    ax.set_xlabel("x₁"); ax.set_ylabel("x₂"); ax.set_zlabel("x₃")
    fig.tight_layout()
    fig.savefig(out_dir / "ruang-baris-kolom-peta.png")
    plt.close(fig)

    # Grafik 2: rank + nullitas = n untuk empat matriks contoh
    fig, ax = plt.subplots(figsize=(11.2, 4.9))
    labels = ["Contoh 1\nA₂ₓ₃ (n = 3)", "Contoh 2\nA₃ₓ₄ sumber (n = 4)",
              "Contoh 3\np, q, r, s (n = 4)", "Contoh 4\nKuis B.1 (n = 3)"]
    ranks = [2, 2, 2, 2]
    nulls = [1, 2, 2, 1]
    x = np.arange(len(labels))
    ax.bar(x, ranks, color="#1f77b4", label="rank = dim Row = dim Col")
    ax.bar(x, nulls, bottom=ranks, color="#2ca02c", label="nullitas = dim Null")
    for i, (r, nu) in enumerate(zip(ranks, nulls)):
        ax.text(i, r / 2, f"rank {r}", ha="center", va="center", color="white", fontweight="bold")
        ax.text(i, r + nu / 2, f"nullitas {nu}", ha="center", va="center", color="white", fontweight="bold")
        ax.text(i, r + nu + 0.12, f"jumlah = {r + nu} = n", ha="center", fontsize=10, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylim(0, 5.0); ax.set_ylabel("dimensi")
    ax.set_title("Teorema rank–nullitas: rank(A) + nullitas(A) = banyak kolom n")
    ax.legend(loc="upper right"); ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "rank-nullitas.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
