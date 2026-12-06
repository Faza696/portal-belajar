"""Verifikasi angka subbab AL 6.2 subruang vektor dan uji subruang.

Semua hitungan memakai Fraction (eksak). Skrip memeriksa:
- uji subruang (tak kosong, tertutup penjumlahan, tertutup perkalian skalar)
  pada contoh sumber: garis b = 2a dan a = -b (Kuis A.3), matriks segitiga
  atas 2x2 (21102026 .pdf hlm. 1-2, 20), matriks diagonal nol (slide
  Contoh 1, ilovepdf_merged (10).pdf hlm. 46-47),
- penyangkal sumber: P b = 1 (nol tidak anggota), D a, b > 0 (skalar -1),
  matriks singular (slide Contoh 2, hlm. 48: det(A + B) = a^2 - b^2),
  Latihan 5 J = {a + bx + cx^2 : a^2 = b^2 + c^2} (hlm. 74),
- bentuk satu langkah au + bv pada contoh subruang.

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

import sympy as sp

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/06-ruang-vektor.yaml"
SUBBAB = "subruang-vektor"


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def mul(k, u):
    return tuple(k * a for a in u)


def combo(a, u, b, v):
    """Kombinasi au + bv (bentuk satu langkah uji subruang)."""
    return add(mul(a, u), mul(b, v))


def det2(m):
    """Determinan matriks 2x2 yang ditulis sebagai (m11, m12, m21, m22)."""
    return m[0] * m[3] - m[1] * m[2]


# Predikat keanggotaan himpunan-himpunan pada materi.
def in_w_b2a(p):  # W: b = 2a
    return p[1] == 2 * p[0]


def in_q_a_neg_b(p):  # Q: a = -b
    return p[0] == -p[1]


def in_p_b1(p):  # P: b = 1
    return p[1] == F(1)


def in_d_pos(p):  # D: a, b > 0
    return p[0] > 0 and p[1] > 0


def in_upper(m):  # segitiga atas: entri (2,1) = 0
    return m[2] == F(0)


def in_diag_nol(m):  # diagonal nol: entri (1,1) = (2,2) = 0
    return m[0] == F(0) and m[3] == F(0)


def in_singular(m):  # singular: det = 0
    return det2(m) == F(0)


def in_j(p):  # J: a^2 = b^2 + c^2 untuk koefisien (a, b, c)
    return p[0] ** 2 == p[1] ** 2 + p[2] ** 2


def check_closure_symbolic():
    """Tiga syarat lemma untuk tiap contoh subruang — SIMBOLIK.

    Anggota umum bersimbol; ketertutupan diperiksa sebagai identitas
    aljabar (bukan satu sampel angka). Mengembalikan dict nama -> bool.
    """
    a, c, k, la, lb = sp.symbols("a c k la lb", real=True)
    checks = {}
    # W: b = 2a — anggota umum (a, 2a); syarat homogen 2a - b = 0.
    u_w, v_w = (a, 2 * a), (c, 2 * c)
    s_w = add(u_w, v_w)
    checks["W nol"] = True  # (0, 0) memenuhi 0 = 2*0
    checks["W tambah"] = sp.simplify(s_w[1] - 2 * s_w[0]) == 0
    checks["W skalar"] = sp.simplify((k * u_w[1]) - 2 * (k * u_w[0])) == 0
    checks["W satu langkah"] = sp.simplify(
        (la * u_w[1] + lb * v_w[1]) - 2 * (la * u_w[0] + lb * v_w[0])) == 0
    # Q: a = -b — anggota umum (a, -a); syarat homogen a + b = 0.
    u_q, v_q = (a, -a), (c, -c)
    s_q = add(u_q, v_q)
    checks["Q nol"] = True  # (0, 0) memenuhi 0 = -0
    checks["Q tambah"] = sp.simplify(s_q[0] + s_q[1]) == 0
    checks["Q skalar"] = sp.simplify((k * u_q[0]) + (k * u_q[1])) == 0
    checks["Q satu langkah"] = sp.simplify(
        (la * u_q[0] + lb * v_q[0]) + (la * u_q[1] + lb * v_q[1])) == 0
    # Segitiga atas: entri (2,1) = 0.
    a11, a12, a22, b11, b12, b22 = sp.symbols("a11 a12 a22 b11 b12 b22", real=True)
    A = sp.Matrix([[a11, a12], [0, a22]])
    B = sp.Matrix([[b11, b12], [0, b22]])
    checks["segitiga nol"] = True  # matriks nol berentri (2,1) = 0
    checks["segitiga tambah"] = sp.expand((A + B)[1, 0]) == 0
    checks["segitiga skalar"] = sp.expand((k * A)[1, 0]) == 0
    checks["segitiga satu langkah"] = sp.expand((la * A + lb * B)[1, 0]) == 0
    # Diagonal nol: entri (1,1) = (2,2) = 0.
    p12, p21, q12, q21 = sp.symbols("p12 p21 q12 q21", real=True)
    P = sp.Matrix([[0, p12], [p21, 0]])
    Qm = sp.Matrix([[0, q12], [q21, 0]])
    checks["diagonal nol"] = True  # matriks nol berdiagonal nol
    checks["diagonal tambah"] = (
        sp.expand((P + Qm)[0, 0]) == 0 and sp.expand((P + Qm)[1, 1]) == 0)
    checks["diagonal skalar"] = (
        sp.expand((k * P)[0, 0]) == 0 and sp.expand((k * P)[1, 1]) == 0)
    checks["diagonal satu langkah"] = (
        sp.expand((la * P + lb * Qm)[0, 0]) == 0
        and sp.expand((la * P + lb * Qm)[1, 1]) == 0)
    return checks


def parse_int_option(text):
    """Ambil bilangan bulat dari teks opsi PG (mis. '$16$' -> 16)."""
    cleaned = (str(text).replace("$", "").replace("\\", "")
               .replace("\u2212", "-").strip())
    return int(cleaned)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Bukti simbolik penuh: tiga syarat lemma untuk tiap contoh ---
    sym = check_closure_symbolic()
    assert all(sym.values()), sym
    details["tiga syarat simbolik"] = sym

    # --- Contoh 1 (mudah): W = {(a, b) : b = 2a} subruang R^2 (Kuis A.3) ---
    u1, v1 = (F(1), F(2)), (F(3), F(6))
    assert in_w_b2a(u1) and in_w_b2a(v1) and in_w_b2a((F(0), F(0)))
    s1 = add(u1, v1)
    assert s1 == (F(4), F(8)) and in_w_b2a(s1)
    assert in_w_b2a(mul(F(3), u1)) and in_w_b2a(mul(F(-2), v1))
    assert in_w_b2a(combo(F(2), u1, F(-1), v1))  # satu langkah au + bv
    details["ex-al-06-02-001"] = {"u+v": s1, "3u": mul(F(3), u1), "2u-v": combo(F(2), u1, F(-1), v1)}

    # --- Contoh 2 (sedang): segitiga atas 2x2 subruang M_2x2 (21102026) ---
    a2 = (F(1), F(2), F(0), F(3))   # [[1, 2], [0, 3]]
    b2 = (F(2), F(-1), F(0), F(1))  # [[2, -1], [0, 1]]
    assert in_upper(a2) and in_upper(b2) and in_upper((F(0), F(0), F(0), F(0)))
    s2 = add(a2, b2)
    assert s2 == (F(3), F(1), F(0), F(4)) and in_upper(s2)
    assert mul(F(2), a2) == (F(2), F(4), F(0), F(6)) and in_upper(mul(F(2), a2))
    assert in_upper(combo(F(3), a2, F(-2), b2))
    details["ex-al-06-02-002"] = {"A+B": s2, "2A": mul(F(2), a2)}

    # Prosa Contoh 1 slide: diagonal nol subruang M_2x2 (hlm. 46-47)
    a1 = (F(0), F(1), F(2), F(0))   # [[0, 1], [2, 0]]
    b1 = (F(0), F(3), F(-1), F(0))  # [[0, 3], [-1, 0]]
    assert in_diag_nol(a1) and in_diag_nol(b1)
    assert add(a1, b1) == (F(0), F(4), F(1), F(0)) and in_diag_nol(add(a1, b1))
    assert mul(F(2), a1) == (F(0), F(2), F(4), F(0)) and in_diag_nol(mul(F(2), a1))
    details["diagonal nol"] = {"A+B": add(a1, b1), "2A": mul(F(2), a1)}

    # --- Penyangkal P (prosa, dulu Contoh 3): P = {(a, b) : b = 1} ---
    # Isinya dipertahankan sebagai bagian prosa di materi (bukan blok
    # <Contoh>) agar materi hanya memuat tepat tiga <Contoh>; angkanya
    # tetap diverifikasi di sini.
    assert not in_p_b1((F(0), F(0)))  # nol tidak anggota -> gagal sejak awal
    u3, v3 = (F(1), F(1)), (F(2), F(1))
    assert in_p_b1(u3) and in_p_b1(v3)
    s3 = add(u3, v3)
    assert s3 == (F(3), F(2)) and not in_p_b1(s3)  # b = 2 != 1
    assert not in_p_b1(mul(F(2), u3))  # 2u = (2, 2) juga keluar
    details["penyangkal-P"] = {"u+v": s3, "2u": mul(F(2), u3)}

    # Prosa Contoh 2 slide: matriks singular bukan subruang (hlm. 48)
    # A = [[a, b], [0, 0]], B = [[0, 0], [b, a]] dengan a = 2, b = 1 (a != +/-b)
    a_s = (F(2), F(1), F(0), F(0))
    b_s = (F(0), F(0), F(1), F(2))
    assert in_singular(a_s) and in_singular(b_s)
    s_s = add(a_s, b_s)
    assert s_s == (F(2), F(1), F(1), F(2)) and det2(s_s) == F(3)  # a^2 - b^2 = 4 - 1
    assert not in_singular(s_s)
    details["singular"] = {"A+B": s_s, "det(A+B)": det2(s_s)}

    # --- Contoh 3 (ujian, dulu Contoh 4): pilah W, D, P, Q (Kuis A.3) ---
    # D: a, b > 0 -> (1, 1) anggota, tetapi (-1)(1, 1) = (-1, -1) bukan anggota
    assert in_d_pos((F(1), F(1))) and not in_d_pos((F(0), F(0)))
    assert mul(F(-1), (F(1), F(1))) == (F(-1), F(-1)) and not in_d_pos(mul(F(-1), (F(1), F(1))))
    assert in_d_pos(add((F(1), F(1)), (F(2), F(3))))  # tertutup tambah saja tidak cukup
    # Q: a = -b -> subruang
    u4, v4 = (F(2), F(-2)), (F(3), F(-3))
    assert in_q_a_neg_b(u4) and in_q_a_neg_b(v4) and in_q_a_neg_b((F(0), F(0)))
    assert add(u4, v4) == (F(5), F(-5)) and in_q_a_neg_b(add(u4, v4))
    assert mul(F(2), u4) == (F(4), F(-4)) and in_q_a_neg_b(mul(F(2), u4))
    assert in_q_a_neg_b(combo(F(2), u4, F(-1), v4))
    # Banyaknya subruang di antara W, D, P, Q diturunkan dari bukti
    # simbolik di atas (bukan daftar hardcoded): W dan Q lolos karena
    # ketiga syarat lemma terbukti untuk anggota umum, sedangkan D dan
    # P gugur karena vektor nol bukan anggota (sudah diuji di atas).
    w_ok = sym["W nol"] and sym["W tambah"] and sym["W skalar"]
    q_ok = sym["Q nol"] and sym["Q tambah"] and sym["Q skalar"]
    d_ok = in_d_pos((F(0), F(0)))
    p_ok = in_p_b1((F(0), F(0)))
    assert not d_ok and not p_ok
    lolos = [w_ok, d_ok, p_ok, q_ok]
    assert sum(lolos) == 2
    details["ex-al-06-02-003"] = {"(-1)(1,1)": mul(F(-1), (F(1), F(1))),
                                  "u+v di Q": add(u4, v4), "banyak subruang": sum(lolos)}

    # Turunan det(kA) = k^2 det A (2x2) — dipakai pada penyangkal singular
    a_, b_, c_, d_, kk = sp.symbols("a_ b_ c_ d_ kk", real=True)
    a_sym = sp.Matrix([[a_, b_], [c_, d_]])
    assert sp.expand((kk * a_sym).det() - kk**2 * a_sym.det()) == 0
    assert det2(mul(F(5), a_s)) == F(0)  # himpunan singular tertutup skalar
    details["det(kA)"] = {"k^2 det A": True}

    # Prosa Latihan 5: J = {a + bx + cx^2 : a^2 = b^2 + c^2} bukan subruang
    p_j, q_j = (F(1), F(1), F(0)), (F(1), F(0), F(1))
    assert in_j(p_j) and in_j(q_j) and in_j((F(0), F(0), F(0)))
    s_j = add(p_j, q_j)
    assert s_j == (F(2), F(1), F(1)) and s_j[0] ** 2 - (s_j[1] ** 2 + s_j[2] ** 2) == F(2)
    assert not in_j(s_j)  # 4 != 1 + 1 -> tidak tertutup penjumlahan
    assert in_j(mul(F(2), p_j))  # skalar justru tertutup (homogen derajat 2)
    details["latihan 5 J"] = {"p+q": s_j, "selisih": s_j[0] ** 2 - (s_j[1] ** 2 + s_j[2] ** 2)}

    # --- Soal hitungan ---
    # al-06-02-003: komponen kedua 3u - 2v untuk u=(2,4), v=(-1,-2) di W
    s003 = combo(F(3), (F(2), F(4)), F(-2), (F(-1), F(-2)))
    assert s003 == (F(8), F(16)) and in_w_b2a(s003)
    # al-06-02-004: det(A + B) untuk pasangan singular di atas
    s004 = det2(s_s)
    assert s004 == F(3)
    # al-06-02-005: selisih a^2 - (b^2 + c^2) untuk p + q pada J
    s005 = s_j[0] ** 2 - (s_j[1] ** 2 + s_j[2] ** 2)
    assert s005 == F(2)
    # al-06-02-007: entri (2,1) dari 2A - B, A=[[0,1],[2,0]], B=[[0,3],[-1,0]]
    a007 = (F(0), F(1), F(2), F(0))
    b007 = (F(0), F(3), F(-1), F(0))
    s007 = add(mul(F(2), a007), mul(F(-1), b007))
    assert s007 == (F(0), F(-1), F(5), F(0)) and in_diag_nol(s007)
    details["soal"] = {"003": s003, "004": s004, "005": s005, "007": s007}

    # --- Nilai kebenaran tiap opsi soal pernyataan ---
    # al-06-02-002: A salah (penjumlahan berulang hanya memberi kelipatan
    # bulat; (1/2)u tak terjangkau, dan D adalah penyangkal langsung);
    # B salah (memuat nol saja tidak cukup — matriks singular memuat
    # matriks nol tetapi gugur pada penjumlahan); C salah (D gagal
    # saringan nol dan gagal skalar); D benar (D tertutup tambah,
    # tetapi (-1)(1,1) keluar).
    assert in_d_pos(add((F(1), F(1)), (F(2), F(3))))
    assert not in_d_pos(mul(F(-1), (F(1), F(1))))
    assert not in_d_pos((F(0), F(0)))
    assert in_singular((F(0), F(0), F(0), F(0))) and not in_singular(s_s)
    # al-06-02-006: A salah (penyangkal det(A+B)=3); B salah (det tidak
    # aditif: det A=0, det B=0, tetapi det(A+B)=3); D benar (nol anggota,
    # skalar tertutup via det(kA)=k^2 det A=0, tambah gugur); C salah
    # (tertutup skalar tidak menyiratkan tertutup tambah).
    assert det2(a_s) == F(0) and det2(b_s) == F(0) and det2(s_s) == F(3)
    details["opsi pernyataan"] = {"002": "D", "006": "D"}

    # --- Cek kunci bank soal subbab ini (pola verifier 6.1) ---
    # huruf jawaban PG + nilai numerik opsi yang ditunjuk (soal hitungan)
    expected = {
        "al-06-02-008": ("B", None),
        "al-06-02-001": ("B", None),
        "al-06-02-002": ("D", None),
        "al-06-02-003": ("C", "16"),
        "al-06-02-004": ("A", "3"),
        "al-06-02-005": ("A", "2"),
        "al-06-02-006": ("D", None),
        "al-06-02-007": ("A", "5"),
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
            letter, value = expected[sid]
            assert str(soal["jawaban"]) == letter, (
                f"jawaban {sid} di bank ({soal['jawaban']}) "
                f"berbeda dari hitung ulang ({letter})"
            )
            assert soal.get("tipe") == "pg", f"soal {sid} harus pg, bukan {soal.get('tipe')}"
            if value is not None:
                idx = ord(letter) - ord("A")
                opsi = soal["pilihan"][idx]
                assert str(parse_int_option(opsi)) == value, (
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
        "ex-al-06-02-001": "4,8",
        "ex-al-06-02-002": "3,1,0,4",
        "penyangkal-P": "2",
        "ex-al-06-02-003": "2",
        "al-06-02-003": "16",
        "al-06-02-004": "3",
        "al-06-02-005": "2",
        "al-06-02-007": "5",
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

    out_dir = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/aljabar-linier"
    out_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "figure.dpi": 150})

    # Grafik 1: garis lewat titik asal (subruang) melawan garis b=1 dan kuadran positif
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9))
    ax = axes[0]
    xs = np.linspace(-2.2, 3.2, 50)
    ax.plot(xs, 2 * xs, color="#1f77b4", lw=2, label="W: b = 2a")
    ax.plot(xs, -xs, color="#2ca02c", lw=2, label="Q: a = -b")
    for vec, color, label in [((1, 2), "#1f77b4", "u = (1, 2)"),
                              ((3, 6), "#9467bd", "v = (3, 6)"),
                              ((4, 8), "#d62728", "u + v = (4, 8)")]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + 0.15, vec[1] + 0.15, label, color=color, fontsize=9)
    ax.plot(0, 0, "ko", ms=5)
    ax.text(0.15, -0.9, "(0, 0) ∈ W, Q", fontsize=9)
    ax.set_xlim(-2.5, 4.8); ax.set_ylim(-3.5, 9.2); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.legend(fontsize=9, loc="upper left")
    ax.set_title("Subruang R²: garis lewat titik asal")
    ax.set_xlabel("a"); ax.set_ylabel("b")

    ax = axes[1]
    ax.axhspan(0, 5, xmin=0.5, xmax=1.0, color="#ff7f0e", alpha=0.18)
    ax.plot([-2.5, 4.8], [1, 1], color="#d62728", lw=2, label="P: b = 1")
    ax.text(2.6, 3.2, "D: a, b > 0", color="#ff7f0e", fontsize=10, fontweight="bold")
    for vec, color, label, dx, dy in [((1, 1), "#d62728", "u = (1, 1) ∈ P", -1.7, 0.35),
                                      ((2, 1), "#9467bd", "v = (2, 1) ∈ P", 0.15, -0.55),
                                      ((3, 2), "#000000", "u + v = (3, 2) ∉ P", 0.15, 0.15),
                                      ((-1, -1), "#ff7f0e", "-(1, 1) ∉ D", 0.15, -0.55)]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + dx, vec[1] + dy, label, color=color, fontsize=9)
    ax.plot(0, 0, "ko", ms=5)
    ax.text(-2.4, 0.35, "(0, 0) ∉ P, D", fontsize=9)
    ax.set_xlim(-2.5, 4.8); ax.set_ylim(-2.5, 5.2); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.legend(fontsize=9, loc="upper left")
    ax.set_title("Bukan subruang: b = 1 dan kuadran positif")
    ax.set_xlabel("a"); ax.set_ylabel("b")
    fig.tight_layout()
    fig.savefig(out_dir / "subruang-garis-r2.png")
    plt.close(fig)

    # Grafik 2: himpunan matriks yang lolos dan gugur uji subruang
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9))
    ax = axes[0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(5, 9.4, "Lolos uji subruang M₂ₓ₂", ha="center", fontsize=12, fontweight="bold",
            color="#2ca02c")
    ax.text(5, 8.2, "Segitiga atas  [[a, b], [0, c]]", ha="center", fontsize=11, fontweight="bold")
    ax.text(5, 7.2, "[[1, 2], [0, 3]] + [[2, -1], [0, 1]] = [[3, 1], [0, 4]]", ha="center", fontsize=10)
    ax.text(5, 6.3, "entri (2,1) tetap 0 pada jumlah dan kelipatan skalar", ha="center", fontsize=10)
    ax.text(5, 5.1, "Diagonal nol  [[0, a], [b, 0]]  (Contoh 1 slide)", ha="center", fontsize=11,
            fontweight="bold")
    ax.text(5, 4.1, "[[0, 1], [2, 0]] + [[0, 3], [-1, 0]] = [[0, 4], [1, 0]]", ha="center", fontsize=10)
    ax.text(5, 3.2, "diagonal hasil tetap 0; matriks nol anggota", ha="center", fontsize=10)
    ax.text(5, 1.9, "Syaratnya linear dan homogen: 0 selalu memenuhi.", ha="center",
            fontsize=10, style="italic")
    ax.text(5, 1.0, "Karena itu kedua himpunan tertutup terhadap +, skalar.", ha="center",
            fontsize=10, style="italic")

    ax = axes[1]
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(5, 9.4, "Gugur uji subruang", ha="center", fontsize=12, fontweight="bold",
            color="#d62728")
    ax.text(5, 8.2, "Matriks singular  det A = 0  (Contoh 2 slide)", ha="center", fontsize=11,
            fontweight="bold")
    ax.text(5, 7.2, "[[2, 1], [0, 0]] + [[0, 0], [1, 2]] = [[2, 1], [1, 2]]", ha="center", fontsize=10)
    ax.text(5, 6.2, "det(A + B) = 2·2 - 1·1 = 3 ≠ 0", ha="center", fontsize=11,
            color="#d62728", fontweight="bold")
    ax.text(5, 5.1, "J: a² = b² + c²  (Latihan 5)", ha="center", fontsize=11, fontweight="bold")
    ax.text(5, 4.1, "(1, 1, 0) + (1, 0, 1) = (2, 1, 1):  4 ≠ 1 + 1", ha="center", fontsize=10)
    ax.text(5, 3.1, "Syarat kuadrat tidak bertahan terhadap penjumlahan.", ha="center", fontsize=10)
    ax.text(5, 1.9, "Memuat nol dan tertutup skalar belum cukup:", ha="center", fontsize=10,
            style="italic")
    ax.text(5, 1.0, "ketertutupan penjumlahan tetap wajib diperiksa.", ha="center", fontsize=10,
            style="italic")
    fig.tight_layout()
    fig.savefig(out_dir / "subruang-matriks.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
