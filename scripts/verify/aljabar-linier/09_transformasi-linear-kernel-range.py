"""Verifikasi angka subbab AL 9.1 transformasi linear, kernel dan range.

Semua hitungan memakai Fraction (eksak) dengan RREF dan invers sendiri.
Skrip memeriksa:
- dua syarat transformasi linear (aditivitas dan homogenitas) pada Contoh 1
  T(x,y) = (x-y, -x, y) dan Contoh 3 dosen T(a+bx+cx^2) = (a-b, a-c),
  termasuk T(1,2) dan T(1+x+2x^2);
- penyangkal Contoh 2 dosen: T(A) = det A memberi T(alpha A) = alpha^2 det A,
  bukan alpha det A (ekspansi benar det = a1*a4 - a2*a3; slide menulis
  pasangan indeks a1*a2 - a3*a4, dicatat sebagai selisih penulisan);
- matriks standar Contoh 4 dosen [[1,-1],[-1,0],[0,1]] dan citra basis standar;
- Contoh 5 dosen: A = [U][V]^{-1} = [[0,1,0],[-1,2,2]] dan T(1,-1,2) = -1+x;
- Contoh 6 dosen: koordinat 1-x+x^2 terhadap basis (1+x, -x+x^2, 1+x-x^2)
  adalah (0,2,1) dan citranya (4,5,0);
- Latihan 3 No. 1 (T(a,b,c) = (a-2b, a+c) linear; Ker = span{(2,1,-2)},
  R = R^2), No. 2 (T(3-x) = 1-4x+4x^2), No. 3-4 (matriks dari dua citra
  dan T(1,3) = (-47,4,-9));
- kernel dan range lewat matriks transformasi: Ker(T) = Null(A) dan
  R(T) = Col(A), dimensi keduanya, dan dim Ker + dim R = dim domain
  (jembatan Bab 8; definisi Ker/Range tidak ada pada ekstrak dosen,
  jadi ditulis dari definisi baku yang konsisten dengan matriks);
- pola UAS 2025 A.6-A.8 dari foto "UAS ALIN 2025 (BU ANIT).jpg"
  (ADA di repo, research/aljabar-linier/sumber/): A.6 penyangkal spesifik
  T(x,y) = x+y+3; A.7 keanggotaan Ker(T) dan A.8 keanggotaan R(T) untuk
  T(x,y) = (x+y, x+y);
- kunci bank soal: huruf jawaban PG plus nilai numerik opsi yang ditunjuk
  untuk soal hitungan (003, 005, 010, 011, 013, 014, 015), dan nilai
  kebenaran tiap opsi untuk soal pernyataan (002, 006, 007, 008, 009, 012).

Sumber: P13. Transformasi linear.pdf hlm. 1-11 (definisi, Contoh 1-6,
teorema citra kombinasi basis, Latihan 3 No. 1-4; No. 5 tidak ada pada
scan), 11112026.pdf hlm. 21-29, 30-32 (definisi, Contoh 1-3), dan
materi dan bahas kuis tahun lalu.pdf hlm. 1-5 (papan definisi dan T(1,2)).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/09-transformasi-linear.yaml"
SUBBAB = "transformasi-linear-kernel-range"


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


def matvec(rows, vec):
    return tuple(sum(F(a) * F(x) for a, x in zip(row, vec)) for row in rows)


def matmul(left, right):
    return [
        [sum(F(a) * F(b) for a, b in zip(row, col)) for col in zip(*right)]
        for row in left
    ]


def inverse(rows):
    """Invers eksak lewat OBE pada [A | I]; None bila singular."""
    n = len(rows)
    aug = [[F(x) for x in row] + [F(1) if i == j else F(0) for j in range(n)]
           for i, row in enumerate(rows)]
    reduced, pivots = rref(aug)
    if pivots != list(range(n)):
        return None
    return [row[n:] for row in reduced]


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


def basis_col(rows):
    """Basis Col(A) dari kolom AWAL pada posisi pivot."""
    _, pivots = rref(rows)
    cols = [tuple(row[j] for row in rows) for j in range(len(rows[0]))]
    return [cols[j] for j in pivots]


def rank_of(rows):
    return len(rref(rows)[1])


def det2(a, b, c, d):
    return F(a) * F(d) - F(b) * F(c)


def parse_frac(text):
    """Pecahan eksak dari teks ('-3', '1/2', '0.5')."""
    text = str(text).strip()
    if "/" in text:
        num, den = text.split("/")
        return F(int(num), int(den))
    return F(text)


def parse_int_option(text):
    """Ambil bilangan bulat dari teks opsi PG (mis. '$5$' -> 5, '$-2$' -> -2)."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip()
    return int(cleaned)


