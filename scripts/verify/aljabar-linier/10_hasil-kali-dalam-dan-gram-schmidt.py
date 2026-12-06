"""Verifikasi angka subbab AL 10.1 hasil kali dalam dan Gram-Schmidt.

Semua hitungan memakai SymPy (eksak: Rational dan sqrt simbolik).
Skrip memeriksa:
- empat aksioma hasil kali dalam pada Contoh 1 (dot di R^n) dan Contoh 2
  (berbobot <u,v> = 2u1v1 + u2v2 + 3u3v3), termasuk norma vektor
  u = (1, 2, -1) sebesar 3 pada hasil kali dalam berbobot itu;
- penyangkal Contoh 3 (bobot -3 pada koordinat ketiga: <u,u> = -3 untuk
  u = (0,0,1)), Contoh 4 (<u,v> = ad + cf: <u,u> = 0 untuk u = (0,2,0)
  tak nol), dan Contoh 5 (M2x2 dengan jumlah hasil kali entri seposisi);
- coretan hlm. 17: hasil kali dalam berbobot (3, 2) di R2 memberi
  ||(1,0)|| = sqrt(3) dan d((1,0),(0,1)) = sqrt(5);
- himpunan A, B, C pada Contoh 5 (hlm. 20): A tidak ortogonal
  (hasil kali dalam -1), B dan C ortonormal;
- Contoh 6: koefisien a = (1, 2) terhadap basis ortonormal
  {(1,1)/sqrt(2), (1,-1)/sqrt(2)} adalah 3/sqrt(2) dan -1/sqrt(2);
- Contoh 7 (kini <Contoh> 002, sedang): Gram-Schmidt pada basis
  {(1,1,1), (0,1,1), (0,0,1)} menghasilkan basis ortonormal
  {(1,1,1)/sqrt(3), (-2,1,1)/sqrt(6), (0,-1,1)/sqrt(2)}
  (semua pasangan hasil kali dalamnya 0 atau 1);
- Ilustrasi Contoh 8 dosen (proyeksi, kini di §5): proyeksi ortogonal
  u = (1,1,1) pada bidang span{(1,0,1), (0,1,1)} adalah (2/3, 2/3, 4/3),
  dengan residu yang ortogonal terhadap kedua vektor pembangun bidang;
- Latihan Bab VI No. 1 (tiga operasi bukan hasil kali dalam, masing-masing
  dengan penyangkal eksplisit), No. 2 (k = -2 dan k = -3), dan No. 3
  (proyeksi (-1,1,2) pada span{(1,1,0), (1,0,-1)} adalah vektor itu
  sendiri karena sudah terletak pada bidangnya);
- UAS ALIN 2025 A.1 (operasi 2a1a2 + 3b1b2 di R3 bukan hasil kali dalam:
  <u,u> = 0 untuk u = (0,0,1)), A.2 (panjang (2,-3) pada hasil kali dalam
  a1a2 + 3b1b2 adalah sqrt(31)), A.3 (S = {(1,-2), (2,1)}
  ortogonal tetapi tidak ortonormal: hasil kali dalam 0, norma sqrt(5)),
  dan B.1 (kini <Contoh> 003, ujian): Gram-Schmidt pada
  {(1,1,1), (1,2,1), (-1,1,1)} menghasilkan
  {(1,1,1)/sqrt(3), (-1,2,-1)/sqrt(6), (-1,0,1)/sqrt(2)};
- kosinus sudut: cos antara (1,0) dan (1,1) adalah 1/sqrt(2), dan
  ortogonalitas setara dengan hasil kali dalam nol;
- kunci bank soal: huruf jawaban PG plus nilai eksak opsi yang ditunjuk
  untuk soal hitungan (003, 005, 007, 008, 010, 011, 012, 013, 014),
  dan nilai kebenaran tiap opsi untuk soal pernyataan
  (001, 002, 004, 006, 009, 015). Semua jawaban hitungan dalam bentuk
  eksak (sqrt(31), -1/sqrt(2), dan seterusnya), tanpa desimal.

Sumber: P12. Ruang Hasilkali Dalam.pdf hlm. 1-41 (definisi, Contoh 1-8,
coretan norma/jarak hlm. 17, Latihan Bab VI No. 1-3) dan
UAS ALIN 2025 (BU ANIT).jpg A.1-A.3 dan B.1. Pada UAS A.2, vektor v untuk
d(u, v) tidak tertulis pada foto soal, jadi hanya panjang u yang
diverifikasi; bagian d(u, v) dicatat PERLU_CEK di MDX (§5) dan tidak
dikarang.

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
import re
import sys
from pathlib import Path

import sympy as sp


def vec(*entries):
    return sp.Matrix([sp.sympify(entry) for entry in entries])


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def weighted(weights):
    def inner(u, v):
        return sum(w * a * b for w, a, b in zip(weights, u, v))

    return inner


def norm_sq(u, inner):
    return sp.simplify(inner(u, u))


def norm(u, inner):
    return sp.sqrt(norm_sq(u, inner))


def gram_schmidt(vectors, inner):
    """Basis ortonormal dari basis bebas linier; kembalikan (ortonormal, residu)."""
    orthonormal = []
    residuals = []
    for candidate in vectors:
        residual = sp.Matrix(candidate)
        for basis_vec in orthonormal:
            residual = residual - sp.simplify(inner(candidate, basis_vec)) * basis_vec
        residuals.append(sp.simplify(residual))
        orthonormal.append(sp.simplify(residual / norm(residual, inner)))
    return orthonormal, residuals


def projection(u, orthonormal_basis, inner):
    result = sp.zeros(len(u), 1)
    for basis_vec in orthonormal_basis:
        result = result + sp.simplify(inner(u, basis_vec)) * basis_vec
    return sp.simplify(result)


def check_orthonormal(basis, inner):
    for i, first in enumerate(basis):
        assert sp.simplify(inner(first, first)) == 1
        for second in basis[i + 1:]:
            assert sp.simplify(inner(first, second)) == 0


def fmt_vec(v):
    return ",".join(str(entry) for entry in v)


def norm_exact(text):
    """Nilai eksak dari teks (LaTeX atau unicode): '√31', '-1/√2',
    '$\\frac{3}{\\sqrt{2}}$', '3/2', '5' -> ekspresi sympy."""
    s = str(text).replace("$", "").strip()
    s = re.sub(r"√(\d+)", r"sqrt(\1)", s)
    s = re.sub(r"\\sqrt\{([^{}]*)\}", r"sqrt(\1)", s)
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s)
    s = s.replace("\\", "")
    return sp.sympify(s)


def parse_hasil_vec(text):
    """Hasil vektor '11,1' -> (11, 1); hasil matriks '2,1;1,-3'."""
    text = str(text).strip()
    if ";" in text:
        return tuple(
            tuple(norm_exact(x) for x in row.split(","))
            for row in text.split(";")
        )
    return tuple(norm_exact(x) for x in text.split(","))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Contoh 1 (P12 hlm. 4-8): dot di R^n memenuhi empat aksioma ---
    u1, u2, u3, v1, v2, v3, w1, w2, w3, k = sp.symbols("u1 u2 u3 v1 v2 v3 w1 w2 w3 k")
    u = vec(u1, u2, u3)
    v = vec(v1, v2, v3)
    w = vec(w1, w2, w3)
    assert sp.expand(dot(u, v) - dot(v, u)) == 0                       # simetris
    assert sp.expand(dot(u + v, w) - dot(u, w) - dot(v, w)) == 0       # aditivitas
    assert sp.expand(dot(k * u, v) - k * dot(u, v)) == 0               # homogenitas
    assert sp.expand(dot(u, k * v) - k * dot(u, v)) == 0
    assert sp.expand(dot(u, u) - (u1**2 + u2**2 + u3**2)) == 0         # positivitas
    details["contoh-1-dot"] = "empat aksioma terpenuhi (simbolik R3)"

    # --- Contoh 2 (mudah, P12 hlm. 9-11): berbobot (2, 1, 3) ---
    inner_w = weighted([2, 1, 3])
    assert sp.expand(inner_w(u, v) - inner_w(v, u)) == 0
    assert sp.expand(inner_w(u + v, w) - inner_w(u, w) - inner_w(v, w)) == 0
    assert sp.expand(inner_w(k * u, v) - k * inner_w(u, v)) == 0
    assert sp.expand(inner_w(u, u) - (2 * u1**2 + u2**2 + 3 * u3**2)) == 0
    u_ex = vec(1, 2, -1)
    v_ex = vec(2, -1, 3)
    assert inner_w(u_ex, v_ex) == -7
    assert norm_sq(u_ex, inner_w) == 9
    assert norm(u_ex, inner_w) == 3
    details["ex-al-10-01-001"] = {"<u,v>": -7, "||u||": 3}

    # --- Contoh 3 (P12 hlm. 12): bobot negatif bukan hasil kali dalam ---
    inner_neg = weighted([2, 1, -3])
    assert inner_neg(vec(0, 0, 1), vec(0, 0, 1)) == -3  # <u,u> < 0: positivitas gagal
    details["contoh-3"] = {"<u,u> untuk (0,0,1)": -3}

    # --- Contoh 4 (P12 hlm. 13): <u,v> = ad + cf bukan hasil kali dalam ---
    def inner_cf(a, b):
        return a[0] * b[0] + a[2] * b[2]

    assert inner_cf(vec(0, 2, 0), vec(0, 2, 0)) == 0  # u tak nol tetapi <u,u> = 0
    details["contoh-4"] = {"<u,u> untuk (0,2,0)": 0}

    # --- Contoh 5 (P12 hlm. 14): M2x2, jumlah hasil kali entri seposisi ---
    a1, a2, a3, a4, b1, b2, b3, b4 = sp.symbols("a1 a2 a3 a4 b1 b2 b3 b4")
    mat_a = vec(a1, a2, a3, a4)
    mat_b = vec(b1, b2, b3, b4)
    assert sp.expand(dot(mat_a, mat_b) - (a1 * b1 + a2 * b2 + a3 * b3 + a4 * b4)) == 0
    assert norm_sq(vec(1, 2, 3, 4), dot) == 30
    details["contoh-5-matriks"] = {"||[[1,2],[3,4]]||^2": 30}

    # --- Coretan hlm. 17: berbobot (3, 2) di R2, norma dan jarak ---
    inner_32 = weighted([3, 2])
    x_vec = vec(1, 0)
    y_vec = vec(0, 1)
    assert norm(x_vec, inner_32) == sp.sqrt(3)
    assert norm(x_vec - y_vec, inner_32) == sp.sqrt(5)
    details["coretan-hlm17"] = {"||x||": "sqrt(3)", "d(x,y)": "sqrt(5)"}

    # --- Contoh 5 himpunan (P12 hlm. 20): A tidak ortogonal, B dan C ortonormal ---
    set_a = [vec(1, 0), vec(-1, 0)]
    set_b = [vec(1, 0), vec(0, -1)]
    set_c = [vec(1 / sp.sqrt(2), 1 / sp.sqrt(2)), vec(-1 / sp.sqrt(2), 1 / sp.sqrt(2))]
    assert dot(set_a[0], set_a[1]) == -1
    check_orthonormal(set_b, dot)
    check_orthonormal(set_c, dot)
    details["contoh-5-himpunan"] = {"<A1,A2>": -1, "B": "ortonormal", "C": "ortonormal"}

    # --- Contoh 6 (P12 hlm. 23-24): koefisien terhadap basis ortonormal ---
    a_vec = vec(1, 2)
    basis6 = [vec(1 / sp.sqrt(2), 1 / sp.sqrt(2)), vec(1 / sp.sqrt(2), -1 / sp.sqrt(2))]
    check_orthonormal(basis6, dot)
    coef6 = [sp.simplify(dot(a_vec, b)) for b in basis6]
    assert all(sp.simplify(c - e) == 0 for c, e in zip(coef6, [3 / sp.sqrt(2), -1 / sp.sqrt(2)]))
    assert sp.simplify(coef6[0] * basis6[0] + coef6[1] * basis6[1] - a_vec) == sp.zeros(2, 1)
    details["contoh-6"] = {"koefisien": [str(c) for c in coef6]}

    # --- Contoh 7 (kini <Contoh> 002, sedang, P12 hlm. 28-31): Gram-Schmidt di R3 ---
    basis7 = [vec(1, 1, 1), vec(0, 1, 1), vec(0, 0, 1)]
    ortho7, resid7 = gram_schmidt(basis7, dot)
    assert resid7[1] == vec(sp.Rational(-2, 3), sp.Rational(1, 3), sp.Rational(1, 3))
    assert resid7[2] == vec(0, sp.Rational(-1, 2), sp.Rational(1, 2))
    assert sp.simplify(ortho7[2] - vec(0, -1 / sp.sqrt(2), 1 / sp.sqrt(2))) == sp.zeros(3, 1)
    check_orthonormal(ortho7, dot)
    details["ex-al-10-01-002"] = {"basis ortonormal": [fmt_vec(b) for b in ortho7]}

    # --- Ilustrasi Contoh 8 dosen (kini di §5, P12 hlm. 32-39): proyeksi pada bidang ---
    plane8 = [vec(1, 0, 1), vec(0, 1, 1)]
    ortho8, _ = gram_schmidt(plane8, dot)
    check_orthonormal(ortho8, dot)
    u8 = vec(1, 1, 1)
    proj8 = projection(u8, ortho8, dot)
    assert proj8 == vec(sp.Rational(2, 3), sp.Rational(2, 3), sp.Rational(4, 3))
    resid8 = sp.simplify(u8 - proj8)
    assert dot(resid8, plane8[0]) == 0 and dot(resid8, plane8[1]) == 0
    details["ilustrasi-contoh-8-proyeksi"] = {"proyeksi": fmt_vec(proj8), "residu": fmt_vec(resid8)}

    # --- Latihan Bab VI No. 1 (P12 hlm. 40): tiga operasi bukan hasil kali dalam ---
    def lat1a(a, b):
        return a[0] ** 2 * b[0] + a[1] * b[1] ** 2

    # 1a: homogenitas gagal: <2u, v> = 4 sedangkan 2<u, v> = 2 untuk u = v = (1, 0).
    assert lat1a(vec(2, 0), vec(1, 0)) == 4 and 2 * lat1a(vec(1, 0), vec(1, 0)) == 2
    # 1b: bobot (1, 2, -1): <u, u> = -1 untuk u = (0, 0, 1).
    assert weighted([1, 2, -1])(vec(0, 0, 1), vec(0, 0, 1)) == -1

    def lat1c(a, b):
        return a[0] * b[2] + a[1] * b[1] + a[2] * b[0]

    # 1c: <u, u> = -2 untuk u = (1, 0, -1).
    assert lat1c(vec(1, 0, -1), vec(1, 0, -1)) == -2
    details["latihan-1"] = {"1a": "homogenitas gagal", "1b": -1, "1c": -2}

    # --- Latihan Bab VI No. 2 (P12 hlm. 40): ortogonalitas menentukan k ---
    k_sym = sp.symbols("k")
    roots = sp.solve(sp.Eq(dot(vec(k_sym, k_sym, 1), vec(k_sym, 5, 6)), 0), k_sym)
    assert roots == [-3, -2]
    details["latihan-2"] = {"k": [str(r) for r in roots], "jumlah": -5}

    # --- Latihan Bab VI No. 3 (P12 hlm. 41): proyeksi pada bidang ---
    plane_l3 = [vec(1, 1, 0), vec(1, 0, -1)]
    ortho_l3, _ = gram_schmidt(plane_l3, dot)
    u_l3 = vec(-1, 1, 2)
    proj_l3 = projection(u_l3, ortho_l3, dot)
    assert proj_l3 == u_l3  # u sudah terletak pada bidangnya
    details["latihan-3"] = {"proyeksi": fmt_vec(proj_l3)}

    # --- UAS A.1: operasi 2a1a2 + 3b1b2 di R3 bukan hasil kali dalam ---
    def uas_a1(a, b):
        return 2 * a[0] * b[0] + 3 * a[1] * b[1]

    assert uas_a1(vec(0, 0, 1), vec(0, 0, 1)) == 0  # u tak nol, <u,u> = 0
    details["uas-a1"] = {"<u,u> untuk (0,0,1)": 0}

    # --- UAS A.2: panjang (2, -3) pada <u,v> = a1a2 + 3b1b2 ---
    inner_a2 = weighted([1, 3])
    norm_a2 = norm(vec(2, -3), inner_a2)
    assert norm_a2 == sp.sqrt(31)
    details["al-10-01-003"] = {"||u||": "sqrt(31)"}

    # --- UAS A.3: S ortogonal tetapi tidak ortonormal ---
    s_a3 = [vec(1, -2), vec(2, 1)]
    assert dot(s_a3[0], s_a3[1]) == 0
    assert norm(s_a3[0], dot) == sp.sqrt(5) and norm(s_a3[1], dot) == sp.sqrt(5)
    details["uas-a3"] = {"hasil kali dalam": 0, "norma": "sqrt(5)"}

    # --- UAS B.1 (kini <Contoh> 003, ujian): Gram-Schmidt pada basis kolom soal ---
    basis_b1 = [vec(1, 1, 1), vec(1, 2, 1), vec(-1, 1, 1)]
    ortho_b1, resid_b1 = gram_schmidt(basis_b1, dot)
    assert resid_b1[1] == vec(sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(-1, 3))
    assert resid_b1[2] == vec(-1, 0, 1)
    assert sp.simplify(ortho_b1[1] - vec(-1 / sp.sqrt(6), 2 / sp.sqrt(6), -1 / sp.sqrt(6))) == sp.zeros(3, 1)
    assert sp.simplify(ortho_b1[2] - vec(-1 / sp.sqrt(2), 0, 1 / sp.sqrt(2))) == sp.zeros(3, 1)
    check_orthonormal(ortho_b1, dot)
    details["ex-al-10-01-003"] = {"basis ortonormal": [fmt_vec(b) for b in ortho_b1]}
    details["al-10-01-005"] = {"w3 komponen pertama": "-1/sqrt(2)"}

    # --- Kosinus sudut (akibat definisi norma) ---
    cos_val = sp.simplify(dot(vec(1, 0), vec(1, 1)) / (norm(vec(1, 0), dot) * norm(vec(1, 1), dot)))
    assert cos_val == 1 / sp.sqrt(2)
    details["sudut"] = {"cos": "1/sqrt(2)"}

    # --- Soal hitungan baru (bentuk eksak) ---
    # al-10-01-007: <(2,3),(1,-1)> dot = -1.
    assert dot(vec(2, 3), vec(1, -1)) == -1
    # al-10-01-008: ||(3,4)|| dot = 5.
    assert norm(vec(3, 4), dot) == 5
    # al-10-01-010: d((1,2),(4,6)) dot = 5.
    assert norm(vec(1, 2) - vec(4, 6), dot) == 5
    # al-10-01-011: ||(1,1)|| pada bobot (3,2) = sqrt(5).
    assert norm(vec(1, 1), weighted([3, 2])) == sp.sqrt(5)
    # al-10-01-012: <(1,2),(1/sqrt(2),1/sqrt(2))> = 3/sqrt(2).
    assert sp.simplify(dot(vec(1, 2), vec(1 / sp.sqrt(2), 1 / sp.sqrt(2))) - 3 / sp.sqrt(2)) == 0
    # al-10-01-013: Gram-Schmidt {(1,1),(1,0)} -> w2 = (1/sqrt(2),-1/sqrt(2)).
    ortho13, _ = gram_schmidt([vec(1, 1), vec(1, 0)], dot)
    assert sp.simplify(ortho13[1] - vec(1 / sp.sqrt(2), -1 / sp.sqrt(2))) == sp.zeros(2, 1)
    check_orthonormal(ortho13, dot)
    # al-10-01-014: proyeksi (2,1) pada span{(1,1)} = (3/2,3/2).
    w1_14 = vec(1 / sp.sqrt(2), 1 / sp.sqrt(2))
    proj14 = sp.simplify(dot(vec(2, 1), w1_14) * w1_14)
    assert proj14 == vec(sp.Rational(3, 2), sp.Rational(3, 2))
    assert dot(sp.simplify(vec(2, 1) - proj14), vec(1, 1)) == 0  # residu tegak lurus
    details["soal-baru"] = {
        "007 <u,v>": -1, "008 norma": 5, "010 jarak": 5, "011 norma berbobot": "sqrt(5)",
        "012 koefisien": "3/sqrt(2)", "013 w2": fmt_vec(ortho13[1]), "014 proyeksi": fmt_vec(proj14),
    }

    # --- Nilai kebenaran tiap opsi soal pernyataan ---
    # al-10-01-001: A benar (bobot (2,1,3) positif — lihat Contoh 2);
    # B salah (<u,u> = -3 untuk (0,0,1)); C salah (koordinat kedua hilang:
    # <u,u> = 0 untuk (0,1,0)); D salah (homogenitas gagal: 4 != 2).
    assert weighted([1, 0, 1])(vec(0, 1, 0), vec(0, 1, 0)) == 0
    # al-10-01-002: A salah (positivitas butuh <u,u> = 0 hanya untuk u = 0);
    # B benar (penyangkal (0,0,1)); C salah (operasi simetris);
    # D salah (bobot positif tidak menolong koordinat yang hilang).
    assert sp.expand(uas_a1(u, v) - uas_a1(v, u)) == 0  # simetris
    # al-10-01-004: A salah (norma sqrt(5) != 1); B benar; C salah (dot = 0);
    # D salah (ortogonal tetapi tidak ortonormal).
    # al-10-01-006: A benar (ortonormal memuat ortogonal); B salah (S UAS A.3);
    # C salah (S ortogonal tanpa vektor satuan); D salah (norma S = sqrt(5)).
    # al-10-01-009: hanya D yang dot-nya 0.
    assert dot(vec(1, 2), vec(2, 1)) == 4
    assert dot(vec(1, 0), vec(1, 1)) == 1
    assert dot(vec(2, 3), vec(1, 1)) == 5
    assert dot(vec(1, 2), vec(2, -1)) == 0
    # al-10-01-015: A salah (ruang yang dibangun tetap: c1 dan c2 masing-masing
    # kombinasi linier w1, w2); B salah (menormalkan c2 dulu lalu mengurangkan
    # koefisien ASAL <c2,w1> memberi vektor yang tidak tegak lurus w1);
    # C benar (urutan memengaruhi hasil); D salah (urutan berpengaruh:
    # w1 urutan {(1,0),(1,1)} berbeda dari w1 urutan {(1,1),(1,0)}).
    ortho15_a, _ = gram_schmidt([vec(1, 0), vec(1, 1)], dot)
    ortho15_b, _ = gram_schmidt([vec(1, 1), vec(1, 0)], dot)
    assert ortho15_a[0] != ortho15_b[0]  # urutan berbeda -> w1 berbeda
    assert sp.simplify(sp.sqrt(2) * ortho13[0] - vec(1, 1)) == sp.zeros(2, 1)
    assert sp.simplify(
        (1 / sp.sqrt(2)) * ortho13[0] + (1 / sp.sqrt(2)) * ortho13[1] - vec(1, 0)
    ) == sp.zeros(2, 1)  # c1, c2 tetap di span{w1, w2}
    salah_urut = sp.simplify(
        vec(1, 1) / norm(vec(1, 1), dot) - dot(vec(1, 1), vec(1, 0)) * vec(1, 0))
    assert dot(salah_urut, vec(1, 0)) != 0  # koefisien asal + vektor ternormalkan
    assert not all(e.is_integer for e in ortho13[0])  # w1 tak berkoordinat bulat
    details["opsi pernyataan"] = {
        "001": "A", "002": "B", "004": "B", "006": "A", "009": "D", "015": "C",
    }

    # --- Cek kunci bank soal subbab ini ---
    # (huruf, jenis, nilai): jenis "exact" | None; None untuk konseptual.
    ROOT = Path(__file__).resolve().parents[3]
    BANK = ROOT / "content/statistika/aljabar-linier/soal/10-ruang-hasil-kali-dalam.yaml"
    SUBBAB = "hasil-kali-dalam-dan-gram-schmidt"
    expected = {
        "al-10-01-001": ("A", None, None),
        "al-10-01-002": ("B", None, None),
        "al-10-01-003": ("C", "exact", "√31"),
        "al-10-01-004": ("B", None, None),
        "al-10-01-005": ("D", "exact", "-1/√2"),
        "al-10-01-006": ("A", None, None),
        "al-10-01-007": ("A", "exact", "-1"),
        "al-10-01-008": ("C", "exact", "5"),
        "al-10-01-009": ("D", None, None),
        "al-10-01-010": ("B", "exact", "5"),
        "al-10-01-011": ("D", "exact", "√5"),
        "al-10-01-012": ("C", "exact", "3/√2"),
        "al-10-01-013": ("B", "exact", "1/√2"),
        "al-10-01-014": ("D", "exact", "3/2"),
        "al-10-01-015": ("C", None, None),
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
                got = norm_exact(opsi)
                want = norm_exact(value)
                assert sp.simplify(got - want) == 0, (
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
        "ex-al-10-01-001": "3",
        "ex-al-10-01-002": "0,-1/sqrt(2),1/sqrt(2)",
        "ex-al-10-01-003": "-1/sqrt(2),0,1/sqrt(2)",
        "al-10-01-003": "√31",
        "al-10-01-005": "-1/√2",
        "al-10-01-007": "-1",
        "al-10-01-008": "5",
        "al-10-01-010": "5",
        "al-10-01-011": "√5",
        "al-10-01-012": "3/√2",
        "al-10-01-013": "1/√2",
        "al-10-01-014": "3/2",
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

    # Grafik 1: proyeksi ortogonal Contoh 8 (bidang di R3) + skema 2D Gram-Schmidt
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    v1 = np.array([1.0, 0.0, 1.0])
    v2 = np.array([0.0, 1.0, 1.0])
    ss, tt = np.meshgrid(np.linspace(-0.4, 1.4, 8), np.linspace(-0.4, 1.4, 8))
    ax.plot_surface(ss * v1[0] + tt * v2[0], ss * v1[1] + tt * v2[1],
                    ss * v1[2] + tt * v2[2], color="#9467bd", alpha=0.15)
    u = np.array([1.0, 1.0, 1.0])
    proj = np.array([2 / 3, 2 / 3, 4 / 3])
    ax.quiver(0, 0, 0, *u, color="#d62728", lw=2, arrow_length_ratio=0.08)
    ax.quiver(0, 0, 0, *proj, color="#1f77b4", lw=2, arrow_length_ratio=0.08)
    ax.plot([proj[0], u[0]], [proj[1], u[1]], [proj[2], u[2]], color="#2ca02c", lw=2, ls="--")
    ax.text(u[0] + 0.1, u[1] + 0.1, u[2] - 0.05, "u = (1, 1, 1)", color="#d62728", fontsize=9)
    ax.text(proj[0] - 0.75, proj[1] + 0.2, proj[2] + 0.25, "proyeksi (2/3, 2/3, 4/3)",
            color="#1f77b4", fontsize=9)
    ax.text(0.35, 0.15, 1.55, "residu tegak lurus bidang", color="#2ca02c", fontsize=9)
    ax.set_xlim(-0.6, 1.6); ax.set_ylim(-0.6, 1.6); ax.set_zlim(-0.4, 2.0)
    ax.set_title("Contoh 8: proyeksi u pada bidang span{(1,0,1), (0,1,1)}")
    ax.set_xlabel("x₁"); ax.set_ylabel("x₂"); ax.set_zlabel("x₃")

    ax = fig.add_subplot(1, 2, 2)
    w1 = np.array([1.0, 0.0])
    c2 = np.array([1.0, 1.0])
    p1 = np.array([1.0, 0.0])
    q = np.array([0.0, 1.0])
    ax.quiver(0, 0, *w1, color="#1f77b4", lw=2, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, *c2, color="#d62728", lw=2, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, *q, color="#2ca02c", lw=2, angles="xy", scale_units="xy", scale=1)
    ax.plot([p1[0], c2[0]], [p1[1], c2[1]], color="#2ca02c", lw=1.5, ls="--")
    ax.text(1.05, 0.05, "w₁", color="#1f77b4", fontsize=11)
    ax.text(1.05, 1.02, "c₂", color="#d62728", fontsize=11)
    ax.text(0.06, 1.02, "q = c₂ − ⟨c₂, w₁⟩w₁", color="#2ca02c", fontsize=10)
    ax.text(1.02, -0.12, "⟨c₂, w₁⟩w₁", fontsize=9)
    ax.set_xlim(-0.3, 1.5); ax.set_ylim(-0.3, 1.4); ax.set_aspect("equal")
    ax.set_title("Langkah Gram–Schmidt: buang komponen sejajar w₁")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "proyeksi-ortogonal.png")
    plt.close(fig)

    # Grafik 2: Gram-Schmidt Contoh 7 sebelum dan sesudah
    fig = plt.figure(figsize=(11.2, 4.9))
    before = [(1, 1, 1), (0, 1, 1), (0, 0, 1)]
    after = [(1 / np.sqrt(3),) * 3,
             (-2 / np.sqrt(6), 1 / np.sqrt(6), 1 / np.sqrt(6)),
             (0, -1 / np.sqrt(2), 1 / np.sqrt(2))]
    colors = ["#1f77b4", "#2ca02c", "#d62728"]
    labels_before = ["u₁ = (1, 1, 1)", "u₂ = (0, 1, 1)", "u₃ = (0, 0, 1)"]
    labels_after = ["v₁ = (1,1,1)/√3", "v₂ = (−2,1,1)/√6", "v₃ = (0,−1,1)/√2"]
    for panel, vectors, labels, title in [
        (1, before, labels_before, "Sebelum: basis Contoh 7 (belum tegak lurus)"),
        (2, after, labels_after, "Sesudah Gram–Schmidt: basis ortonormal"),
    ]:
        ax = fig.add_subplot(1, 2, panel, projection="3d")
        for vec3, color, label in zip(vectors, colors, labels):
            ax.quiver(0, 0, 0, *vec3, color=color, lw=2, arrow_length_ratio=0.1)
            ax.text(vec3[0] + 0.06, vec3[1] + 0.06, vec3[2] + 0.08, label, color=color, fontsize=9)
        ax.set_xlim(-1.1, 1.3); ax.set_ylim(-0.4, 1.3); ax.set_zlim(-0.4, 1.3)
        ax.set_title(title)
        ax.set_xlabel("x₁"); ax.set_ylabel("x₂"); ax.set_zlabel("x₃")
    fig.tight_layout()
    fig.savefig(out_dir / "gram-schmidt.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
