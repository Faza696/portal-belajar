"""Verifikasi angka subbab AL 4.1 invers matriks.

Semua hitungan memakai Fraction (eksak) dan sympy untuk determinan,
adjoin, invers, dan OBE [A|I].
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/04-invers-matriks.yaml"
SUBBAB = "invers-matriks"


def det(rows):
    return F(Matrix(rows).det())


def minor_of(rows, i, j):
    """Determinan submatriks setelah baris i dan kolom j dicoret (0-based)."""
    sub = [
        [rows[r][c] for c in range(len(rows[0])) if c != j]
        for r in range(len(rows))
        if r != i
    ]
    return det(sub)


def cofactor_of(rows, i, j):
    """Kofaktor C_ij = (-1)^(i+j) * M_ij (indeks 0-based -> i+j genap = +)."""
    sign = 1 if (i + j) % 2 == 0 else -1
    return sign * minor_of(rows, i, j)


def cofactor_matrix(rows):
    n = len(rows)
    return [[cofactor_of(rows, i, j) for j in range(n)] for i in range(n)]


def adjugate(rows):
    cof = cofactor_matrix(rows)
    n = len(rows)
    return [[cof[j][i] for j in range(n)] for i in range(n)]


def inverse_2x2(rows):
    """Rumus slide P1: 1/(ad-bc) * [[d,-b],[-c,a]]."""
    a, b = rows[0]
    c, d = rows[1]
    delta = a * d - b * c
    assert delta != 0, "matriks singular, tidak punya invers"
    return [[F(d, delta), F(-b, delta)], [F(-c, delta), F(a, delta)]]


def inverse_via_adjugate(rows):
    """Rumus umum (pelengkap Anton/Leon): A^-1 = adj(A)/det(A)."""
    delta = det(rows)
    assert delta != 0, "matriks singular, tidak punya invers"
    adj = adjugate(rows)
    n = len(rows)
    return [[adj[i][j] / delta for j in range(n)] for i in range(n)]


def inverse_via_augmented(rows):
    """Metode OBE [A|I] (pelengkap Anton/Leon) via reduksi EBT eksak."""
    n = len(rows)
    aug = [list(rows[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    reduced, _pivots = Matrix(aug).rref()
    left = [[F(reduced[i, j]) for j in range(n)] for i in range(n)]
    assert left == [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)], (
        "sisi kiri [A|I] tidak menjadi I: matriks singular"
    )
    return [[F(reduced[i, n + j]) for j in range(n)] for i in range(n)]


def fmt(value):
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def fmt_mat(rows):
    """Matriks -> 'a,b;c,d' (baris dipisah ';', entri dipisah ',').

    Vektor kolom (satu kolom) diratakan dengan koma saja, mengikuti
    konvensi yang dipakai verifier lain, mis. '8,14,-6'.
    """
    if rows and all(len(row) == 1 for row in rows):
        return ",".join(fmt(row[0]) for row in rows)
    return ";".join(",".join(fmt(v) for v in row) for row in rows)


def _frac(text):
    """Ubah satu bilangan (desimal, pecahan, atau \\frac) menjadi Fraction."""
    s = str(text).strip().replace("\u2212", "-").replace("$", "").strip()
    sign = 1
    if s.startswith("-"):
        sign = -1
        s = s[1:].strip()
    elif s.startswith("+"):
        s = s[1:].strip()
    m = re.fullmatch(r"\\frac\{([+-]?\d+)\}\{([+-]?\d+)\}", s)
    if m:
        return sign * F(int(m.group(1)), int(m.group(2)))
    return sign * F(s)


def parse_pmatrix(text):
    """Ubah opsi LaTeX \\begin{pmatrix}...\\end{pmatrix} menjadi matriks Fraction."""
    m = re.search(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", str(text), re.S)
    assert m, f"opsi bukan pmatrix: {text!r}"
    rows = []
    for row in m.group(1).strip().split("\\\\"):
        cells = [c for c in row.strip().split("&")]
        assert cells and all(c.strip() for c in cells), f"baris kosong: {text!r}"
        rows.append([_frac(c) for c in cells])
    assert all(len(r) == len(rows[0]) for r in rows), f"matriks tak persegi panjang: {text!r}"
    return rows


def mat(rows):
    return Matrix(rows)


def main():
    # --- Contoh 1 (mudah): invers 2x2 slide P1 hlm. 11 ---
    A1 = [[2, -5], [-1, 3]]
    assert det(A1) == F(1)  # 2*3 - (-5)*(-1) = 6 - 5
    inv1 = inverse_2x2(A1)
    assert inv1 == [[F(3), F(5)], [F(1), F(2)]]
    # Cek A * A^-1 = I entri per entri.
    prod1 = mat(A1) * mat(inv1)
    assert prod1 == Matrix.eye(2)
    assert prod1[0, 0] == 1 and prod1[0, 1] == 0
    assert prod1[1, 0] == 0 and prod1[1, 1] == 1

    # --- Contoh 2 (sedang): invers 3x3 via adjoin, P2&3 §2.6 ---
    A2 = [[3, 2, -1], [1, 6, 3], [2, -4, 0]]
    cof2 = cofactor_matrix(A2)
    assert cof2 == [
        [F(12), F(6), F(-16)],
        [F(4), F(2), F(16)],
        [F(12), F(-10), F(16)],
    ]
    adj2 = adjugate(A2)
    assert adj2 == [
        [F(12), F(4), F(12)],
        [F(6), F(2), F(-10)],
        [F(-16), F(16), F(16)],
    ]
    assert det(A2) == F(64)
    assert mat(A2) * mat(adj2) == 64 * Matrix.eye(3)  # A*adj(A) = det(A) I
    inv2 = inverse_via_adjugate(A2)
    assert inv2 == [
        [F(3, 16), F(1, 16), F(3, 16)],
        [F(3, 32), F(1, 32), F(-5, 32)],
        [F(-1, 4), F(1, 4), F(1, 4)],
    ]
    # Cek A * A^-1 = I entri per entri (kesembilan hasil kali titik).
    prod2 = mat(A2) * mat(inv2)
    assert prod2 == Matrix.eye(3)
    for i in range(3):
        for j in range(3):
            assert prod2[i, j] == (1 if i == j else 0), f"entri ({i+1},{j+1}) gagal"
    # det(A^-1) = 1/det(A) dan (A^-1)^-1 = A.
    assert det(inv2) == F(1, 64)
    assert inverse_via_adjugate(inv2) == [[F(v) for v in row] for row in A2]

    # --- Contoh 3 (ujian): invers 3x3 via OBE [A|I] ---
    B = [[1, 2, 3], [0, 1, 4], [5, 6, 0]]
    assert det(B) == F(1)  # 1*(0-24) - 2*(0-20) + 3*(0-5) = -24+40-15
    # OBE langkah demi langkah (notasi b_i) pada [B|I], disimulasikan baris
    # demi baris; setiap langkah diperiksa terhadap matriks hasil di MDX.
    r1 = [1, 2, 3, 1, 0, 0]
    r2 = [0, 1, 4, 0, 1, 0]
    r3 = [5, 6, 0, 0, 0, 1]
    # b3 <- b3 - 5b1 -> (0,-4,-15 | -5,0,1)
    r3 = [r3[j] - 5 * r1[j] for j in range(6)]
    assert r3 == [0, -4, -15, -5, 0, 1]
    # b3 <- b3 + 4b2 -> (0,0,1 | -5,4,1)
    r3 = [r3[j] + 4 * r2[j] for j in range(6)]
    assert r3 == [0, 0, 1, -5, 4, 1]
    # b2 <- b2 - 4b3 -> (0,1,0 | 20,-15,-4)
    r2 = [r2[j] - 4 * r3[j] for j in range(6)]
    assert r2 == [0, 1, 0, 20, -15, -4]
    # b1 <- b1 - 3b3 -> (1,2,0 | 16,-12,-3)
    r1 = [r1[j] - 3 * r3[j] for j in range(6)]
    assert r1 == [1, 2, 0, 16, -12, -3]
    # b1 <- b1 - 2b2 -> (1,0,0 | -24,18,5)
    r1 = [r1[j] - 2 * r2[j] for j in range(6)]
    assert r1 == [1, 0, 0, -24, 18, 5]
    inv3 = inverse_via_augmented(B)
    assert inv3 == [
        [F(-24), F(18), F(5)],
        [F(20), F(-15), F(-4)],
        [F(-5), F(4), F(1)],
    ]
    # Kedua metode harus sepakat (adjoin vs [A|I]).
    assert inverse_via_adjugate(B) == inv3
    # Cek B * B^-1 = I entri per entri.
    prod3 = mat(B) * mat(inv3)
    assert prod3 == Matrix.eye(3)
    for i in range(3):
        for j in range(3):
            assert prod3[i, j] == (1 if i == j else 0), f"entri ({i+1},{j+1}) gagal"

    # --- Sifat-sifat invers ---
    # (AB)^-1 = B^-1 A^-1 (Aktivitas P1 No. 2), pada contoh konkret.
    C = [[1, 2], [0, 1]]
    D = [[2, 0], [1, 1]]
    assert inverse_2x2((mat(C) * mat(D)).tolist()) == (
        mat(inverse_2x2(D)) * mat(inverse_2x2(C))
    ).tolist()
    # (A^t)^-1 = (A^-1)^t dan (kA)^-1 = (1/k) A^-1.
    At_inv = inverse_2x2(mat(A1).T.tolist())
    assert At_inv == mat(inv1).T.tolist()
    assert inverse_2x2((2 * mat(A1)).tolist()) == (F(1, 2) * mat(inv1)).tolist()

    # --- Pemecahan Ax = b dan rumus A = U V^-1 (jembatan Bab 9) ---
    b_vec = [3, 1]
    x_vec = (mat(inv1) * Matrix(b_vec)).tolist()
    assert x_vec == [[14], [5]]
    assert (mat(A1) * Matrix([14, 5])).tolist() == [[3], [1]]  # substitusi balik
    V = [[1, 1], [0, 1]]
    U = [[2, 3], [1, 1]]
    A_uv = (mat(U) * mat(inverse_2x2(V))).tolist()
    assert A_uv == [[2, 1], [1, 0]]
    assert (mat(A_uv) * mat(V)).tolist() == U  # A V = U

    # --- Soal hitungan subbab ini ---
    # al-04-01-001: invers 2x2 P1 (lihat Contoh 1).
    # al-04-01-003: det [[1,2],[2,4]] = 0 -> singular.
    assert det([[1, 2], [2, 4]]) == F(0)
    # al-04-01-004: invers [[3,1],[5,2]] = [[2,-1],[-5,3]] (det 1).
    assert inverse_2x2([[3, 1], [5, 2]]) == [[F(2), F(-1)], [F(-5), F(3)]]
    # al-04-01-005: invers [[0,2],[3,0]] = [[0,1/3],[1/2,0]] (det -6).
    assert det([[0, 2], [3, 0]]) == F(-6)
    assert inverse_2x2([[0, 2], [3, 0]]) == [[F(0), F(1, 3)], [F(1, 2), F(0)]]
    # al-04-01-006: adj(A) P2&3 (lihat Contoh 2).
    # al-04-01-007: entri (1,1) A^-1 via adjoin = 12/64 = 3/16.
    assert adj2[0][0] / det(A2) == F(3, 16)
    # al-04-01-008: [A|I], b2 <- b2 - 3b1 pada [[1,2],[3,4]]:
    #   baris 2 menjadi (0,-2 | -3,1); entri (2,2) kanan = 1.
    assert [3 - 3 * 1, 4 - 3 * 2] == [0, -2]
    assert [0 - 3 * 1, 1 - 3 * 0] == [-3, 1]
    # al-04-01-011: x = A^-1 b untuk b = (1,2) -> (13,5).
    x11 = (mat(inv1) * Matrix([1, 2])).tolist()
    assert x11 == [[13], [5]]
    assert (mat(A1) * Matrix([13, 5])).tolist() == [[1], [2]]
    # al-04-01-012: invers [[1,2],[3,4]] via [A|I] = [[-2,1],[3/2,-1/2]].
    assert inverse_via_augmented([[1, 2], [3, 4]]) == [
        [F(-2), F(1)], [F(3, 2), F(-1, 2)],
    ]
    assert inverse_2x2([[1, 2], [3, 4]]) == [
        [F(-2), F(1)], [F(3, 2), F(-1, 2)],
    ]
    # al-04-01-013: A = U V^-1 (lihat atas); entri (1,2) = 1.
    assert A_uv[0][1] == 1
    # al-04-01-014: [A|I] untuk [[1,2],[2,4]] memberi baris nol di kiri.
    aug14 = Matrix([[1, 2, 1, 0], [2, 4, 0, 1]]).rref()[0]
    assert aug14[1, 0] == 0 and aug14[1, 1] == 0  # baris nol di kiri
    assert det([[1, 2], [2, 4]]) == F(0)
    # al-04-01-015: (A^-1)^-1 = A untuk A = diag(2,3).
    Adiag = [[2, 0], [0, 3]]
    assert inverse_2x2(Adiag) == [[F(1, 2), F(0)], [F(0), F(1, 3)]]
    assert inverse_2x2(inverse_2x2(Adiag)) == [[F(2), F(0)], [F(0), F(3)]]

    # --- Cek bank soal bila sudah ada ---
    expected = {
        "al-04-01-001": "C",
        "al-04-01-002": "B",
        "al-04-01-003": "D",
        "al-04-01-004": "D",
        "al-04-01-005": "A",
        "al-04-01-006": "B",
        "al-04-01-007": "C",
        "al-04-01-008": "D",
        "al-04-01-009": "B",
        "al-04-01-010": "A",
        "al-04-01-011": "C",
        "al-04-01-012": "A",
        "al-04-01-013": "A",
        "al-04-01-014": "B",
        "al-04-01-015": "C",
    }
    # hasil numerik (angka tunggal): nilai hasil harus sama dengan hitungan.
    # Untuk 003, hasil "0" adalah determinannya; opsi benarnya berupa
    # kalimat, jadi tidak ada cek parsing opsi untuk soal itu.
    numeric_hasil = {
        "al-04-01-003": "0",
        "al-04-01-007": "3/16",
        "al-04-01-008": "1",
        "al-04-01-013": "1",
    }
    # Soal yang opsi benarnya berupa angka: opsi itu harus bernilai sama.
    numeric_option = {
        "al-04-01-007": "3/16",
        "al-04-01-008": "1",
        "al-04-01-013": "1",
    }
    # hasil matriks/vektor: opsi benar (pmatrix) harus sama dengan hitungan.
    matrix = {
        "al-04-01-001": inv1,
        "al-04-01-004": [[F(2), F(-1)], [F(-5), F(3)]],
        "al-04-01-005": [[F(0), F(1, 3)], [F(1, 2), F(0)]],
        "al-04-01-006": adj2,
        "al-04-01-011": [[F(13)], [F(5)]],
        "al-04-01-012": [[F(-2), F(1)], [F(3, 2), F(-1, 2)]],
        "al-04-01-015": [[F(2), F(0)], [F(0), F(3)]],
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
            pilihan = soal.get("pilihan") or []
            idx = ord(str(soal["jawaban"])) - 65
            assert 0 <= idx < len(pilihan), f"jawaban {sid} di luar pilihan"
            if sid in numeric_hasil:
                assert str(soal.get("hasil")) == numeric_hasil[sid], (
                    f"hasil {sid} di bank ({soal.get('hasil')}) "
                    f"berbeda dari hitung ulang ({numeric_hasil[sid]})"
                )
            if sid in numeric_option:
                assert _frac(pilihan[idx]) == F(numeric_option[sid]), (
                    f"opsi jawaban {sid} ({pilihan[idx]}) "
                    f"bukan nilai hitung ulang ({numeric_option[sid]})"
                )
            if sid in matrix:
                assert str(soal.get("hasil")) == fmt_mat(matrix[sid]), (
                    f"hasil {sid} di bank ({soal.get('hasil')}) "
                    f"berbeda dari hitung ulang ({fmt_mat(matrix[sid])})"
                )
                assert parse_pmatrix(pilihan[idx]) == matrix[sid], (
                    f"opsi jawaban {sid} ({pilihan[idx]}) "
                    f"bukan matriks hitung ulang ({fmt_mat(matrix[sid])})"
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
        "ex-al-04-01-001": fmt_mat(inv1),
        "ex-al-04-01-002": fmt_mat(inv2),
        "ex-al-04-01-003": fmt_mat(inv3),
        "al-04-01-001": fmt_mat(inv1),
        "al-04-01-002": "B",
        "al-04-01-003": "0",
        "al-04-01-004": fmt_mat([[F(2), F(-1)], [F(-5), F(3)]]),
        "al-04-01-005": fmt_mat([[F(0), F(1, 3)], [F(1, 2), F(0)]]),
        "al-04-01-006": fmt_mat(adj2),
        "al-04-01-007": "3/16",
        "al-04-01-008": "1",
        "al-04-01-009": "B",
        "al-04-01-010": "A",
        "al-04-01-011": fmt_mat([[F(13)], [F(5)]]),
        "al-04-01-012": fmt_mat([[F(-2), F(1)], [F(3, 2), F(-1, 2)]]),
        "al-04-01-013": "1",
        "al-04-01-014": "B",
        "al-04-01-015": fmt_mat([[F(2), F(0)], [F(0), F(3)]]),
    }))


if __name__ == "__main__":
    main()
