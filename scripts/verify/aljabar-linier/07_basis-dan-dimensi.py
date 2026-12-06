"""Verifikasi angka subbab AL 7.3 basis dan dimensi.

Semua hitungan memakai Fraction (eksak) dengan RREF dan determinan sendiri.
Skrip memeriksa:
- dua syarat basis: S membangun V (pivot di setiap baris) dan S bebas linier
  (pivot di setiap kolom), sehingga S basis jika dan hanya jika rank penuh,
- dimensi ruang baku: dim R^n = n, dim M_mn = mn, dim P_n = n + 1, dari
  banyak vektor pada basis standarnya,
- jalan pintas n vektor di ruang dimensi n: satu syarat saja cukup, karena
  rank = n berarti kedua syarat terpenuhi sekaligus,
- kriteria determinan untuk n vektor di R^n (dan M2x2/P2 lewat vektor
  koefisien): det != 0 jika dan hanya jika basis,
- koordinat terhadap basis (representasi tunggal) untuk basis standar dan
  basis alternatif.

Sumber: 04112026.pdf hlm. 1-3 (dua syarat basis, basis standar R^2/R^3/
M2x2/P2, dimensi, contoh uji tiga vektor R^3), materi tambahan.pdf hlm. 1
(papan uji span dan independensi), ilovepdf_merged (10).pdf hlm. 70-74
(definisi basis dan dimensi, Contoh 3.1 empat matriks dengan det MK = 48,
remark ketidakunikan basis, Latihan 4a/4b basis P2), 11112026.pdf hlm.
14-16 (Kuis B.2 span, bebas, dan basis dari (3,1,-4), (2,5,6), (1,4,8)).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/07-kombinasi-span-dan-basis.yaml"
SUBBAB = "basis-dan-dimensi"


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


def det(rows):
    """Determinan eksak lewat eliminasi segitiga atas (Fraction)."""
    m = [[F(entry) for entry in row] for row in rows]
    n = len(m)
    value = F(1)
    for col in range(n):
        pivot = next((i for i in range(col, n) if m[i][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            m[col], m[pivot] = m[pivot], m[col]
            value = -value
        value *= m[col][col]
        for i in range(col + 1, n):
            factor = m[i][col] / m[col][col]
            m[i] = [m[i][j] - factor * m[col][j] for j in range(n)]
    return value


def matrix_of(columns):
    """Matriks dengan vektor-vektor S sebagai kolom."""
    return [list(row) for row in zip(*columns)]


def rank(columns):
    return len(rref(matrix_of(columns))[1])


def spans(columns, m):
    """S membangun R^m jika rank = m (pivot di setiap baris)."""
    return rank(columns) == m


def independent(columns):
    """S bebas linier jika rank = banyak vektor (pivot di setiap kolom)."""
    return rank(columns) == len(columns)


def is_basis(columns, m):
    """S basis bagi ruang berkoordinat m jika membangun dan bebas linier."""
    return spans(columns, m) and independent(columns)


def solve(columns, target):
    """Solusi tunggal A k = target, atau None bila tidak konsisten / tak tunggal."""
    rows = [list(row) for row in zip(*columns, target)]
    reduced, pivots = rref(rows)
    n = len(columns)
    if n in pivots:
        return None  # baris kontradiksi: target bukan kombinasi linier
    if len(pivots) < n:
        return "banyak"
    return tuple(reduced[i][-1] for i in range(n))


def coordinates(basis_columns, target):
    """Koordinat target terhadap basis; representasi basis selalu tunggal."""
    result = solve(basis_columns, target)
    assert isinstance(result, tuple), "target harus punya koordinat tunggal"
    return result


def null_relation(columns):
    """Satu relasi tak trivial k1 v1 + ... + kn vn = 0, atau None bila bebas."""
    reduced, pivots = rref(matrix_of(columns))
    n = len(columns)
    free = [col for col in range(n) if col not in pivots]
    if not free:
        return None
    free_col = free[0]
    relation = [F(0)] * n
    relation[free_col] = F(1)
    for row, col in enumerate(pivots):
        relation[col] = -reduced[row][free_col]
    from math import gcd
    den = 1
    for value in relation:
        den = den * value.denominator // gcd(den, value.denominator)
    ints = [int(value * den) for value in relation]
    common = 0
    for value in ints:
        common = gcd(common, abs(value))
    if common > 1:
        ints = [value // common for value in ints]
    first = next((value for value in ints if value), 0)
    if first < 0:
        ints = [-value for value in ints]
    return tuple(ints)


def combine(columns, coeffs):
    return tuple(
        sum(F(k) * F(v[i]) for k, v in zip(coeffs, columns))
        for i in range(len(columns[0]))
    )


def standard_basis(m):
    return tuple(
        tuple(F(1) if i == j else F(0) for i in range(m)) for j in range(m)
    )


def parse_int_option(text):
    """Ambil bilangan bulat dari teks opsi PG (mis. '$5$' -> 5, '$-2$' -> -2)."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip()
    return int(cleaned)


