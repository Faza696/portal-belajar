"""Verifikasi angka subbab AL 8.1 ruang baris, kolom, dan solusi.

Semua hitungan memakai Fraction (eksak) dengan RREF sendiri. Skrip membuktikan
berbasis rank (bukan heuristik):
- basis Row dari baris tak nol bentuk eselon: bebas linier (rank = banyaknya)
  dan membangun ruang yang sama dengan baris-baris awal (uji rank gabungan);
- basis Row dari baris awal: diturunkan dari kolom pivot A^T
  (Row(A) = Col(A^T)), lalu dibuktikan setara dengan basis eselon lewat rank;
- basis Col dari kolom AWAL pada posisi pivot: bebas linier dan setiap kolom
  A berada dalam span-nya (uji rank); OBE TIDAK mempertahankan Col
  (c1 awal di luar Col bentuk eselon);
- basis Null dari peubah bebas: setiap vektor memenuhi Ax = 0, bebas linier,
  dan banyaknya = n - rank (teorema rank-nullitas);
- rank = dim Row = dim Col, nullitas = dim Null, rank + nullitas = n;
- persamaan bergantung pada ilustrasi p,q,r,s: pers. 4 = pers. 1 + pers. 2
  dan pers. 3 = (1/3) pers. 1 - (5/3) pers. 2 (kalimat MDX lama yang menyebut
  "dua persamaan awal" sudah diperbaiki menjadi "persamaan ketiga dan keempat");
- kunci bank soal: huruf jawaban PG plus nilai numerik opsi yang ditunjuk
  untuk soal hitungan (003, 005, 007, 009, 010, 011, 013, 014), dan nilai
  kebenaran tiap opsi untuk soal pernyataan (002, 006, 008, 012, 015).

Sumber: 04112026.pdf hlm. 8-14 (A3x4, c1 dan c3 matriks awal, pivot, basis
Row melalui A^T, Contoh 2 SPL homogen p,q,r,s, rank(A) = 2), 11112026.pdf
hlm. 1-7 dan 24, 31 (dua contoh basis ruang solusi, rank 2, nullitas 2,
rank + nullitas = 4; contoh matriks kanan papan tidak terbaca), materi
tambahan.pdf hlm. 4-8 (papan A3x4, A^T, basis Row/Col, rank), materi dan
bahas kuis tahun lalu.pdf hlm. 15-18 (Ax = 0, dua contoh basis solusi, rank
dan nullitas), ilovepdf_merged (10).pdf hlm. 75 (Latihan 6 basis dan dimensi
ruang solusi p,q,r; Latihan 7 rank A3x4 dengan entri terbaca penuh), dan
Kuis II B.1 pada 14102026.pdf hlm. 1 (matriks 3x3 basis Col/Row/Null/rank).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/08-ruang-terkait-matriks.yaml"
SUBBAB = "ruang-baris-kolom-dan-solusi"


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


def in_span(vecs, vec):
    """vec berada dalam span(vecs) jika rank tidak bertambah saat digabung."""
    base = [list(v) for v in vecs]
    return rank_of(base + [list(vec)]) == rank_of(base)


def same_span(a, b):
    """Dua himpunan vektor membangun ruang yang sama (uji rank tiga arah)."""
    ra = rank_of([list(v) for v in a])
    rb = rank_of([list(v) for v in b])
    rab = rank_of([list(v) for v in a] + [list(v) for v in b])
    return ra == rb == rab


def basis_row_rref(rows):
    """Basis Row(A) dari baris tak nol bentuk eselon tereduksi."""
    reduced, _ = rref(rows)
    return [tuple(row) for row in reduced if any(row)]


def basis_row_original(rows):
    """Basis Row(A) dari baris awal yang menjadi baris pivot.

    Pembuktian berbasis rank, bukan heuristik "k baris pertama": Row(A) =
    Col(A^T), jadi kolom pivot pada bentuk eselon A^T menunjukkan baris-baris
    awal yang menjadi baris pivot. Fungsi ini mengembalikan kolom-kolom pivot
    A^T (yaitu baris-baris awal A itu sendiri), dan pemakaian di bawah
    membuktikan lewat rank bahwa himpunan ini bebas linier dan membangun
    ruang yang sama dengan basis eselon.
    """
    at = transpose(rows)
    _, pivots = rref(at)
    cols = columns_of(at)
    return [cols[j] for j in pivots]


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


def parse_int_option(text):
    """Ambil bilangan bulat dari teks opsi PG (mis. '$5$' -> 5, '$-2$' -> -2)."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip()
    return int(cleaned)


