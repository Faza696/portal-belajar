"""Verifikasi angka subbab AL 1.1 matriks: definisi, ordo, entri a_ij,
dan jenis matriks.

Semua hitungan memakai sympy Matrix (eksak) dan Fraction untuk
nilai pecahan. Keluaran baku: objek JSON {id: hasil} untuk lint materi
dan validasi soal.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/01-pengantar-matriks.yaml"
SUBBAB = "matriks-definisi-ordo-dan-jenis"


def fmt(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def _num(text):
    """Ubah teks opsi PG menjadi Fraction (toleran terhadap minus unicode)."""
    return F(str(text).strip().replace("\u2212", "-").replace("$", "").strip())


def is_zero_matrix(m):
    return all(entry == 0 for entry in m)


def is_identity_matrix(m):
    return m == Matrix.eye(m.rows)


def is_diagonal_matrix(m):
    if m.rows != m.cols:
        return False
    return all(m[i, j] == 0 for i in range(m.rows) for j in range(m.cols) if i != j)


def is_upper_triangular(m):
    if m.rows != m.cols:
        return False
    return all(m[i, j] == 0 for i in range(m.rows) for j in range(m.cols) if i > j)


def is_lower_triangular(m):
    if m.rows != m.cols:
        return False
    return all(m[i, j] == 0 for i in range(m.rows) for j in range(m.cols) if i < j)


def is_symmetric_matrix(m):
    if m.rows != m.cols:
        return False
    return m == m.T


def main():
    # --- Matriks contoh (a), (b), (c) pertemuan 1 hlm. 3-4 ---
    # (a) 2x3, (b) 2x1, (c) 2x2; ordo dibaca baris x kolom.
    ex_a = Matrix([[2, -5, 4], [0, 8, 3]])
    ex_b = Matrix([[9], [1]])
    ex_c = Matrix([[7, 0], [-6, 1]])
    assert ex_a.shape == (2, 3)
    assert ex_b.shape == (2, 1)
    assert ex_c.shape == (2, 2)
    assert ex_a[1, 2] == 3  # a_23 = 3 (baris 2, kolom 3; indeks 0-based: [1, 2])
    assert ex_a[0, 1] == -5  # a_12 = -5
    assert ex_a[1, 0] == 0  # a_21 = 0
    assert ex_c.rows == ex_c.cols  # (c) matriks kuadrat

    # --- Contoh 1 (mudah): membaca a_ij dari matriks 3x3 ---
    # Dua baris pertama = contoh (a) pertemuan 1; baris ketiga tambahan.
    A1 = Matrix([[2, -5, 4], [0, 8, 3], [1, -2, 6]])
    assert A1.shape == (3, 3)
    assert A1[1, 2] == 3  # a_23 = 3
    assert A1[2, 0] == 1  # a_31 = 1
    assert A1[0, 1] == -5  # a_12 = -5
    assert A1[2, 1] == -2  # a_32 = -2 (cek: berbeda dari a_23)
    assert A1[1, 2] != A1[2, 1]  # urutan indeks tidak boleh ditukar

    # --- Contoh 2 (sedang): kesamaan matriks B, E (pertemuan 1 hlm. 5) ---
    B = Matrix([[1, 3], [5, 7], [9, 11]])
    E = Matrix([[1, 2], [5, 6], [9, 10]])
    C = Matrix([[1, 3], [5, 7], [9, 11]])
    assert B.shape == E.shape == C.shape == (3, 2)
    assert B != E  # kolom kedua berbeda: 3 vs 2, 7 vs 6, 11 vs 10
    assert B[0, 1] != E[0, 1] and B[1, 1] != E[1, 1] and B[2, 1] != E[2, 1]
    assert B == C  # keenam entri sama
    assert all(B[i, j] == C[i, j] for i in range(3) for j in range(2))

    # --- Contoh 3 (ujian): klasifikasi lima matriks ---
    P = Matrix.eye(3)  # identitas
    Q = Matrix([[2, 0, 0], [0, -3, 0], [0, 0, 5]])  # diagonal
    R = Matrix([[1, 2, 3], [0, 4, 5], [0, 0, 6]])  # segitiga atas
    S = Matrix([[1, 2, 3], [2, 0, 4], [3, 4, 5]])  # simetris
    T = Matrix.zeros(3, 3)  # nol
    assert is_identity_matrix(P)
    assert is_diagonal_matrix(P) and is_symmetric_matrix(P)
    assert is_diagonal_matrix(Q) and not is_identity_matrix(Q)
    assert is_upper_triangular(R) and not is_diagonal_matrix(R)
    assert not is_lower_triangular(R)
    assert is_symmetric_matrix(S)
    assert not is_diagonal_matrix(S) and not is_upper_triangular(S)
    assert not is_lower_triangular(S)
    assert is_zero_matrix(T)
    assert is_diagonal_matrix(T) and is_symmetric_matrix(T)
    # Matriks segitiga bawah pada bagian definisi:
    L = Matrix([[1, 0, 0], [2, 3, 0], [4, 5, 6]])
    assert is_lower_triangular(L) and not is_upper_triangular(L)
    assert not is_diagonal_matrix(L)
    # Matriks simetris pada bagian definisi sama dengan S di atas.

    # --- Soal hitungan subbab ini ---
    # al-01-01-001 (pg, ordo contoh (a)): 2x3 -> opsi B; bukan hitungan.
    assert ex_a.shape == (2, 3)
    # al-01-01-002 (pg): a_23 dari contoh (a) = 3 -> opsi B.
    assert ex_a[1, 2] == 3
    # al-01-01-003 (pg pernyataan): hanya opsi A yang benar.
    assert B[0, 1] != E[0, 1]  # A benar: entri (1,2) berbeda, 3 vs 2
    assert B.shape == E.shape and B != E  # B salah: ukuran sama belum cukup
    assert B[0, 0] == E[0, 0]  # C salah: entri (1,1) sama, 1 = 1
    assert all(B[i, 0] == E[i, 0] for i in range(3)) and B != E  # D salah: kolom 1 sama belum cukup
    # al-01-01-004 (pg, simetris): hanya opsi B yang simetris.
    opt_a = Matrix([[1, 2], [3, 5]])
    opt_b = Matrix([[1, 2], [2, 5]])
    opt_c = Matrix([[2, 3], [4, 5]])
    opt_d = Matrix([[0, 7], [2, 0]])
    assert not is_symmetric_matrix(opt_a)
    assert is_symmetric_matrix(opt_b)
    assert not is_symmetric_matrix(opt_c)
    assert not is_symmetric_matrix(opt_d)
    # al-01-01-005 (pg): a_32 dari N = [[4,1,-3],[2,0,5],[-1,6,2]] = 6 -> opsi C.
    N = Matrix([[4, 1, -3], [2, 0, 5], [-1, 6, 2]])
    assert N[2, 1] == 6  # a_32 = 6 (baris 3, kolom 2)

    # --- Cek bank soal bila sudah ada ---
    expected = {
        "al-01-01-001": "B",
        "al-01-01-002": "D",
        "al-01-01-003": "A",
        "al-01-01-004": "B",
        "al-01-01-005": "C",
    }
    numeric = {
        "al-01-01-002": "3",
        "al-01-01-005": "6",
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
                assert str(soal.get("hasil")) == numeric[sid], (
                    f"hasil {sid} di bank ({soal.get('hasil')}) "
                    f"berbeda dari hitung ulang ({numeric[sid]})"
                )
                pilihan = soal.get("pilihan") or []
                idx = ord(expected[sid]) - ord("A")
                assert 0 <= idx < len(pilihan), f"jawaban {sid} di luar pilihan"
                assert _num(pilihan[idx]) == F(numeric[sid]), (
                    f"opsi jawaban {sid} ({pilihan[idx]}) "
                    f"bukan nilai hitung ulang ({numeric[sid]})"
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
        "ex-al-01-01-001": "3,1,-5",
        "ex-al-01-01-002": "B≠E,B=C",
        "ex-al-01-01-003": "identitas,diagonal,segitiga-atas,simetris,nol",
        "al-01-01-001": "B",
        "al-01-01-002": "3",
        "al-01-01-004": "B",
        "al-01-01-005": "6",
    }))


if __name__ == "__main__":
    main()
