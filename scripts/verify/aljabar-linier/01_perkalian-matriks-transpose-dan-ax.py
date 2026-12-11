"""Verifikasi angka subbab AL 1.3 perkalian matriks, transpose, dan Ax.

Semua hitungan memakai Fraction (eksak) dan sympy.
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Format hasil matriks: entri dalam satu baris dipisah koma, baris dipisah
titik koma; vektor kolom 3x1 menjadi "8,14,-6".

Bila bank soal content/statistika/aljabar-linier/soal/01-pengantar-matriks.yaml
sudah ada, skrip ini juga memeriksa setiap soal subbab
perkalian-matriks-transpose-dan-ax terhadap hitung ulang matematikanya.
Bila bank belum ada, skrip mencetak peringatan ke stderr dan tetap exit 0.
"""

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix

F = Fraction

SUBBAB = "perkalian-matriks-transpose-dan-ax"
BANK_PATH = (
    Path(__file__).resolve().parents[3]
    / "content/statistika/aljabar-linier/soal/01-pengantar-matriks.yaml"
)


def fmt(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def fmt_mat(mat):
    """Format matriks sympy: vektor kolom menjadi '8,14,-6' (koma saja);
    matriks umum menjadi 'a,b;c,d' (entri dalam baris dipisah koma,
    baris dipisah titik koma)."""
    if mat.cols == 1:
        return ",".join(fmt(F(entry)) for entry in mat)
    return ";".join(",".join(fmt(F(entry)) for entry in row) for row in mat.tolist())


def mat(rows):
    return Matrix([[F(v) for v in row] for row in rows])


def numbers_in(text):
    """Ambil semua bilangan bulat dari sebuah opsi jawaban (string LaTeX)."""
    return [int(v) for v in re.findall(r"-?\d+", text)]


def compute():
    """Hitung ulang semua hasil Contoh dan soal dari matematikanya."""
    out = {}

    # --- Intuisi (gambaran): Ax warung, A 3x2 kali x 2x1 ---
    a_warung = mat([[10, 15], [12, 14], [9, 16]])
    x_warung = mat([[3], [2]])
    assert fmt_mat(a_warung * x_warung) == "60,64,59"

    # --- Contoh 1 (mudah): contoh slide P1 hlm. 8 ---
    # A 3x2 kali B 2x1 = (8, 14, -6).
    a1 = mat([[0, 2], [-1, 3], [5, 1]])
    b1 = mat([[-2], [4]])
    ab1 = a1 * b1
    assert ab1.tolist() == [[F(8)], [F(14)], [F(-6)]]
    # Langkah tengah yang ditulis di materi:
    # (AB)11 = 0*(-2) + 2*4 = 8; (AB)21 = (-1)*(-2) + 3*4 = 14;
    # (AB)31 = 5*(-2) + 1*4 = -6.
    assert 0 * -2 + 2 * 4 == 8
    assert -1 * -2 + 3 * 4 == 14
    assert 5 * -2 + 1 * 4 == -6
    out["ex-al-01-03-001"] = fmt_mat(ab1)

    # --- Contoh 2 (sedang): (AB)^t = B^t A^t ---
    a2 = mat([[1, 2, 3], [4, 5, 6]])
    b2 = mat([[7, 8], [9, 10], [11, 12]])
    ab2 = a2 * b2
    assert ab2.tolist() == [[F(58), F(64)], [F(139), F(154)]]
    ab2_t = ab2.T
    bt_at = b2.T * a2.T
    assert ab2_t.tolist() == [[F(58), F(139)], [F(64), F(154)]]
    assert bt_at.tolist() == ab2_t.tolist()
    # Langkah tengah yang ditulis di materi (entri AB):
    # 1*7+2*9+3*11 = 58; 1*8+2*10+3*12 = 64;
    # 4*7+5*9+6*11 = 139; 4*8+5*10+6*12 = 154.
    assert 1 * 7 + 2 * 9 + 3 * 11 == 58
    assert 1 * 8 + 2 * 10 + 3 * 12 == 64
    assert 4 * 7 + 5 * 9 + 6 * 11 == 139
    assert 4 * 8 + 5 * 10 + 6 * 12 == 154
    out["ex-al-01-03-002"] = fmt_mat(ab2_t)

    # --- Contoh 3 (ujian): BC != CB, Bx, dan trace ---
    b3 = mat([[1, 2], [3, 4]])
    c3 = mat([[0, 1], [2, 3]])
    x3 = mat([[2], [-1]])
    bc = b3 * c3
    cb = c3 * b3
    assert bc.tolist() == [[F(4), F(7)], [F(8), F(15)]]
    assert cb.tolist() == [[F(3), F(4)], [F(11), F(16)]]
    assert bc != cb  # bukti konkret AB != BA
    bx = b3 * x3
    assert bx.tolist() == [[F(0)], [F(2)]]
    # Trace: tr(B) = 5, tr(C) = 3, tr(BC) = tr(CB) = 19.
    assert b3.trace() == 5
    assert c3.trace() == 3
    assert bc.trace() == 19
    assert cb.trace() == 19
    # Sifat trace yang dinyatakan di materi:
    # tr(B+C) = tr(B)+tr(C); tr(2B) = 2*tr(B); tr(B^t) = tr(B).
    assert (b3 + c3).trace() == b3.trace() + c3.trace()
    assert (2 * b3).trace() == 2 * b3.trace()
    assert b3.T.trace() == b3.trace()
    # Cek Bx sebagai kombinasi linear kolom-kolom B:
    # 2*(1,3) + (-1)*(2,4) = (0,2).
    assert 2 * b3[:, 0] - b3[:, 1] == bx
    out["ex-al-01-03-003"] = fmt_mat(bx)

    # --- Soal hitungan subbab ini ---
    # al-01-03-001: sama dengan Contoh 1 (AB dari slide P1).
    out["al-01-03-001"] = fmt_mat(ab1)
    # al-01-03-002 (pg): tr([[1,2,3],[4,5,6],[7,8,9]]) = 1+5+9 = 15 -> opsi B.
    out["al-01-03-002"] = fmt(mat([[1, 2, 3], [4, 5, 6], [7, 8, 9]]).trace())
    # al-01-03-003 (pg pernyataan): hanya opsi B yang benar; penyangkal:
    # A=[[1,2],[3,4]], B=[[0,1],[1,0]] memberi (AB)^t != A^t B^t
    # tetapi (AB)^t == B^t A^t.
    a_s3 = mat([[1, 2], [3, 4]])
    b_s3 = mat([[0, 1], [1, 0]])
    assert (a_s3 * b_s3).T != a_s3.T * b_s3.T  # A salah
    assert (a_s3 * b_s3).T == b_s3.T * a_s3.T  # B benar
    assert (a_s3 * b_s3).T != a_s3 * b_s3.T  # C salah: A tidak ditranspose
    assert (a_s3 * b_s3).T != a_s3.T * b_s3  # D salah: B tidak ditranspose
    # al-01-03-004: entri (2,1) dari BA dengan
    # A=[[1,3],[2,0]], B=[[4,1],[5,2]]: 5*1 + 2*2 = 9.
    a_s4 = mat([[1, 3], [2, 0]])
    b_s4 = mat([[4, 1], [5, 2]])
    ba_s4 = b_s4 * a_s4
    assert ba_s4.tolist() == [[F(6), F(12)], [F(9), F(15)]]
    out["al-01-03-004"] = fmt(ba_s4[1, 0])
    # al-01-03-005: tr(A) + entri pertama Ax dengan
    # A=[[1,2],[3,4]], x=[[2],[-1]]: tr(A) = 5, Ax = (0,2), jadi 5+0 = 5.
    a_s5 = mat([[1, 2], [3, 4]])
    x_s5 = mat([[2], [-1]])
    assert a_s5.trace() == 5
    assert (a_s5 * x_s5).tolist() == [[F(0)], [F(2)]]
    out["al-01-03-005"] = fmt(a_s5.trace() + (a_s5 * x_s5)[0])

    return out


def check_bank(results):
    """Periksa bank soal 01 terhadap hitung ulang, bila bank sudah ada."""
    if not BANK_PATH.exists():
        print(
            f"peringatan: bank soal belum ada ({BANK_PATH.name}), "
            "pemeriksaan bank dilewati",
            file=sys.stderr,
        )
        return
    import yaml

    bank = yaml.safe_load(BANK_PATH.read_text(encoding="utf-8"))
    soal_subbab = [s for s in bank if s.get("subbab") == SUBBAB]
    assert len(soal_subbab) >= 1, (
        f"bank {BANK_PATH.name} harus memuat 5 soal subbab {SUBBAB}, "
        f"ditemukan {len(soal_subbab)}"
    )
    # Jawaban yang diharapkan dari hitung ulang di atas.
    expected = {
        "al-01-03-001": ("pg", "C", [8, 14, -6]),
        "al-01-03-002": ("pg", "D", [15]),
        "al-01-03-003": ("pg", "B", None),
        "al-01-03-004": ("pg", "C", [9]),
        "al-01-03-005": ("pg", "A", [5]),
    }
    assert {s["id"] for s in soal_subbab} <= set(expected), (
        "id soal di bank tidak cocok dengan yang diharapkan untuk subbab ini"
    )
    for soal in soal_subbab:
        tipe, jawaban, angka = expected[soal["id"]]
        assert soal["tipe"] == tipe, f"{soal['id']}: tipe {soal['tipe']} != {tipe}"
        assert soal["jawaban"] == jawaban, (
            f"{soal['id']}: jawaban {soal['jawaban']} != {jawaban}"
        )
        if soal.get("hitungan"):
            assert soal.get("hasil") is not None, f"{soal['id']}: hasil kosong"
            assert str(soal["hasil"]) == results[soal["id"]], (
                f"{soal['id']}: hasil {soal['hasil']} != {results[soal['id']]}"
            )
        if tipe == "pg" and angka is not None:
            idx = ord(soal["jawaban"]) - ord("A")
            assert 0 <= idx < len(soal["pilihan"]), f"{soal['id']}: huruf di luar opsi"
            assert numbers_in(soal["pilihan"][idx]) == angka, (
                f"{soal['id']}: opsi {soal['jawaban']} tidak memuat {angka}"
            )
        if tipe == "isian":
            assert str(soal["jawaban"]) == results[soal["id"]], (
                f"{soal['id']}: jawaban isian {soal['jawaban']} != {results[soal['id']]}"
            )


def main():
    results = compute()
    check_bank(results)
    print(json.dumps(results))


if __name__ == "__main__":
    main()