def parse_vec_option(text):
    """Ambil vektor dari teks opsi PG ('$(11, 1)$' atau Span{(1, 2, 3)})."""
    m = re.search(r"\(([^()]*)\)", str(text))
    if not m:
        raise ValueError(f"tidak ada vektor pada opsi {text!r}")
    return tuple(parse_frac(x) for x in m.group(1).split(","))


def parse_mat_option(text):
    """Ambil matriks dari opsi pmatrix LaTeX ('$\\begin{pmatrix} 2 & 1 \\\\ 1 & -3 \\end{pmatrix}$')."""
    cleaned = str(text).replace("$", "")
    m = re.search(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", cleaned, re.S)
    if not m:
        raise ValueError(f"tidak ada pmatrix pada opsi {text!r}")
    body = m.group(1)
    rows = []
    for row in body.split("\\\\"):
        row = row.strip()
        if not row:
            continue
        rows.append(tuple(parse_frac(x) for x in row.split("&")))
    return tuple(rows)


def parse_hasil_vec(text):
    """Hasil vektor '11,1' -> (11, 1); hasil matriks '2,1;1,-3' -> ((2,1),(1,-3))."""
    text = str(text).strip()
    if ";" in text:
        return tuple(
            tuple(parse_frac(x) for x in row.split(","))
            for row in text.split(";")
        )
    return tuple(parse_frac(x) for x in text.split(","))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Contoh 1 (mudah, sumber P13 hlm. 2-3): T(x,y) = (x-y, -x, y) ---
    def t1(vec):
        x, y = vec
        return (F(x) - F(y), -F(x), F(y))

    assert t1((1, 2)) == (F(-1), F(-1), F(2))
    # Aditivitas dan homogenitas diperiksa pada pasangan/ skalar konkret;
    # pembuktian umumnya per koordinat ditulis di MDX.
    u, v = (2, 5), (-3, 1)
    assert t1((u[0] + v[0], u[1] + v[1])) == tuple(
        a + b for a, b in zip(t1(u), t1(v)))
    alpha = F(3, 2)
    assert t1((alpha * u[0], alpha * u[1])) == tuple(alpha * a for a in t1(u))
    assert t1((0, 0)) == (F(0), F(0), F(0))
    details["ex-al-09-01-001"] = {"T(1,2)": t1((1, 2))}

    # --- Contoh 2 dosen (penyangkal, P13 hlm. 4): T(A) = det A bukan linear ---
    # det [[a1,a2],[a3,a4]] = a1*a4 - a2*a3 (ekspansi benar).
    assert det2(1, 0, 0, 1) == 1
    assert det2(2, 0, 0, 2) == 4  # T(2I) = 4, sedangkan 2*T(I) = 2
    assert det2(2, 0, 0, 2) == 2 ** 2 * det2(1, 0, 0, 1)  # alpha^2 det A
    assert det2(2, 0, 0, 2) != 2 * det2(1, 0, 0, 1)
    details["contoh-2-det"] = {"T(2I)": 4, "2*T(I)": 2}

    # --- Contoh 3 dosen (prosa, P13 hlm. 4-6): T(a+bx+cx^2) = (a-b, a-c) ---
    def t3(coef):
        a, b, c = coef
        return (F(a) - F(b), F(a) - F(c))

    assert t3((1, 1, 2)) == (F(0), F(-1))  # T(1+x+2x^2); slide menulis (0,0)
    p, q = (3, -1, 2), (1, 4, -5)
    assert t3(tuple(a + b for a, b in zip(p, q))) == tuple(
        a + b for a, b in zip(t3(p), t3(q)))
    assert t3(tuple(alpha * a for a in p)) == tuple(alpha * a for a in t3(p))
    # Matriks terhadap basis standar P2 dan R2: kolom adalah citra basis.
    a_t3 = [[1, -1, 0], [1, 0, -1]]
    for coef in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 3, 5)]:
        assert matvec(a_t3, coef) == t3(coef)
    # Ker(T3) = span{1+x+x^2}, R(T3) = R^2; 1 + 2 = 3 = dim P2.
    assert basis_null(a_t3) == [(F(1), F(1), F(1))]
    assert rank_of(a_t3) == 2
    details["contoh-3-dosen"] = {"T(1+x+2x^2)": t3((1, 1, 2)), "Ker": basis_null(a_t3)}

    # --- Contoh 4 dosen (prosa, P13 hlm. 6): matriks standar Contoh 1 ---
    a_std = [[1, -1], [-1, 0], [0, 1]]
    for vec in [(1, 0), (0, 1), (1, 2), (-4, 7)]:
        assert matvec(a_std, vec) == t1(vec)
    assert matvec(a_std, (1, 0)) == (F(1), F(-1), F(0))   # kolom 1 = T(e1)
    assert matvec(a_std, (0, 1)) == (F(-1), F(0), F(1))   # kolom 2 = T(e2)
    # Ker = {0}, Range = Col(A) berdimensi 2; 0 + 2 = 2 = dim R^2.
    assert basis_null(a_std) == []
    assert basis_col(a_std) == [(F(1), F(-1), F(0)), (F(-1), F(0), F(1))]
    # (0,0,1) bukan hasil: setiap vektor Col(A) berjumlah koordinat 0.
    assert sum(matvec(a_std, (1, 2))) == 0 and sum((0, 0, 1)) == 1
    details["contoh-4-dosen"] = {"A": a_std, "Ker": [], "dim Range": 2}

    # --- Contoh 5 dosen (sedang, P13 hlm. 7-9): A = [U][V]^{-1} ---
    v_mat = [[1, 0, 0], [1, 1, 0], [-1, -1, 1]]       # kolom v1, v2, v3
    u_mat = [[1, 1, 0], [-1, 0, 2]]                    # koordinat p1, p2, p3 thd B=(1,x)
    v_inv = inverse(v_mat)
    assert v_inv == [[F(1), F(0), F(0)], [F(-1), F(1), F(0)], [F(0), F(1), F(1)]]
    a5 = matmul(u_mat, v_inv)
    assert a5 == [[F(0), F(1), F(0)], [F(-1), F(2), F(2)]]
    assert matvec(a5, (1, -1, 2)) == (F(-1), F(1))     # -1 + x terhadap B
    # Cek A v_i = p_i untuk ketiga vektor basis.
    for col, expect in zip(zip(*v_mat), zip(*u_mat)):
        assert matvec(a5, col) == tuple(F(x) for x in expect)
    details["ex-al-09-01-002"] = {"A": a5, "T(1,-1,2) koord B": matvec(a5, (1, -1, 2))}

    # --- Contoh 6 dosen (prosa, P13 hlm. 9-10): citra kombinasi basis ---
    # Basis P2: b1=1+x, b2=-x+x^2, b3=1+x-x^2; target 1-x+x^2.
    b_cols = [[1, 0, 1], [1, -1, 1], [0, 1, -1]]  # koefisien (1, x, x^2) per basis
    target = [1, -1, 1]
    aug = [row + [target[i]] for i, row in enumerate(b_cols)]
    red6, piv6 = rref(aug)
    assert piv6 == [0, 1, 2]
    coords6 = tuple(red6[i][3] for i in range(3))
    assert coords6 == (F(0), F(2), F(1))
    images6 = [(0, 1, 2), (1, 2, 0), (2, 1, 0)]
    t6 = tuple(sum(coords6[i] * F(images6[i][j]) for i in range(3)) for j in range(3))
    assert t6 == (F(4), F(5), F(0))
    details["contoh-6-dosen"] = {"koordinat": coords6, "T(1-x+x^2)": t6}

    # --- Ilustrasi §5: Latihan 3 No. 1 + kernel/range ---
    # No. 1: T(a,b,c) = (a-2b, a+c), matriks [[1,-2,0],[1,0,1]].
    a_no1 = [[1, -2, 0], [1, 0, 1]]
    assert rank_of(a_no1) == 2
    ker_no1 = basis_null(a_no1)
    assert ker_no1 == [(F(-1), F(-1, 2), F(1))]  # peubah bebas c = 1
    ker_no1_int = (F(2), F(1), F(-2))  # kelipatan -2: vektor basis bulat
    assert tuple(-2 * x for x in ker_no1[0]) == ker_no1_int
    assert matvec(a_no1, ker_no1[0]) == (F(0), F(0))
    assert matvec(a_no1, ker_no1_int) == (F(0), F(0))
    assert basis_col(a_no1) == [(F(1), F(1)), (F(-2), F(0))]  # Range = R^2
    assert len(ker_no1) + rank_of(a_no1) == 3  # dim Ker + dim Range = dim R^3
    details["latihan-no1-ker-range"] = {"Ker basis": ker_no1, "dim Ker": 1, "dim Range": 2}

    # --- Latihan 3 No. 2 (prosa): T(3-x) dari dua citra ---
    # 3-x = 2(2+x) - 1(1+3x); T = 2(4-x+x^2) - (7+2x-2x^2) = 1-4x+4x^2.
    sol2, piv2 = rref([[2, 1, 3], [1, 3, -1]])
    assert piv2 == [0, 1] and (sol2[0][2], sol2[1][2]) == (F(2), F(-1))
    t_no2 = tuple(2 * F(a) - F(b) for a, b in zip((4, -1, 1), (7, 2, -2)))
    assert t_no2 == (F(1), F(-4), F(4))
    details["latihan-no2"] = {"koef": (2, -1), "T(3-x) koef": t_no2}

    # --- Contoh ujian (Latihan 3 No. 3-4): matriks dari dua citra ---
    v34 = [[1, -3], [-2, 5]]
    u34 = [[3, 1], [-1, 2], [1, -1]]
    v34_inv = inverse(v34)
    assert v34_inv == [[F(-5), F(-3)], [F(-2), F(-1)]]
    a34 = matmul(u34, v34_inv)
    assert a34 == [[F(-17), F(-10)], [F(1), F(1)], [F(-3), F(-2)]]
    assert matvec(a34, (1, -2)) == (F(3), F(-1), F(1))
    assert matvec(a34, (-3, 5)) == (F(1), F(2), F(-1))
    assert matvec(a34, (1, 3)) == (F(-47), F(4), F(-9))
    details["ex-al-09-01-003"] = {"A": a34, "T(1,3)": matvec(a34, (1, 3))}

    # --- Pola UAS 2025 A.6-A.8 (foto "UAS ALIN 2025 (BU ANIT).jpg") ---
    # A.6: T(x,y) = x+y+3 bukan linear; penyangkal spesifik T(0,0) = 3.
    def t_uas6(x, y):
        return F(x) + F(y) + 3

    assert t_uas6(0, 0) == 3 and t_uas6(0, 0) != 0
    assert t_uas6(1, 0) == 4 and t_uas6(1, 0) + t_uas6(0, 0) == 7  # aditivitas gagal
    # A.7/A.8: T(x,y) = (x+y, x+y); Ker = garis x+y = 0; R = garis y = x.
    def t_uas78(x, y):
        return (F(x) + F(y), F(x) + F(y))

    a7_nonanggota = [(1, -2), (1, 1), (-2, 1), (-3, 2)]
    a7_anggota = [(-1, 1), (2, -2), (3, -3)]
    for vec in [(1, -2), (-1, 1), (1, 1), (-2, 1), (2, -2), (-3, 2), (3, -3)]:
        assert (t_uas78(*vec) != (0, 0)) == (vec in a7_nonanggota)
        assert (t_uas78(*vec) == (0, 0)) == (vec in a7_anggota)
    a8_anggota = [(-1, -1), (1, 1), (2, 2), (3, 3)]
    for vec in [(-1, -2), (-1, -1), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3)]:
        assert (vec[0] == vec[1]) == (vec in a8_anggota)
    details["uas-a6-a8"] = {"A.6 T(0,0)": 3, "A.7 bukan anggota": a7_nonanggota,
                            "A.8 anggota": a8_anggota}

    # --- Soal hitungan baru ---
    # al-09-01-010: matriks standar T(x,y) = (2x+y, x-3y).
    a10 = [[F(2), F(1)], [F(1), F(-3)]]
    assert matvec(a10, (1, 0)) == (F(2), F(1)) and matvec(a10, (0, 1)) == (F(1), F(-3))
    # al-09-01-011: rank T(x,y,z) = (x-y, y+z).
    a11 = [[1, -1, 0], [0, 1, 1]]
    assert rank_of(a11) == 2 and len(basis_null(a11)) == 1
    # al-09-01-013: A = [U][V]^{-1} untuk v1=(1,1), v2=(1,-1).
    v13 = [[1, 1], [1, -1]]
    u13 = [[3, 1], [1, -1]]
    a13 = matmul(u13, inverse(v13))
    assert a13 == [[F(2), F(1)], [F(0), F(1)]]
    assert matvec(a13, (1, 1)) == (F(3), F(1)) and matvec(a13, (1, -1)) == (F(1), F(-1))
    # al-09-01-014: T(2+3x) = 2T(1) + 3T(x).
    assert tuple(2 * F(a) + 3 * F(b) for a, b in zip((1, 2), (3, -1))) == (F(11), F(1))
    # al-09-01-015: Ker(T) untuk T(x,y,z) = (x+y-z, 2x-y).
    a15 = [[1, 1, -1], [2, -1, 0]]
    ker15 = basis_null(a15)
    assert ker15 == [(F(1, 3), F(2, 3), F(1))]  # arah (1,2,3)
    assert matvec(a15, (1, 2, 3)) == (F(0), F(0))
    for vec in [(1, -2, 3), (1, 2, -3), (3, 2, 1)]:
        assert matvec(a15, vec) != (F(0), F(0))
    details["soal-baru"] = {"010 A": a10, "011 rank": 2, "013 A": a13,
                            "014 T(2+3x)": (11, 1), "015 Ker": ker15}

    # --- Nilai kebenaran tiap opsi soal pernyataan ---
    # al-09-01-002: D benar (T(2I)=4, 2T(I)=2); A salah (T(0)=0 hanya saringan);
    # C salah (det(alpha A) = alpha^2 det A); B salah (det I = 1 tidak relevan).
    assert det2(2, 0, 0, 2) == 4 and 2 * det2(1, 0, 0, 1) == 2
    assert det2(0, 0, 0, 0) == 0
    # al-09-01-006: B benar (dim Ker + dim R = dim V); A salah (Contoh 1 dosen:
    # 0 + 2 = 2 = dim R^2, sedangkan dim W = 3); D salah (Ker subset V dan
    # R subset W, bukan sebaliknya).
    assert len(basis_null(a_std)) + rank_of(a_std) == 2 and len(a_std[0]) == 2
    # al-09-01-007: C benar (T(0,0)=3); B/A/D hanya nilai tanpa bandingan.
    assert t_uas6(0, 0) == 3 and t_uas6(1, 0) == 4 and t_uas6(0, 1) == 4 and t_uas6(1, 1) == 5
    # al-09-01-008: C bukan anggota Ker (1+(-2)=-1); B/A/D anggota (jumlah 0).
    assert t_uas78(1, -2) != (0, 0)
    assert t_uas78(-1, 1) == (0, 0) and t_uas78(2, -2) == (0, 0) and t_uas78(-3, 3) == (0, 0)
    # al-09-01-009: B anggota R (3,3); A/C/D bukan (komponen tak sama).
    assert t_uas78(3, 0) == (F(3), F(3))
    assert (2, 1)[0] != (2, 1)[1] and (-1, -2)[0] != (-1, -2)[1] and (0, 1)[0] != (0, 1)[1]
    # al-09-01-012: B benar (Ker={0} injektif; R bidang di R^3 tidak surjektif).
    assert basis_null(a_std) == [] and rank_of(a_std) == 2
    details["opsi pernyataan"] = {"002": "D", "006": "B", "007": "C",
                                  "008": "C", "009": "B", "012": "B"}

    # --- Cek kunci bank soal subbab ini ---
    # (huruf, jenis, nilai): jenis "int" | "vec" | "mat"; None untuk konseptual.
    expected = {
        "al-09-01-001": ("D", None, None),
        "al-09-01-002": ("D", None, None),
        "al-09-01-003": ("C", "int", "1"),
        "al-09-01-004": ("B", None, None),
        "al-09-01-005": ("A", "int", "-47"),
        "al-09-01-006": ("B", None, None),
        "al-09-01-007": ("C", None, None),
        "al-09-01-008": ("C", None, None),
        "al-09-01-009": ("B", None, None),
        "al-09-01-010": ("D", "mat", "2,1;1,-3"),
        "al-09-01-011": ("C", "int", "2"),
        "al-09-01-012": ("B", None, None),
        "al-09-01-013": ("A", "mat", "2,1;0,1"),
        "al-09-01-014": ("A", "vec", "11,1"),
        "al-09-01-015": ("A", "vec", "1,2,3"),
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
            letter, kind, value = expected[sid]
            assert str(soal["jawaban"]) == letter, (
                f"jawaban {sid} di bank ({soal['jawaban']}) "
                f"berbeda dari hitung ulang ({letter})"
            )
            assert soal.get("tipe") == "pg", f"soal {sid} harus pg, bukan {soal.get('tipe')}"
            if kind is not None:
                idx = ord(letter) - ord("A")
                opsi = soal["pilihan"][idx]
                if kind == "int":
                    got = parse_int_option(opsi)
                    assert str(got) == value, (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                elif kind == "vec":
                    got = parse_vec_option(opsi)
                    assert got == parse_hasil_vec(value), (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                elif kind == "mat":
                    got = parse_mat_option(opsi)
                    assert got == parse_hasil_vec(value), (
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
        "ex-al-09-01-001": "-1,-1,2",
        "ex-al-09-01-002": "-1,1",
        "ex-al-09-01-003": "-47,4,-9",
        "al-09-01-003": "1",
        "al-09-01-005": "-47",
        "al-09-01-010": "2,1;1,-3",
        "al-09-01-011": "2",
        "al-09-01-013": "2,1;0,1",
        "al-09-01-014": "11,1",
        "al-09-01-015": "1,2,3",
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

    # Grafik 1: T R^2 -> R^3 (Contoh 1/4): kisi domain dipetakan ke bidang Range
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1)
    for t in np.linspace(-2, 2, 5):
        ax.plot([-2, 2], [t, t], color="#1f77b4", alpha=0.35, lw=1)
        ax.plot([t, t], [-2, 2], color="#2ca02c", alpha=0.35, lw=1)
    ax.quiver(0, 0, 1, 0, color="#1f77b4", lw=2, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, 0, 1, color="#2ca02c", lw=2, angles="xy", scale_units="xy", scale=1)
    ax.plot([1], [2], "o", color="#d62728")
    ax.annotate("(1, 2)", (1, 2), textcoords="offset points", xytext=(6, 6), color="#d62728")
    ax.text(1.05, 0.1, "e₁", color="#1f77b4")
    ax.text(0.1, 1.05, "e₂", color="#2ca02c")
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_aspect("equal")
    ax.set_title("Domain R²: kisi dan titik (1, 2)")
    ax.set_xlabel("x"); ax.set_ylabel("y")

    ax = fig.add_subplot(1, 2, 2, projection="3d")
    te1 = np.array([1.0, -1.0, 0.0])
    te2 = np.array([-1.0, 0.0, 1.0])
    ss, tt = np.meshgrid(np.linspace(-1, 2, 8), np.linspace(-1, 2, 8))
    ax.plot_surface(ss * te1[0] + tt * te2[0], ss * te1[1] + tt * te2[1],
                    ss * te1[2] + tt * te2[2], color="#9467bd", alpha=0.15)
    for vec, color, label in [(te1, "#1f77b4", "T(e₁) = (1, -1, 0)"),
                              (te2, "#2ca02c", "T(e₂) = (-1, 0, 1)")]:
        ax.quiver(0, 0, 0, *vec, color=color, lw=2, arrow_length_ratio=0.08)
        ax.text(vec[0] + 0.1, vec[1] + 0.1, vec[2] + 0.15, label, color=color, fontsize=9)
    t12 = np.array([-1.0, -1.0, 2.0])
    ax.quiver(0, 0, 0, *t12, color="#d62728", lw=2, arrow_length_ratio=0.06)
    ax.text(t12[0] - 0.2, t12[1] + 0.1, t12[2] + 0.15, "T(1, 2) = (-1, -1, 2)",
            color="#d62728", fontsize=9)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 1.2); ax.set_zlim(-1.2, 2.4)
    ax.set_title("Range di R³: bidang span{T(e₁), T(e₂)}, dim 2")
    ax.set_xlabel("x₁"); ax.set_ylabel("x₂"); ax.set_zlabel("x₃")
    fig.tight_layout()
    fig.savefig(out_dir / "transformasi-linear-peta.png")
    plt.close(fig)

    # Grafik 2: Ker Latihan No. 1 (garis di R^3) + dim Ker + dim Range
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    ker = np.array([2.0, 1.0, -2.0])
    ts = np.linspace(-1.4, 1.4, 20)
    ax.plot(ts * ker[0], ts * ker[1], ts * ker[2], color="#d62728", lw=2)
    ax.quiver(0, 0, 0, *ker, color="#d62728", lw=2, arrow_length_ratio=0.08)
    ax.text(ker[0] + 0.15, ker[1] + 0.15, ker[2] + 0.15, "(2, 1, -2)", color="#d62728", fontsize=10)
    ax.scatter([0], [0], [0], color="black", s=25)
    ax.set_xlim(-3, 3); ax.set_ylim(-1.8, 1.8); ax.set_zlim(-3, 3)
    ax.set_title("Ker(T) Latihan No. 1: garis span{(2, 1, -2)}, dim 1")
    ax.set_xlabel("a"); ax.set_ylabel("b"); ax.set_zlabel("c")

    ax = fig.add_subplot(1, 2, 2)
    labels = ["Contoh 1/4\nR²→R³ (dim 2)", "Contoh 3\nP₂→R² (dim 3)", "Latihan No. 1\nR³→R² (dim 3)"]
    kers = [0, 1, 1]
    ranges = [2, 2, 2]
    x = np.arange(len(labels))
    ax.bar(x, ranges, color="#1f77b4", label="dim R(T) = rank A")
    ax.bar(x, kers, bottom=ranges, color="#d62728", label="dim Ker(T) = nullitas A")
    for i, (r, k) in enumerate(zip(ranges, kers)):
        ax.text(i, r / 2, f"R(T) {r}", ha="center", va="center", color="white", fontweight="bold")
        if k:
            ax.text(i, r + k / 2, f"Ker {k}", ha="center", va="center", color="white", fontweight="bold")
        ax.text(i, r + k + 0.12, f"jumlah = {r + k}", ha="center", fontsize=10, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylim(0, 4.2); ax.set_ylabel("dimensi")
    ax.set_title("dim Ker(T) + dim R(T) = dim domain")
    ax.legend(loc="upper right"); ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "kernel-range.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
