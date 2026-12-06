"""Verifikasi angka subbab AL 5.2 hasil kali titik dan proyeksi.

Semua hitungan memakai sympy Matrix (eksak); sudut diperiksa lewat
cosinus eksak (1/2 -> 60 derajat, sqrt(2)/2 -> 45 derajat). Keluaran
baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, Rational, acos, pi, sqrt

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/05-vektor-ruang-2-dan-3.yaml"
SUBBAB = "hasil-kali-titik-dan-proyeksi"


def vec(*components):
    return Matrix(components)


def main():
    # --- Contoh slide pertemuan 6 §4.3 (1): u=(0,0,1), v=(0,2,2), teta=45 ---
    u = vec(0, 0, 1)
    v = vec(0, 2, 2)
    assert u.norm() == 1
    assert v.norm() == 2 * sqrt(2)
    assert u.dot(v) == 2
    # Rumus geometri: ||u|| ||v|| cos(45) = 1 * 2*sqrt(2) * sqrt(2)/2 = 2.
    assert u.norm() * v.norm() * sqrt(2) / 2 == 2
    # Pemeriksaan silang dari komponen.
    assert u.dot(v) == 0 * 0 + 0 * 2 + 1 * 2

    # --- Contoh 1 (mudah): hasil kali titik = 2 ---
    assert u.dot(v) == 2
    assert u.dot(v) > 0  # sudut lancip (Teorema 2b)

    # --- Contoh slide pertemuan 6 §4.3 (2): sudut 60 derajat ---
    u2 = vec(2, -1, 1)
    v2 = vec(1, 1, 2)
    assert u2.dot(v2) == 3
    assert u2.norm() == sqrt(6)
    assert v2.norm() == sqrt(6)
    cos_teta = Rational(u2.dot(v2), 6)  # 3 / (sqrt(6)*sqrt(6)) = 3/6
    assert cos_teta == Rational(1, 2)
    assert acos(cos_teta) == pi / 3  # 60 derajat

    # --- Contoh Teorema 2 slide: jenis sudut dari tanda ---
    a = vec(1, -2, 3)
    b = vec(-3, 4, 2)
    w = vec(3, 6, 3)
    assert a.dot(b) == -5  # < 0 -> tumpul
    assert b.dot(w) == 21  # > 0 -> lancip
    assert a.dot(w) == 0  # = 0 -> tegak lurus

    # --- Contoh 2 (sedang): u.v = 3, teta = 60; triple Teorema 2 ---
    assert u2.dot(v2) == 3
    assert a.dot(b) == -5 and b.dot(w) == 21 and a.dot(w) == 0

    # --- Contoh slide pertemuan 6 §4.3 (Teorema 4): proyeksi ---
    pu = vec(2, -1, 3)
    pa = vec(4, -1, 2)
    assert pu.dot(pa) == 15
    assert pa.dot(pa) == 21  # ||a||^2
    scalar = Rational(15, 21)
    assert scalar == Rational(5, 7)
    proj = scalar * pa
    assert list(proj) == [Rational(20, 7), Rational(-5, 7), Rational(10, 7)]
    orth = pu - proj
    assert list(orth) == [Rational(-6, 7), Rational(-2, 7), Rational(11, 7)]
    # Dua cek: jumlah kembali ke u; komponen ortogonal tegak lurus a.
    assert proj + orth == pu
    assert orth.dot(pa) == 0

    # --- Contoh 3 (ujian): proyeksi + komponen ortogonal ---
    assert list(proj) == [Rational(20, 7), Rational(-5, 7), Rational(10, 7)]
    assert list(orth) == [Rational(-6, 7), Rational(-2, 7), Rational(11, 7)]

    # --- Soal hitungan subbab ini ---
    # al-05-02-001 (pg): (1,2,3).(4,-1,2) = 4-2+6 = 8 -> opsi B.
    assert vec(1, 2, 3).dot(vec(4, -1, 2)) == 8
    # al-05-02-002 (pg): (1,0,0).(1,1,0) = 1, cos = 1/sqrt(2) -> 45 -> B.
    assert vec(1, 0, 0).dot(vec(1, 1, 0)) == 1
    assert vec(1, 1, 0).norm() == sqrt(2)
    assert acos(Rational(1, 1) / sqrt(2)) == pi / 4
    # al-05-02-003 (pg): Aktivitas 3: (6,1,3).(4,0,-6) = 24-18 = 6 > 0
    # -> sudut lancip -> opsi A.
    assert vec(6, 1, 3).dot(vec(4, 0, -6)) == 6
    # al-05-02-004 (pg): proy (1,2,3) pada (1,0,1):
    # u.a = 4, ||a||^2 = 2 -> (4/2)(1,0,1) = (2,0,2) -> opsi A.
    ua, aa = vec(1, 2, 3), vec(1, 0, 1)
    assert ua.dot(aa) == 4 and aa.dot(aa) == 2
    assert list(Rational(4, 2) * aa) == [2, 0, 2]
    # al-05-02-005 (pg konseptual): proy_a u sejajar a (benar);
    # u - proy_a u tegak lurus a; proy_a u = 0 bila u tegak lurus a.
    assert proj.dot(pa) == proj.norm() * pa.norm()  # sejajar, searah
    assert orth.dot(pa) == 0  # tegak lurus

    # --- Cek bank soal bila sudah ada ---
    expected = {
        "al-05-02-001": "C",
        "al-05-02-002": "B",
        "al-05-02-003": "C",
        "al-05-02-004": "A",
        "al-05-02-005": "A",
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
        "ex-al-05-02-001": "2",
        "ex-al-05-02-002": "3,60;-5,21,0",
        "ex-al-05-02-003": "20/7,-5/7,10/7;-6/7,-2/7,11/7",
        "al-05-02-001": "8",
        "al-05-02-002": "45",
        "al-05-02-003": "6",
        "al-05-02-004": "2,0,2",
        "al-05-02-005": "A",
    }))


if __name__ == "__main__":
    main()