def parse_vector_option(text):
    """Ambil vektor bulat dari teks opsi PG (mis. '$(-2, 4, 3)$' -> '-2,4,3')."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip()
    cleaned = cleaned.strip("()").strip()
    parts = [int(p.strip()) for p in cleaned.split(",")]
    return ",".join(str(p) for p in parts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Contoh 1 (mudah, adaptasi): A 2x3 yang sudah berbentuk eselon ---
    a1 = [[1, 0, 2], [0, 1, 3]]
    assert rank_of(a1) == 2
    brow1 = basis_row_rref(a1)
    assert brow1 == [(F(1), F(0), F(2)), (F(0), F(1), F(3))]
    # Bukti rank: baris eselon bebas linier dan membangun Row(A).
    assert rank_of([list(v) for v in brow1]) == 2
    assert same_span(brow1, [tuple(r) for r in a1])
    bcol1 = basis_col(a1)
    assert bcol1 == [(F(1), F(0)), (F(0), F(1))]
    assert rank_of([list(v) for v in bcol1]) == 2
    assert all(in_span(bcol1, c) for c in columns_of(a1))
    null1 = basis_null(a1)
    assert null1 == [(F(-2), F(-3), F(1))]
    assert matvec(a1, null1[0]) == (F(0), F(0))
    assert rank_of([list(null1[0])]) == 1 and rank_of(a1) + 1 == 3
    details["ex-al-08-01-001"] = {"rank": 2, "nullitas": 1, "basis null": null1}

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
    # Bukti rank basis Row eselon: bebas linier + membangun ruang baris awal.
    assert rank_of([list(v) for v in brow]) == len(brow)
    assert same_span(brow, [tuple(r) for r in a34])
    # Basis Row dari baris awal lewat pivot A^T (bukti rank, bukan heuristik).
    brow_orig = basis_row_original(a34)
    assert brow_orig == [(-1, -2, -1, 1), (1, 2, 3, -1)]
    assert all(tuple(r) in [tuple(row) for row in a34] for r in brow_orig)
    assert rank_of([list(v) for v in brow_orig]) == len(brow_orig)
    assert same_span(brow, brow_orig)
    bcol = basis_col(a34)
    assert bcol == [(F(-1), F(1), F(1)), (F(-1), F(3), F(2))]  # c1 dan c3 awal
    assert rank_of([list(v) for v in bcol]) == len(bcol)
    assert all(in_span(bcol, c) for c in columns_of(a34))
    bnull = basis_null(a34)
    assert bnull == [(F(-2), F(1), F(0), F(0)), (F(1), F(0), F(0), F(1))]
    for vec in bnull:
        assert matvec(a34, vec) == (F(0), F(0), F(0))
    assert rank_of([list(v) for v in bnull]) == len(bnull)
    assert rank_of(a34) + len(bnull) == 4  # rank + nullitas = n = 4
    # Basis Row melalui A^T: Col(A^T) = Row(A); pivot A^T memberi baris awal.
    at = transpose(a34)
    assert basis_col(at) == [tuple(F(x) for x in row) for row in brow_orig]
    assert same_span(basis_col(at), brow)
    # OBE mempertahankan Row dan Null, tetapi TIDAK mempertahankan Col.
    assert same_span([tuple(r) for r in reduced34 if any(r)],
                     [tuple(r) for r in a34])  # Row(eselon) = Row(A)
    assert basis_null([[int(x) for x in row] for row in reduced34]) == bnull
    ecol = basis_col([[int(x) for x in row] for row in reduced34])
    assert ecol == [(F(1), F(0), F(0)), (F(0), F(1), F(0))]
    assert not in_span(ecol, bcol[0]) and bcol[0][2] != 0  # c1 di luar bidang z=0
    # Ax = b konsisten jika dan hanya jika b di Col(A): c1 + c3 di Col(A),
    # sedangkan e3 = (0,0,1) tidak (rank bertambah bila digabung).
    b_in = tuple(x + y for x, y in zip(bcol[0], bcol[1]))
    assert b_in == (F(-2), F(4), F(3))
    assert in_span(bcol, b_in)
    assert rank_of([list(row) + [b_in[i]] for i, row in enumerate(a34)]) == 2
    assert rank_of([list(row) + [(F(0), F(0), F(1))[i]] for i, row in enumerate(a34)]) == 3
    for b_out in [(F(1), F(0), F(0)), (F(0), F(1), F(0))]:
        assert not in_span(bcol, b_out)
    details["ex-al-08-01-002"] = {"rref": reduced34, "basis row": brow,
                                  "basis row awal": brow_orig, "basis col": bcol,
                                  "basis null": bnull, "rank": 2, "nullitas": 2}

    # --- Ilustrasi (Contoh 2 dosen, SPL homogen p,q,r,s hlm. 12) ---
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
    # Persamaan bergantung (kalimat MDX diperbaiki): pers. 4 = pers. 1 + pers. 2
    # dan pers. 3 = (1/3) pers. 1 - (5/3) pers. 2.
    r1, r2, r3, r4 = (tuple(F(x) for x in row) for row in apqrs)
    assert tuple(a + b for a, b in zip(r1, r2)) == r4
    assert tuple(F(1, 3) * a - F(5, 3) * b for a, b in zip(r1, r2)) == r3
    details["ilustrasi-pqrs"] = {"basis null": null_pqrs, "arah setara": arah,
                                 "rank": 2, "nullitas": 2,
                                 "pers.4 = pers.1 + pers.2": True,
                                 "pers.3 = 1/3 pers.1 - 5/3 pers.2": True}

    # --- Contoh 3 (ujian, sumber Kuis II B.1 + Latihan 6) ---
    # B.1: A = [[1,2,3],[-2,1,0],[-1,3,3]]; basis Col, Row, Null dan rank.
    ab1 = [[1, 2, 3], [-2, 1, 0], [-1, 3, 3]]
    assert rank_of(ab1) == 2
    bcol_b1 = basis_col(ab1)
    assert bcol_b1 == [(F(1), F(-2), F(-1)), (F(2), F(1), F(3))]
    assert rank_of([list(v) for v in bcol_b1]) == 2
    assert all(in_span(bcol_b1, c) for c in columns_of(ab1))
    brow_b1 = basis_row_rref(ab1)
    assert brow_b1 == [(F(1), F(0), F(3, 5)), (F(0), F(1), F(6, 5))]
    assert same_span(brow_b1, [tuple(r) for r in ab1])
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
    details["ex-al-08-01-003"] = {"B.1 rank": 2, "B.1 basis null": null_b1_int,
                                  "Lat6 basis null": null_lat6, "Lat6 dim": 1}

    # --- Nilai kebenaran tiap opsi soal pernyataan ---
    # al-08-01-002: A salah (OBE mengubah Col: c1 di luar Col eselon);
    # B benar (OBE mempertahankan Row dan Null, mengubah Col); C salah (Row
    # dipertahankan: same_span baris A dan baris eselon); D salah (Null
    # dipertahankan: basis Null eselon = basis Null A).
    assert not in_span(ecol, bcol[0])
    assert same_span([tuple(r) for r in reduced34 if any(r)],
                     [tuple(r) for r in a34])
    assert basis_null([[int(x) for x in row] for row in reduced34]) == bnull
    # al-08-01-006: A salah (A3x4: rank + nullitas = 4, bukan m = 3);
    # B benar (teorema rank-nullitas pada keempat matriks contoh/ilustrasi);
    # C salah (rank A3x4 = 2, bukan 3 baris); D salah (baris tak nol eselon
    # Contoh 1 ada 2, sedangkan nullitasnya 1).
    assert rank_of(a34) + len(bnull) == 4 != 3
    for rows in (a1, a34, ab1, alat6):
        assert rank_of(rows) + len(basis_null(rows)) == len(rows[0])
    assert rank_of(a34) == 2 != 3
    assert sum(1 for row in rref(a1)[0] if any(row)) == 2 != len(basis_null(a1))
    # al-08-01-008: basis Col Contoh 1 adalah {(1,0),(0,1)}; pengecoh B adalah
    # basis Row (vektor R^3), C basis Null, D tidak membangun R^2.
    assert bcol1 == [(F(1), F(0)), (F(0), F(1))]
    assert brow1 == [(F(1), F(0), F(2)), (F(0), F(1), F(3))]
    assert null1 == [(F(-2), F(-3), F(1))]
    assert not spans_two((F(1), F(0)), (F(0), F(0)))
    # al-08-01-012: B benar (kolom awal c1, c3); A salah (kolom pivot eselon
    # membangun Col(E) = bidang z = 0, bukan Col(A)); C salah (basis Row,
    # vektor R^4, bukan R^3); D salah (basis Null, vektor R^4).
    assert bcol == [(F(-1), F(1), F(1)), (F(-1), F(3), F(2))]
    assert ecol == [(F(1), F(0), F(0)), (F(0), F(1), F(0))]
    assert len(brow[0]) == 4 and len(bnull[0]) == 4
    # al-08-01-015: A benar (Row(A) = Col(A^T), dibuktikan lewat rank);
    # B salah (Col(E) != Col(A)); C salah (baris eselon juga basis Row yang
    # sah: bebas linier dan membangun ruang yang sama); D salah (rank +
    # nullitas = n = 4, bukan m = 3, pada A3x4).
    assert same_span(basis_col(at), brow)
    assert not in_span(ecol, bcol[0])
    assert rank_of([list(v) for v in brow]) == len(brow)
    assert same_span(brow, [tuple(r) for r in a34])
    assert rank_of(a34) + len(bnull) == 4 != 3
    details["opsi pernyataan"] = {"002": "B", "006": "B", "008": "A",
                                  "012": "B", "015": "A"}

    # --- Soal hitungan ---
    # al-08-01-003: rank A3x4 sumber.
    assert rank_of(a34) == 2
    # al-08-01-005: nilai p pada vektor basis Latihan 6 dengan q = 1.
    assert null_lat6[0][0] == F(-2)
    # al-08-01-007: banyak pivot Contoh 1.
    assert rank_of(a1) == 2
    # al-08-01-009: dimensi ruang solusi Contoh 1.
    assert len(basis_null(a1)) == 1
    # al-08-01-010: rank matriks Kuis B.1.
    assert rank_of(ab1) == 2
    # al-08-01-011: nullitas matriks Kuis B.1.
    assert len(null_b1) == 1
    # al-08-01-013: satu-satunya b yang konsisten adalah c1 + c3.
    assert b_in == (F(-2), F(4), F(3)) and in_span(bcol, b_in)
    # al-08-01-014: komponen kedua vektor arah Null B.1 dengan x3 = 5.
    assert null_b1_int[1] == -6
    details["soal"] = {"003 rank": 2, "005 p": null_lat6[0][0], "007 pivot": 2,
                       "009 nullitas": 1, "010 rank": 2, "011 nullitas": 1,
                       "013 b": b_in, "014 komponen": null_b1_int[1]}

    # --- Cek kunci bank soal subbab ini ---
    # huruf jawaban PG + nilai numerik opsi yang ditunjuk (soal hitungan)
    expected = {
        "al-08-01-016": ("C", None),
        "al-08-01-017": ("B", None),
        "al-08-01-001": ("A", None),
        "al-08-01-002": ("B", None),
        "al-08-01-003": ("C", "2"),
        "al-08-01-004": ("C", "2"),
        "al-08-01-005": ("D", "-2"),
        "al-08-01-006": ("B", None),
        "al-08-01-007": ("C", "2"),
        "al-08-01-008": ("A", None),
        "al-08-01-009": ("D", "1"),
        "al-08-01-010": ("C", "2"),
        "al-08-01-011": ("D", "1"),
        "al-08-01-012": ("B", None),
        "al-08-01-013": ("B", "-2,4,3"),
        "al-08-01-014": ("A", "-6"),
        "al-08-01-015": ("A", None),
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
                    got = parse_vector_option(opsi)
                else:
                    got = str(parse_int_option(opsi))
                assert got == value, (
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
        "ex-al-08-01-001": "1",
        "ex-al-08-01-002": "2",
        "ex-al-08-01-003": "-3",
        "al-08-01-003": "2",
        "al-08-01-004": "2",
        "al-08-01-005": "-2",
        "al-08-01-007": "2",
        "al-08-01-009": "1",
        "al-08-01-010": "2",
        "al-08-01-011": "1",
        "al-08-01-013": "-2,4,3",
        "al-08-01-014": "-6",
    }

    if args.render_charts:
        render_charts()
    if args.details:
        print(json.dumps({k: str(v) for k, v in details.items()}, indent=2, ensure_ascii=False))
    print(json.dumps(results))


def spans_two(v1, v2):
    """Apakah dua vektor di R^2 membangun R^2 (dipakai pada cek opsi 008)."""
    return rank_of([[v1[0], v2[0]], [v1[1], v2[1]]]) == 2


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

    # Grafik 2: rank + nullitas = n untuk keempat matriks yang dibahas
    fig, ax = plt.subplots(figsize=(11.2, 4.9))
    labels = ["A₂ₓ₃\n(n = 3)", "A₃ₓ₄ sumber\n(n = 4)",
              "SPL p, q, r, s\n(n = 4)", "Kuis B.1\n(n = 3)"]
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
