"""Verifikasi angka subbab AL 5.1 vektor, norma, dan jarak.

Semua hitungan memakai sympy Matrix (eksak); norma dan jarak
diperiksa dalam bentuk akar eksak (sqrt). Keluaran baku: objek JSON
{id: hasil} untuk lint materi dan validasi soal.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, sqrt

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/05-vektor-ruang-2-dan-3.yaml"
SUBBAB = "vektor-norma-dan-jarak"


def vec(*components):
    return Matrix(components)


def main():
    # --- Contoh slide pertemuan 6 §4.1: v = (1,-3,2), w = (4,2,1) ---
    v = vec(1, -3, 2)
    w = vec(4, 2, 1)
    assert list(v + w) == [5, -1, 3]
    assert list(2 * v) == [2, -6, 4]
    assert list(-w) == [-4, -2, -1]
    assert list(v - w) == [-3, -5, 1]
    assert list(v + (-w)) == list(v - w)  # v - w = v + (-w)

    # --- Contoh 1 (mudah): v + w, 2v, ekuivalensi dengan a = (5,-1,3) ---
    a = vec(5, -1, 3)
    assert list(v + w) == [5, -1, 3]
    assert list(2 * v) == [2, -6, 4]
    assert a == v + w  # semua komponen sama -> ekuivalen
    assert (v + w).norm() == a.norm() == sqrt(35)
    assert v != w  # komponennya berbeda

    # --- Contoh 2 (sedang): norma dan jarak, pertemuan 6 §4.2 ---
    nv = vec(-3, 2, 1)
    assert nv.norm() ** 2 == 14
    assert nv.norm() == sqrt(14)
    assert (-nv).norm() == sqrt(14)  # tanda komponen tak berpengaruh
    P1 = vec(2, -1, -5)
    P2 = vec(4, -3, 1)
    dvec = P2 - P1
    assert list(dvec) == [2, -2, 6]
    assert dvec.dot(dvec) == 44
    assert dvec.norm() == sqrt(44) == 2 * sqrt(11)
    assert (P1 - P2).norm() == dvec.norm()  # jarak simetris

    # --- Contoh 3 (ujian) ---
    # (a) Translasi pertemuan 6: titik asal baru (k, l) = (4, 1), P(2, 0).
    assert 2 - 4 == -2 and 0 - 1 == -1
    # Translasi R3 (tambahan): titik asal baru (1, -2, 3), titik (4, 0, -1).
    assert list(vec(4, 0, -1) - vec(1, -2, 3)) == [3, 2, -4]
    # (b) Sifat distributif (f) Teorema 1: k(u + v) = ku + kv, k = 2.
    u = vec(1, -3, 2)
    assert list(2 * (u + w)) == [10, -2, 6]
    assert list(2 * u + 2 * w) == [10, -2, 6]
    assert 2 * (u + w) == 2 * u + 2 * w
    # (c) Jarak A(1, 2, 3) ke B(4, 6, 3): tripel Pythagoras 3-4-5.
    A = vec(1, 2, 3)
    B = vec(4, 6, 3)
    assert list(B - A) == [3, 4, 0]
    assert (B - A).dot(B - A) == 25
    assert (B - A).norm() == 5

    # --- Teorema 1: kedelapan sifat pada contoh numerik ---
    # u = (1,-3,2), v = (4,2,1), w0 = (0,5,-1); skalar k = 2, l = -3.
    w0 = vec(0, 5, -1)
    k, l = 2, -3
    zero = Matrix.zeros(3, 1)
    assert u + v == v + u  # (a) komutatif
    assert (u + v) + w0 == u + (v + w0)  # (b) asosiatif
    assert u + zero == zero + u == u  # (c) identitas nol
    assert u + (-u) == zero  # (d) invers aditif
    assert k * (l * u) == (k * l) * u  # (e) asosiatif skalar
    assert k * (u + v) == k * u + k * v  # (f) distributif
    assert (k + l) * u == k * u + l * u  # (g) distributif jumlah skalar
    assert 1 * u == u  # (h) identitas skalar
    # Dua aksioma ketertutupan (tidak tercantum di Teorema 1, berlaku
    # otomatis di R3 karena operasi komponen selalu menghasilkan vektor
    # R3 yang lain): hasil operasi tetap berdimensi 3.
    assert (u + v).rows == 3 and (k * u).rows == 3

    # --- Soal hitungan subbab ini ---
    # al-05-01-001 (pg): v + w = (5,-1,3) -> opsi B.
    assert list(v + w) == [5, -1, 3]
    # al-05-01-002 (pg): norma (-3,2,1) = sqrt(14) -> opsi B.
    assert nv.norm() == sqrt(14)
    # al-05-01-003 (pg): jarak P1-P2 = 2*sqrt(11) -> opsi A.
    assert dvec.norm() == 2 * sqrt(11)
    # al-05-01-004 (pg): translasi (2,0) dengan (k,l)=(4,1) -> (-2,-1).
    assert (2 - 4, 0 - 1) == (-2, -1)
    # al-05-01-005 (pg konseptual): u.v = v.u adalah sifat hasil kali
    # titik (Teorema 2), bukan bagian Teorema 1 -> opsi D.
    assert u.dot(v) == v.dot(u)  # benar sebagai fakta, tetapi bukan Teorema 1

    # --- Cek bank soal bila sudah ada ---
    expected = {
        "al-05-01-001": "B",
        "al-05-01-002": "B",
        "al-05-01-003": "A",
        "al-05-01-004": "A",
        "al-05-01-005": "D",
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
        "ex-al-05-01-001": "5,-1,3;2,-6,4",
        "ex-al-05-01-002": "√14,2√11",
        "ex-al-05-01-003": "-2,-1;10,-2,6;5",
        "al-05-01-001": "5,-1,3",
        "al-05-01-002": "√14",
        "al-05-01-003": "2√11",
        "al-05-01-004": "-2,-1",
        "al-05-01-005": "D",
    }))


if __name__ == "__main__":
    main()
