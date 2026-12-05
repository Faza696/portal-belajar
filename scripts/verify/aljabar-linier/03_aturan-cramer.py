"""Verifikasi angka subbab AL 3.2 Aturan Cramer.

Semua hitungan memakai Fraction (eksak) dan sympy untuk determinan.
Contoh slide Pertemuan 4 (§3.3) dihitung ulang dalam versi terkoreksi:
matriks A slide memakai +3 pada entri (3,3), sedangkan sistem yang
tertulis memakai -3x3; det(A2) yang benar adalah 72, bukan 18 seperti
yang tertulis pada slide (18 adalah pembilang x2 yang sudah
disederhanakan: 72/44 = 18/11).
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/03-spl-obe-dan-cramer.yaml"
SUBBAB = "aturan-cramer"


def det(rows):
    """Determinan eksak sebagai Fraction."""
    return F(Matrix(rows).det())


def fmt(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main():
    # --- Contoh 1 (mudah): SPL 2x2 dari Contoh 1 subbab 3.1 ---
    # x + y = 3; 2x - y = 3. Pemecahan (2, 1) — sama seperti jawaban OBE.
    a1 = [[1, 1], [2, -1]]
    b1 = [3, 3]
    assert det(a1) == F(-3)
    a1_1 = [[3, 1], [3, -1]]
    a1_2 = [[1, 3], [2, 3]]
    assert det(a1_1) == F(-6)
    assert det(a1_2) == F(-3)
    sol1 = (F(det(a1_1), det(a1)), F(det(a1_2), det(a1)))
    assert sol1 == (F(2), F(1))
    for row in a1:
        assert row[0] * sol1[0] + row[1] * sol1[1] == b1[a1.index(row)]

    # --- Contoh 2 (sedang): contoh slide P4, versi terkoreksi ---
    # x1 + 2x3 = 6; -3x1 + 4x2 + 6x3 = 30; -x1 - 2x2 + 3x3 = 8.
    A = [[1, 0, 2], [-3, 4, 6], [-1, -2, 3]]
    b = [6, 30, 8]
    A1 = [[6, 0, 2], [30, 4, 6], [8, -2, 3]]
    A2 = [[1, 6, 2], [-3, 30, 6], [-1, 8, 3]]
    A3 = [[1, 0, 6], [-3, 4, 30], [-1, -2, 8]]
    assert det(A) == F(44)
    assert det(A1) == F(-40)
    assert det(A2) == F(72)
    assert det(A3) == F(152)
    sol2 = (F(det(A1), det(A)), F(det(A2), det(A)), F(det(A3), det(A)))
    assert sol2 == (F(-10, 11), F(18, 11), F(38, 11))
    # Pemecahan memenuhi sistem versi MATRIKS (+3x3) — substitusi balik.
    for row, rhs in zip(A, b):
        assert sum(row[j] * sol2[j] for j in range(3)) == rhs
    # Penjelasan kesalahan slide: 18 adalah pembilang x2 yang sudah
    # disederhanakan, bukan det(A2). det(A2) = 72, dan 72/44 = 18/11.
    assert det(A2) != 18
    assert F(det(A2), det(A)) == F(18, 11)
    # Pemecahan yang sama TIDAK memenuhi sistem TERTULIS (-3x3):
    # persamaan ketiga memberi -140/11, bukan 8.
    aw = [[1, 0, 2], [-3, 4, 6], [-1, -2, -3]]
    assert sum(aw[2][j] * sol2[j] for j in range(3)) == F(-140, 11) != 8
    # Ekspansi kofaktor det(A2) sepanjang baris pertama (seperti materi):
    # 1*(30*3-6*8) - 6*((-3)*3-6*(-1)) + 2*((-3)*8-30*(-1)) = 42+18+12.
    assert (1 * (30 * 3 - 6 * 8) - 6 * ((-3) * 3 - 6 * (-1))
            + 2 * ((-3) * 8 - 30 * (-1))) == 72

    # --- Contoh 3 (ujian): det(A) = 0, Cramer tidak berlaku ---
    # x + y = 3; 2x + 2y = 7. OBE: b2 <- b2 - 2b1 memberi [0, 0 | 1].
    a3 = [[1, 1], [2, 2]]
    assert det(a3) == F(0)
    assert [a3[1][j] - 2 * a3[0][j] for j in range(2)] == [0, 0]
    assert 7 - 2 * 3 == 1  # baris kedua dibaca 0 = 1
    # Kontras: bila ruas kanannya 6 (bukan 7), barisnya 0 = 0 (bergantung).
    assert 6 - 2 * 3 == 0

    # --- Aktivitas Latihan 2 P4 (soal 006): Cramer 3x3, det = -1 ---
    # x1 - 3x2 + x3 = 4; 2x1 - x2 = -2; 4x1 - x3 = 0.
    B = [[1, -3, 1], [2, -1, 0], [4, 0, -1]]
    c = [4, -2, 0]
    assert det(B) == F(-1)
    B1 = [[4, -3, 1], [-2, -1, 0], [0, 0, -1]]
    B2 = [[1, 4, 1], [2, -2, 0], [4, 0, -1]]
    B3 = [[1, -3, 4], [2, -1, -2], [4, 0, 0]]
    assert det(B1) == F(10)
    assert det(B2) == F(18)
    assert det(B3) == F(40)
    solB = (F(det(B1), det(B)), F(det(B2), det(B)), F(det(B3), det(B)))
    assert solB == (F(-10), F(-18), F(-40))
    for row, rhs in zip(B, c):
        assert sum(row[j] * solB[j] for j in range(3)) == rhs

    # --- Cek bank soal bila sudah ada ---
    # Kunci jawaban dihitung ulang dari matematika di atas:
    # 001 B (syarat Cramer: persegi dan det != 0),
    # 002 A (det(A) Contoh 1 = -3), 003 A (x1 = -40/44 = -10/11),
    # 004 A (x2 = 72/44 = 18/11), 005 A (det(A2) yang benar = 72),
    # 006 A (x1 Latihan 2 = 10/(-1) = -10),
    # 007 B (det = 0: Cramer tak berlaku; OBE memberi 0 = 1).
    expected = {
        "al-03-02-001": "B",
        "al-03-02-002": "A",
        "al-03-02-003": "A",
        "al-03-02-004": "A",
        "al-03-02-005": "A",
        "al-03-02-006": "A",
        "al-03-02-007": "B",
    }
    # Opsi numerik yang benar, dihitung ulang (untuk PG numerik, huruf
    # jawaban harus menunjuk ke opsi yang nilainya sama dengan hitungan).
    numeric = {
        "al-03-02-002": "-3",
        "al-03-02-003": "-10/11",
        "al-03-02-004": "18/11",
        "al-03-02-005": "72",
        "al-03-02-006": "-10",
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
            assert str(soal["jawaban"]) == expected[sid], (
                f"jawaban {sid} di bank ({soal['jawaban']}) "
                f"berbeda dari hitung ulang ({expected[sid]})"
            )
            if sid in numeric:
                letter = soal["jawaban"]
                shown = str(soal["pilihan"][ord(letter) - 65]).strip().strip("$")
                assert F(shown) == F(numeric[sid]), (
                    f"opsi {letter} soal {sid} bernilai {shown}, "
                    f"bukan {numeric[sid]}"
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

    print(json.dumps({
        "ex-al-03-02-001": ",".join(fmt(v) for v in sol1),
        "ex-al-03-02-002": ",".join(fmt(v) for v in sol2),
        "ex-al-03-02-003": "0",
        "al-03-02-002": "-3",
        "al-03-02-003": "-10/11",
        "al-03-02-004": "18/11",
        "al-03-02-005": "72",
        "al-03-02-006": "-10",
    }))


if __name__ == "__main__":
    main()
