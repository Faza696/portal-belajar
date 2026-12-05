"""Verifikasi angka subbab AL 5.3 hasil kali silang, garis, dan bidang.

Semua hitungan memakai sympy Matrix (eksak). Keluaran baku: objek
JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, sqrt

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/05-vektor-ruang-2-dan-3.yaml"
SUBBAB = "hasil-kali-silang-garis-dan-bidang"


def vec(*components):
    return Matrix(components)


def main():
    # --- Contoh slide pertemuan 6 §4.4: u=(1,2,-2), v=(3,0,1) ---
    u = vec(1, 2, -2)
    v = vec(3, 0, 1)
    cr = u.cross(v)
    assert list(cr) == [2, -7, -6]
    # Komponen demi komponen (determinan 2x2).
    assert 2 * 1 - (-2) * 0 == 2
    assert -((1 * 1) - (-2) * 3) == -7
    assert 1 * 0 - 2 * 3 == -6
    # Tegak lurus terhadap kedua faktor.
    assert cr.dot(u) == 0
    assert cr.dot(v) == 0
    # Luas jajar genjang.
    assert cr.norm() == sqrt(89)
    # Antikomutatif: v x u = -(u x v).
    assert list(v.cross(u)) == [-2, 7, 6]
    assert v.cross(u) == -cr
    # Pemeriksaan tambahan: ||u|| ||v|| = 3*sqrt(10) > sqrt(89).
    assert u.norm() == 3 and v.norm() == sqrt(10)
    assert (3 * sqrt(10)) ** 2 == 90 > 89

    # --- Contoh 1 (mudah): u x v = (2,-7,-6), luas = sqrt(89) ---
    assert list(cr) == [2, -7, -6]
    assert cr.norm() == sqrt(89)

    # --- Contoh 2 (sedang, buatan): garis P0(1,2,3), arah (2,-1,1) ---
    P0 = vec(1, 2, 3)
    d = vec(2, -1, 1)
    # Parametrik: x = 1+2t, y = 2-t, z = 3+t. t = 1 -> Q(3,1,4).
    assert list(P0 + 1 * d) == [3, 1, 4]
    assert list(P0 + 0 * d) == [1, 2, 3]
    assert list(P0 + (-1) * d) == [-1, 3, 2]

    def on_line(P):
        # Cari t dari komponen pertama (arah x bukan nol), lalu periksa.
        t = Fraction(int(P[0] - P0[0]), int(d[0]))
        return P0 + t * d == P

    assert on_line(vec(3, 1, 4))  # Q pada garis (t = 1)
    assert not on_line(vec(1, 2, 4))  # R tidak pada garis
    assert not on_line(vec(3, 3, 4))
    assert not on_line(vec(0, 1, 2))
    # Bentuk simetrik Q: (3-1)/2 = 1, (1-2)/(-1) = 1, (4-3)/1 = 1.
    assert (3 - 1) / 2 == 1 and (1 - 2) / (-1) == 1 and (4 - 3) / 1 == 1
    # Bentuk simetrik R: 0, 0, 1 -> tidak sama.
    assert (1 - 1) / 2 == 0 and (2 - 2) / (-1) == 0 and (4 - 3) / 1 == 1

    # --- Contoh slide pertemuan 6 §4.5: bidang (3,-1,7), n=(4,2,-5) ---
    n = vec(4, 2, -5)
    P = vec(3, -1, 7)
    # Bentuk normal titik: 4(x-3) + 2(y+1) - 5(z-7) = 0.
    # Kembangkan: 4x - 12 + 2y + 2 - 5z + 35 = 0 -> 4x+2y-5z+25 = 0.
    assert 4 * 3 - 12 == 0 and 2 * (-1 + 1) == 0 and -5 * (7 - 7) == 0
    assert 4 * 3 + 2 * (-1) - 5 * 7 + 25 == 0  # titik acuan memenuhi
    # Satu titik lain: x = 0, y = 0 -> -5z + 25 = 0 -> z = 5.
    assert 4 * 0 + 2 * 0 - 5 * 5 + 25 == 0  # (0,0,5) pada bidang
    # (1,1,1) tidak pada bidang: 4+2-5+25 = 26 != 0.
    assert 4 * 1 + 2 * 1 - 5 * 1 + 25 == 26
    # Normal terbaca dari koefisien: n = (4,2,-5).
    assert list(n) == [4, 2, -5]

    # --- Contoh 3 (ujian): bidang 4x+2y-5z+25=0; (0,0,5) pada bidang ---
    assert 4 * 3 + 2 * (-1) - 5 * 7 + 25 == 0
    assert 4 * 0 + 2 * 0 - 5 * 5 + 25 == 0

    # --- Soal hitungan subbab ini ---
    # al-05-03-001 (pg): (1,2,3)x(4,5,6) = (12-15, 12-6, 5-8)
    # = (-3,6,-3) -> opsi B.
    assert list(vec(1, 2, 3).cross(vec(4, 5, 6))) == [-3, 6, -3]
    # al-05-03-002 (pg): (1,0,0)x(0,2,0) = (0,0,2), norma 2 -> opsi B.
    assert list(vec(1, 0, 0).cross(vec(0, 2, 0))) == [0, 0, 2]
    assert vec(1, 0, 0).cross(vec(0, 2, 0)).norm() == 2
    # al-05-03-003 (pg): titik pada garis P0(1,2,3) arah (2,-1,1):
    # (3,1,4) pada garis (t=1) -> opsi A; yang lain tidak.
    assert on_line(vec(3, 1, 4))
    assert not on_line(vec(1, 2, 4))
    assert not on_line(vec(3, 3, 4))
    assert not on_line(vec(0, 1, 2))
    # al-05-03-004 (pg): bidang 4x+2y-5z+d=0 melalui (3,-1,7):
    # 12-2-35+d = 0 -> d = 25 -> opsi A.
    assert 4 * 3 + 2 * (-1) - 5 * 7 == -25
    # al-05-03-005 (pg konseptual): u x v tegak lurus u dan v (benar);
    # u x v = -(v x u); ||u x v|| = ||u|| ||v|| sin teta (bukan tanpa sin);
    # u x u = 0 (bukan u).
    assert cr.dot(u) == 0 and cr.dot(v) == 0
    assert v.cross(u) == -cr
    assert cr.norm() == sqrt(89) and u.norm() * v.norm() == 3 * sqrt(10)
    assert u.cross(u) == Matrix.zeros(3, 1)

    # --- Cek bank soal bila sudah ada ---
    expected = {
        "al-05-03-001": "B",
        "al-05-03-002": "B",
        "al-05-03-003": "A",
        "al-05-03-004": "A",
        "al-05-03-005": "B",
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
        "ex-al-05-03-001": "2,-7,-6;√89",
        "ex-al-05-03-002": "1+2t,2-t,3+t;3,1,4",
        "ex-al-05-03-003": "4x+2y-5z+25=0;0,0,5",
        "al-05-03-001": "-3,6,-3",
        "al-05-03-002": "2",
        "al-05-03-003": "3,1,4",
        "al-05-03-004": "25",
        "al-05-03-005": "B",
    }))


if __name__ == "__main__":
    main()