def parse_vec_option(text):
    """Ambil vektor dari teks opsi PG (mis. '$(2, 1)$' -> '2,1')."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip().strip("()")
    parts = []
    for piece in cleaned.split(","):
        value = F(piece.strip())
        parts.append(
            str(value.numerator)
            if value.denominator == 1
            else f"{value.numerator}/{value.denominator}"
        )
    return ",".join(parts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Dimensi ruang baku dari basis standarnya ---
    for m, nama in [(2, "R^2"), (3, "R^3"), (4, "R^4")]:
        assert is_basis(standard_basis(m), m) and len(standard_basis(m)) == m
    # M2x2 berkoordinat 4 (urutan (1,1),(1,2),(2,1),(2,2)); P2 berkoordinat 3
    # (konstanta, x, x^2); P3 berkoordinat 4. Basis standar masing-masing
    # adalah basis satuan pada vektor koefisiennya.
    assert is_basis(standard_basis(4), 4)  # dim M2x2 = 4
    assert is_basis(standard_basis(3), 3)  # dim P2 = 3
    assert is_basis(standard_basis(4), 4)  # dim P3 = 4
    details["dimensi baku"] = {"R^2": 2, "R^3": 3, "M2x2": 4, "P2": 3, "P3": 4}

    # --- Contoh 1 (mudah, adaptasi): koordinat thd basis standar & alternatif ---
    e_r2 = standard_basis(2)
    target31 = (F(3), F(1))
    coord_std = coordinates(e_r2, target31)
    assert coord_std == (F(3), F(1))
    u1, v1 = (F(1), F(1)), (F(1), F(-1))
    alt_r2 = (u1, v1)
    assert is_basis(alt_r2, 2)
    coord_alt = coordinates(alt_r2, target31)
    assert coord_alt == (F(2), F(1)) and combine(alt_r2, coord_alt) == target31
    # Basis tidak tunggal: dua basis berbeda, koordinat target sama berbeda.
    assert coord_std != coord_alt
    # Koordinat basis standar M2x2: [[3,17],[20,10]] -> (3,17,20,10).
    assert coordinates(standard_basis(4), (F(3), F(17), F(20), F(10))) == (
        F(3), F(17), F(20), F(10))
    details["ex-al-07-03-001"] = {"koordinat standar (3,1)": coord_std,
                                  "koordinat alternatif (3,1)": coord_alt}

    # --- Contoh 2 (sedang, Kuis B.2 11112026 hlm. 14-16): basis R^3 ---
    b2 = ((F(3), F(1), F(-4)), (F(2), F(5), F(6)), (F(1), F(4), F(8)))
    assert spans(b2, 3) and independent(b2) and is_basis(b2, 3)
    det_b2 = det(matrix_of(b2))
    assert det_b2 == F(26)
    # Jalan pintas: 3 vektor di R^3, bebas saja sudah cukup (rank 3 = baris).
    assert rank(b2) == 3
    # Koordinat contoh: (1,0,0) terhadap basis B.2.
    coord_b2 = coordinates(b2, (F(1), F(0), F(0)))
    assert combine(b2, coord_b2) == (F(1), F(0), F(0))
    details["ex-al-07-03-002"] = {"det": det_b2, "koordinat (1,0,0)": coord_b2}

    # --- Ilustrasi (sumber Contoh 3.1 hlm. 71-73): basis M2x2 ---
    # Di MDX bagian ini adalah ilustrasi ber-### (bukan <Contoh>), agar
    # subbab ini tepat mempunyai 3 <Contoh>; angkanya tetap diperiksa penuh.
    # Urutan koefisien (a,b,c,d) = entri (1,1),(1,2),(2,1),(2,2).
    m1 = (F(3), F(6), F(3), F(-6))     # [[3,6],[3,-6]]
    m2 = (F(0), F(-1), F(-1), F(0))    # [[0,-1],[-1,0]]
    m3 = (F(0), F(-8), F(-12), F(-4))  # [[0,-8],[-12,-4]]
    m4 = (F(1), F(0), F(-1), F(2))     # [[1,0],[-1,2]]
    basis_m = (m1, m2, m3, m4)
    mk = matrix_of(basis_m)
    assert mk == [[F(3), F(0), F(0), F(1)],
                  [F(6), F(-1), F(-8), F(0)],
                  [F(3), F(-1), F(-12), F(-1)],
                  [F(-6), F(0), F(-4), F(2)]]
    det_mk = det(mk)
    assert det_mk == F(48)  # persis determinan pada slide sumber
    assert spans(basis_m, 4) and independent(basis_m) and is_basis(basis_m, 4)
    # Koordinat E11 = [[1,0],[0,0]] dan [[6,3],[0,8]] terhadap basis ini.
    coord_e11 = coordinates(basis_m, (F(1), F(0), F(0), F(0)))
    assert coord_e11 == (F(1, 4), F(7, 2), F(-1, 4), F(1, 4))
    assert combine(basis_m, coord_e11) == (F(1), F(0), F(0), F(0))
    coord_t = coordinates(basis_m, (F(6), F(3), F(0), F(8)))
    assert coord_t == (F(7, 12), F(13, 2), F(-3, 4), F(17, 4))
    assert combine(basis_m, coord_t) == (F(6), F(3), F(0), F(8))
    # Basis alternatif M2x2 pada remark hlm. 73: matriks elementer.
    assert is_basis(standard_basis(4), 4)
    details["ilustrasi-m2x2"] = {"det MK": det_mk, "koordinat E11": coord_e11,
                               "koordinat [[6,3],[0,8]]": coord_t}

    # --- Contoh 3 (ujian, sumber Latihan 4 hlm. 74): basis P2 ---
    # Koefisien ditulis (konstanta, x, x^2).
    a1 = (F(4), F(6), F(1))    # 4 + 6x + x^2
    a2 = (F(-1), F(4), F(2))   # -1 + 4x + 2x^2
    a3 = (F(5), F(2), F(-1))   # 5 + 2x - x^2
    lat4a = (a1, a2, a3)
    det_4a = det(matrix_of(lat4a))
    assert det_4a == F(0) and not is_basis(lat4a, 3)
    assert not independent(lat4a) and not spans(lat4a, 3) and rank(lat4a) == 2
    rel4a = null_relation(lat4a)
    assert rel4a == (1, -1, -1) and combine(lat4a, rel4a) == (F(0), F(0), F(0))
    assert combine((a2, a3), (1, 1)) == a1  # p1 = p2 + p3
    # OBE Latihan 4a langkah demi langkah (satu operasi = satu matriks),
    # persis seperti yang tertulis di MDX; baris terakhir harus sama dengan
    # RREF dari matriks kolomnya.
    obe4a = [[F(4), F(-1), F(5)], [F(6), F(4), F(2)], [F(1), F(2), F(-1)]]
    obe4a[0], obe4a[2] = obe4a[2], obe4a[0]  # b1 <-> b3
    assert obe4a == [[F(1), F(2), F(-1)], [F(6), F(4), F(2)], [F(4), F(-1), F(5)]]
    obe4a[1] = [a + F(-6) * b for a, b in zip(obe4a[1], obe4a[0])]
    assert obe4a == [[F(1), F(2), F(-1)], [F(0), F(-8), F(8)], [F(4), F(-1), F(5)]]
    obe4a[2] = [a + F(-4) * b for a, b in zip(obe4a[2], obe4a[0])]
    assert obe4a == [[F(1), F(2), F(-1)], [F(0), F(-8), F(8)], [F(0), F(-9), F(9)]]
    obe4a[1] = [a * F(-1, 8) for a in obe4a[1]]  # b2 <- (-1/8) b2
    assert obe4a == [[F(1), F(2), F(-1)], [F(0), F(1), F(-1)], [F(0), F(-9), F(9)]]
    obe4a[2] = [a + F(9) * b for a, b in zip(obe4a[2], obe4a[1])]
    assert obe4a == [[F(1), F(2), F(-1)], [F(0), F(1), F(-1)], [F(0), F(0), F(0)]]
    obe4a[0] = [a + F(-2) * b for a, b in zip(obe4a[0], obe4a[1])]
    assert obe4a == [[F(1), F(0), F(1)], [F(0), F(1), F(-1)], [F(0), F(0), F(0)]]
    assert rref(matrix_of(lat4a))[0] == obe4a
    b1 = (F(-4), F(1), F(3))   # -4 + x + 3x^2
    b2p = (F(6), F(5), F(2))   # 6 + 5x + 2x^2
    b3 = (F(8), F(4), F(1))    # 8 + 4x + x^2
    lat4b = (b1, b2p, b3)
    det_4b = det(matrix_of(lat4b))
    assert det_4b == F(-26) and is_basis(lat4b, 3)
    # Koordinat 1 (polinom konstanta 1) terhadap basis 4b.
    coord_4b = coordinates(lat4b, (F(1), F(0), F(0)))
    assert combine(lat4b, coord_4b) == (F(1), F(0), F(0))
    details["ex-al-07-03-003"] = {"det 4a": det_4a, "relasi 4a": rel4a,
                                  "det 4b": det_4b, "koordinat 1 thd 4b": coord_4b}

    # Jalan pintas dan saringan banyak vektor (turunan kriteria pivot):
    # n vektor di ruang dimensi n: bebas <=> membangun <=> basis.
    # Lebih dari n vektor selalu bergantung; kurang dari n tidak membangun.
    assert not is_basis(standard_basis(2) + ((F(1), F(1)),), 2)  # 3 vektor R^2
    assert spans(standard_basis(2) + ((F(1), F(1)),), 2)         # membangun tapi bergantung
    assert not independent(standard_basis(2) + ((F(1), F(1)),))
    assert independent(((F(1), F(0), F(0)), (F(0), F(1), F(0))))  # bebas tapi bukan basis R^3
    assert not spans(((F(1), F(0), F(0)), (F(0), F(1), F(0))), 3)
    details["jalan pintas"] = {"3 vektor R^2 bergantung": True,
                               "2 vektor R^3 tidak membangun": True}

    # --- Soal hitungan ---
    # al-07-03-003: k1 untuk (5,3) terhadap basis {(1,1), (1,-1)}.
    s003 = coordinates(alt_r2, (F(5), F(3)))
    assert s003 == (F(4), F(1))
    # al-07-03-005: determinan matriks kolom {(2,1), (1,3)} di R^2.
    s005 = det(matrix_of(((F(2), F(1)), (F(1), F(3)))))
    assert s005 == F(5) and is_basis(((F(2), F(1)), (F(1), F(3))), 2)
    # al-07-03-007: koordinat (5,5) terhadap basis {(1,2), (3,1)}.
    s007 = coordinates(((F(1), F(2)), (F(3), F(1))), (F(5), F(5)))
    assert s007 == (F(2), F(1))
    details["soal"] = {"003": s003, "005 det": s005, "007": s007}

    # --- Nilai kebenaran tiap opsi soal pernyataan ---
    # al-07-03-001: A benar (vektor satuan basis R^2); B salah (pasangan
    # segaris (1, 1), (2, 2) bergantung); C salah (tiga vektor di R^2
    # bergantung); D salah (satu vektor tidak membangun R^2).
    assert is_basis(((F(1), F(0)), (F(0), F(1))), 2)
    assert not independent(((F(1), F(1)), (F(2), F(2))))
    assert not independent(((F(1), F(0)), (F(0), F(1)), (F(1), F(1))))
    assert not spans(((F(1), F(2)),), 2)
    # al-07-03-002: C benar (dua basis R^2 berbeda); A salah
    # ({(1,0),(0,1),(1,1)} membangun tetapi bergantung); B salah (basis tidak
    # tunggal); D salah ({(1,0)} bebas tetapi tidak membangun R^2).
    assert is_basis(((F(1), F(1)), (F(1), F(-1))), 2)
    assert spans(((F(1), F(0)), (F(0), F(1)), (F(1), F(1))), 2)
    assert not independent(((F(1), F(0)), (F(0), F(1)), (F(1), F(1))))
    assert independent(((F(1), F(0)),)) and not spans(((F(1), F(0)),), 2)
    # al-07-03-004: hanya M2x2 berdimensi 4 yang benar (dim P2 = 3,
    # dim R^3 = 3, dim P3 = 4).
    assert len(standard_basis(3)) == 3  # dim P2 = 3 dan dim R^3 = 3
    assert len(standard_basis(4)) == 4  # dim M2x2 = 4 dan dim P3 = 4
    # al-07-03-006: B benar (jalan pintas); A salah (2 vektor tidak membangun
    # R^3); C salah (4 vektor di R^3 selalu bergantung); D salah (ada basis
    # R^3 tanpa vektor satuan e1, determinannya 2).
    assert not spans(((F(1), F(0), F(0)), (F(0), F(1), F(0))), 3)
    assert not independent(((F(1), F(0), F(0)), (F(0), F(1), F(0)),
                            (F(0), F(0), F(1)), (F(1), F(1), F(0))))
    basis_tanpa_e1 = ((F(1), F(1), F(0)), (F(0), F(1), F(1)), (F(1), F(0), F(1)))
    assert det(matrix_of(basis_tanpa_e1)) == F(2) and is_basis(basis_tanpa_e1, 3)
    # al-07-03-008: D benar (det 2); A salah (hanya 2 polinom, kurang dari
    # dim 3); B salah (1+x = 1 + x); C salah (2x^2 kelipatan x^2).
    p008a = ((F(1), F(1), F(0)), (F(0), F(1), F(1)), (F(1), F(0), F(1)))
    assert det(matrix_of(p008a)) == F(2) and is_basis(p008a, 3)
    assert not independent(((F(1), F(0), F(0)), (F(0), F(1), F(0)),
                            (F(1), F(1), F(0))))
    assert not independent(((F(0), F(0), F(1)), (F(0), F(0), F(2)),
                            (F(1), F(1), F(0))))
    assert len(((F(1), F(1), F(0)), (F(2), F(2), F(0)))) < 3
    details["opsi pernyataan"] = {"001": "A", "002": "C", "004": "B",
                                  "006": "B", "008": "D"}

    # --- Cek kunci bank soal subbab ini ---
    # huruf jawaban PG + nilai numerik opsi yang ditunjuk (soal hitungan)
    expected = {
        "al-07-03-009": ("A", None),
        "al-07-03-001": ("A", None),
        "al-07-03-002": ("C", None),
        "al-07-03-003": ("D", "4"),
        "al-07-03-004": ("B", None),
        "al-07-03-005": ("A", "5"),
        "al-07-03-006": ("B", None),
        "al-07-03-007": ("C", "2,1"),
        "al-07-03-008": ("D", None),
    }
    if BANK.exists():
        import yaml

        bank = yaml.safe_load(BANK.read_text(encoding="utf-8")) or []
        checked = 0
        for soal in bank:
            if soal.get("subbab") != SUBBAB:
                continue
            sid = soal["id"]
            assert sid in expected, f"soal {sid} tidak dikenal verifier"
            letter, value = expected[sid]
            assert str(soal["jawaban"]) == letter, (
                f"jawaban {sid} di bank ({soal['jawaban']}) "
                f"berbeda dari hitung ulang ({letter})"
            )
            assert soal.get("tipe") == "pg", f"soal {sid} harus pg, bukan {soal.get('tipe')}"
            if value is not None:
                idx = ord(letter) - ord("A")
                opsi = soal["pilihan"][idx]
                if "," in value:
                    assert parse_vec_option(opsi) == value, (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                else:
                    assert str(parse_int_option(opsi)) == value, (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                assert str(soal.get("hasil")) == value, (
                    f"hasil {sid} di bank ({soal.get('hasil')}) "
                    f"berbeda dari hitung ulang ({value})"
                )
            checked += 1
        assert checked == len(expected), (
            f"bank hanya memuat {checked} soal subbab ini, "
            f"diharapkan {len(expected)}"
        )
    else:
        print(
            f"PERINGATAN: bank soal {BANK} belum ada; "
            "cek jawaban bank dilewati.",
            file=sys.stderr,
        )

    results = {
        "ex-al-07-03-001": "2,1",
        "ex-al-07-03-002": "26",
        "ex-al-07-03-003": "-26",
        "al-07-03-003": "4",
        "al-07-03-005": "5",
        "al-07-03-007": "2,1",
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

    # Grafik 1: basis standar melawan basis alternatif di R^2, target (3, 1)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9))
    ax = axes[0]
    for vec, color, label, dx, dy in [((1, 0), "#1f77b4", "e₁ = (1, 0)", 0.1, 0.15),
                                      ((0, 1), "#2ca02c", "e₂ = (0, 1)", 0.1, 0.1),
                                      ((3, 1), "#d62728", "(3, 1) = 3e₁ + 1e₂", 0.1, 0.1)]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + dx, vec[1] + dy, label, color=color, fontsize=9)
    ax.plot([0, 3], [1, 1], color="#d62728", lw=1.2, ls="--")
    ax.plot([3, 3], [0, 1], color="#d62728", lw=1.2, ls="--")
    ax.plot(0, 0, "ko", ms=5)
    ax.text(-0.4, -0.75, "koordinat terhadap {e₁, e₂}: (3, 1)", fontsize=10,
            fontweight="bold", color="#1f77b4")
    ax.set_xlim(-0.6, 4.4); ax.set_ylim(-1.0, 1.9); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.set_title("Basis standar R²: koordinat = komponen vektor")
    ax.set_xlabel("x"); ax.set_ylabel("y")

    ax = axes[1]
    for vec, color, label, dx, dy in [((1, 1), "#1f77b4", "u = (1, 1)", 0.1, 0.12),
                                      ((1, -1), "#2ca02c", "v = (1, -1)", 0.1, -0.35),
                                      ((2, 2), "#9467bd", "2u = (2, 2)", 0.1, 0.12),
                                      ((3, 1), "#d62728", "(3, 1) = 2u + 1v", 0.1, 0.12)]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + dx, vec[1] + dy, label, color=color, fontsize=9)
    ax.plot([2, 3], [2, 1], color="#d62728", lw=1.5, ls="--")
    ax.plot(0, 0, "ko", ms=5)
    ax.text(-0.4, -1.55, "koordinat terhadap {u, v}: (2, 1)", fontsize=10,
            fontweight="bold", color="#9467bd")
    ax.set_xlim(-0.6, 4.4); ax.set_ylim(-1.9, 2.6); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.set_title("Basis alternatif R²: vektor sama, koordinat beda")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    fig.tight_layout()
    fig.savefig(out_dir / "basis-standar-alternatif.png")
    plt.close(fig)

    # Grafik 2: Latihan 4a (bergantung, satu bidang) melawan 4b (basis P2)
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    # Bidang span{p2, p3} dengan p2 = (-1,4,2), p3 = (5,2,-1):
    # titik s*p2 + t*p3; p1 = p2 + p3 terletak pada bidang yang sama.
    ss, tt = np.meshgrid(np.linspace(-0.4, 1.4, 8), np.linspace(-0.4, 1.4, 8))
    ax.plot_surface(-ss + 5 * tt, 4 * ss + 2 * tt, 2 * ss - tt,
                    color="#d62728", alpha=0.15)
    for vec, color, label in [((4, 6, 1), "#d62728", "p₁ = (4, 6, 1) = p₂ + p₃"),
                              ((-1, 4, 2), "#1f77b4", "p₂ = (-1, 4, 2)"),
                              ((5, 2, -1), "#2ca02c", "p₃ = (5, 2, -1)")]:
        ax.quiver(0, 0, 0, *vec, color=color, lw=2, arrow_length_ratio=0.06)
        ax.text(vec[0] + 0.15, vec[1] + 0.15, vec[2] + 0.15, label, color=color, fontsize=8.5)
    ax.set_xlim(-2, 6); ax.set_ylim(-1, 7.5); ax.set_zlim(-2, 3.5)
    ax.set_title("Latihan 4a: bergantung (det = 0), bukan basis P₂")
    ax.set_xlabel("konstanta"); ax.set_ylabel("koef. x"); ax.set_zlabel("koef. x²")

    ax = fig.add_subplot(1, 2, 2, projection="3d")
    for vec, color, label in [((-4, 1, 3), "#1f77b4", "q₁ = (-4, 1, 3)"),
                              ((6, 5, 2), "#2ca02c", "q₂ = (6, 5, 2)"),
                              ((8, 4, 1), "#9467bd", "q₃ = (8, 4, 1)")]:
        ax.quiver(0, 0, 0, *vec, color=color, lw=2, arrow_length_ratio=0.06)
        ax.text(vec[0] + 0.15, vec[1] + 0.15, vec[2] + 0.15, label, color=color, fontsize=8.5)
    ax.text(-4.5, 5.5, 3.4, "det = -26 ≠ 0: tiga pivot", fontsize=10,
            fontweight="bold", color="#2ca02c")
    ax.set_xlim(-5, 9.5); ax.set_ylim(-1, 6.5); ax.set_zlim(-1, 4.5)
    ax.set_title("Latihan 4b: bebas + membangun, basis P₂")
    ax.set_xlabel("konstanta"); ax.set_ylabel("koef. x"); ax.set_zlabel("koef. x²")
    fig.tight_layout()
    fig.savefig(out_dir / "basis-p2-latihan4.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
