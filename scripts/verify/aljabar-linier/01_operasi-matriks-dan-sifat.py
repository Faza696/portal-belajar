"""Verifikasi angka subbab AL 1.2 operasi matriks dan sifat-sifatnya.

Semua hitungan memakai Fraction (eksak) dan sympy untuk operasi matriks.
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import os
import sys
from fractions import Fraction

from sympy import Matrix

F = Fraction


def fmt(value):
    """Format eksak: '2' untuk bulat, '3/2' untuk pecahan."""
    if isinstance(value, F):
        frac = value
    elif hasattr(value, "p") and hasattr(value, "q"):
        frac = F(value.p, value.q)
    else:
        frac = F(value)
    return str(frac.numerator) if frac.denominator == 1 else f"{frac.numerator}/{frac.denominator}"


def fmt_matrix(mat):
    """Matriks sebagai string 'a,b,c,d' baris demi baris (row-major)."""
    return ",".join(fmt(v) for row in mat.tolist() for v in row)


def _num(text):
    """Ubah teks opsi PG menjadi Fraction (toleran terhadap minus unicode)."""
    return F(str(text).strip().replace("\u2212", "-").replace("$", "").strip())


def main():
    # --- Matriks acuan §5 (aturan hitung) ---
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])
    C = Matrix([[2, 1], [0, 3]])
    Z = Matrix([[0, 0], [0, 0]])

    # --- Aturan a, b (Tema 1: komutatif & asosiatif penjumlahan) ---
    assert A + B == B + A == Matrix([[6, 8], [10, 12]])
    assert A + (B + C) == (A + B) + C == Matrix([[8, 9], [10, 15]])

    # --- Aturan h, i, j, k, l (Tema 4: skalar & penjumlahan) ---
    assert 2 * (B + C) == 2 * B + 2 * C == Matrix([[14, 14], [14, 22]])
    assert 2 * (B - C) == 2 * B - 2 * C == Matrix([[6, 10], [14, 10]])
    assert (2 + 3) * C == 2 * C + 3 * C == Matrix([[10, 5], [0, 15]])
    assert (3 - 2) * C == 3 * C - 2 * C == Matrix([[2, 1], [0, 3]])
    assert (2 * 3) * C == 2 * (3 * C) == Matrix([[12, 6], [0, 18]])

    # --- Aturan n, o, p (Tema 5: matriks nol & negatif) ---
    assert A + Z == Z + A == A
    assert A - A == Z
    assert Z - A == -A == Matrix([[-1, -2], [-3, -4]])

    # --- Contoh 1 (mudah): A + C dari slide dosen hlm. 6 ---
    A1 = Matrix([[5, 10], [2, -1], [6, 0]])
    C1 = Matrix([[0, 7], [-2, 8], [2, 1]])
    ex1 = A1 + C1
    assert ex1 == Matrix([[5, 17], [0, 7], [8, 1]])

    # --- Contoh 2 (sedang): 2A - B (A dari slide hlm. 7, B buatan) ---
    B2 = Matrix([[1, 3], [-2, 4], [0, 5]])
    assert 2 * A1 == Matrix([[10, 20], [4, -2], [12, 0]])
    ex2 = 2 * A1 - B2
    assert ex2 == Matrix([[9, 17], [6, -6], [12, -5]])

    # --- Contoh 3 (ujian): aturan (h), k = 3 ---
    # Kedua ruas dihitung terpisah lalu dibandingkan.
    A3 = Matrix([[1, 2], [-1, 0]])
    B3 = Matrix([[2, -1], [3, 4]])
    lhs = 3 * (A3 + B3)
    rhs = 3 * A3 + 3 * B3
    assert A3 + B3 == Matrix([[3, 1], [2, 4]])
    assert lhs == Matrix([[9, 3], [6, 12]])
    assert rhs == Matrix([[9, 3], [6, 12]])
    assert lhs == rhs
    ex3 = lhs

    # --- Soal hitungan subbab ini ---
    # al-01-02-001: A + B (opsi C).
    # al-01-02-002 (pg): entri (1,2) dari 2A - B = -6 -> opsi C.
    A_s2 = Matrix([[2, -1], [0, 3]])
    B_s2 = Matrix([[1, 4], [-2, 5]])
    s2 = 2 * A_s2 - B_s2
    assert s2 == Matrix([[3, -6], [2, 1]])
    # al-01-02-003 (pg pernyataan): hanya opsi A yang benar.
    assert A - B == Matrix([[-4, -4], [-4, -4]])
    assert B - A == Matrix([[4, 4], [4, 4]])
    assert A - B == -(B - A)  # A benar
    assert A - B != B - A  # B salah: penyangkal di atas
    # D salah: bila A = B, maka A - B = B - A = 0 (tidak selalu berbeda).
    sama = Matrix([[1, 2], [3, 4]])
    assert sama - sama == Matrix.zeros(2, 2)
    # al-01-02-004: 2(A + B) (opsi B); pengecoh: A+B, 2A+B, A+2B.
    A_s4 = Matrix([[1, 0], [2, 1]])
    B_s4 = Matrix([[0, 3], [-1, 2]])
    s4 = 2 * (A_s4 + B_s4)
    assert s4 == Matrix([[2, 6], [2, 6]])
    assert A_s4 + B_s4 == Matrix([[1, 3], [1, 3]])
    assert 2 * A_s4 + B_s4 == Matrix([[2, 3], [3, 4]])
    assert A_s4 + 2 * B_s4 == Matrix([[1, 6], [0, 5]])
    # al-01-02-005 (pg): entri (2,1) dari A - 2B = -10 -> opsi A.
    A_s5 = Matrix([[3, 1], [-2, 0]])
    B_s5 = Matrix([[1, -1], [4, 2]])
    s5 = A_s5 - 2 * B_s5
    assert s5 == Matrix([[1, 3], [-10, -4]])

    hasil = {
        "ex-al-01-02-001": fmt_matrix(ex1),
        "ex-al-01-02-002": fmt_matrix(ex2),
        "ex-al-01-02-003": fmt_matrix(ex3),
        "al-01-02-001": fmt_matrix(A + B),
        "al-01-02-002": fmt(s2[0, 1]),
        "al-01-02-004": fmt_matrix(s4),
        "al-01-02-005": fmt(s5[1, 0]),
    }

    # --- Cross-check bank YAML bila sudah ada ---
    here = os.path.dirname(os.path.abspath(__file__))
    bank = os.path.normpath(os.path.join(
        here, "..", "..", "..", "content", "statistika",
        "aljabar-linier", "soal", "01-pengantar-matriks.yaml",
    ))
    if os.path.exists(bank):
        try:
            import yaml
        except ImportError:
            print("peringatan: PyYAML tidak tersedia, lewati cross-check bank soal",
                  file=sys.stderr)
        else:
            with open(bank, encoding="utf-8") as fh:
                bank_soal = yaml.safe_load(fh) or []
            jawaban = {
                "al-01-02-001": "D",
                "al-01-02-002": "C",
                "al-01-02-003": "A",
                "al-01-02-004": "B",
                "al-01-02-005": "A",
            }
            numeric = {
                "al-01-02-002": "-6",
                "al-01-02-005": "-10",
            }
            for item in bank_soal:
                if item.get("subbab") != "operasi-matriks-dan-sifat":
                    continue
                sid = item["id"]
                assert sid in jawaban, f"soal tak dikenal di bank: {sid}"
                assert str(item["jawaban"]).strip() == jawaban[sid], (
                    f"jawaban {sid} di bank berbeda dari hitungan ulang"
                )
                if item.get("hitungan"):
                    assert str(item["hasil"]).strip() == hasil[sid], (
                        f"hasil {sid} di bank berbeda dari hitungan ulang"
                    )
                if sid in numeric:
                    pilihan = item.get("pilihan") or []
                    idx = ord(jawaban[sid]) - ord("A")
                    assert 0 <= idx < len(pilihan), f"jawaban {sid} di luar pilihan"
                    assert _num(pilihan[idx]) == F(numeric[sid]), (
                        f"opsi jawaban {sid} ({pilihan[idx]}) "
                        f"bukan nilai hitung ulang ({numeric[sid]})"
                    )
    else:
        print(f"peringatan: bank soal belum ada ({bank}), lewati cross-check",
              file=sys.stderr)

    print(json.dumps(hasil))


if __name__ == "__main__":
    main()
