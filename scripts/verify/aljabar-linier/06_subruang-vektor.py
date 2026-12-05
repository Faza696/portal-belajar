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
from fractions import Fraction
from pathlib import Path

import sympy as sp

F = Fraction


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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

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

    # --- Contoh 3 (sedang): P = {(a, b) : b = 1} bukan subruang ---
    assert not in_p_b1((F(0), F(0)))  # nol tidak anggota -> gagal sejak awal
    u3, v3 = (F(1), F(1)), (F(2), F(1))
    assert in_p_b1(u3) and in_p_b1(v3)
    s3 = add(u3, v3)
    assert s3 == (F(3), F(2)) and not in_p_b1(s3)  # b = 2 != 1
    assert not in_p_b1(mul(F(2), u3))  # 2u = (2, 2) juga keluar
    details["ex-al-06-02-003"] = {"u+v": s3, "2u": mul(F(2), u3)}

    # Prosa Contoh 2 slide: matriks singular bukan subruang (hlm. 48)
    # A = [[a, b], [0, 0]], B = [[0, 0], [b, a]] dengan a = 2, b = 1 (a != +/-b)
    a_s = (F(2), F(1), F(0), F(0))
    b_s = (F(0), F(0), F(1), F(2))
    assert in_singular(a_s) and in_singular(b_s)
    s_s = add(a_s, b_s)
    assert s_s == (F(2), F(1), F(1), F(2)) and det2(s_s) == F(3)  # a^2 - b^2 = 4 - 1
    assert not in_singular(s_s)
    details["singular"] = {"A+B": s_s, "det(A+B)": det2(s_s)}

    # --- Contoh 4 (ujian): pilah W, D, P, Q (Kuis A.3) ---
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
    # Hitung banyaknya subruang di antara W, D, P, Q dari uji di atas,
    # bukan dari daftar hardcoded: W dan Q dibuktikan tertutup secara
    # aljabar (persamaan pendefinisinya linear), sedangkan D dan P gugur
    # karena vektor nol bukan anggota (sudah diuji di atas).
    a1, a2, k = sp.symbols("a1 a2 k")
    # W: (a, 2a) — jumlah dan kelipatan skalar tetap berbentuk (a, 2a).
    assert in_w_b2a((F(0), F(0)))
    assert sp.simplify(2 * a1 + 2 * a2 - 2 * (a1 + a2)) == 0
    assert sp.simplify(2 * (k * a1) - k * (2 * a1)) == 0
    w_ok = True
    # Q: (a, -a) — jumlah dan kelipatan skalar tetap berbentuk (a, -a).
    assert in_q_a_neg_b((F(0), F(0)))
    assert sp.simplify(-a1 + -a2 - (-(a1 + a2))) == 0
    assert sp.simplify(-(k * a1) - k * (-a1)) == 0
    q_ok = True
    # D dan P: vektor nol bukan anggota -> bukan subruang.
    d_ok = in_d_pos((F(0), F(0)))
    p_ok = in_p_b1((F(0), F(0)))
    assert not d_ok and not p_ok
    lolos = [w_ok, d_ok, p_ok, q_ok]
    assert sum(lolos) == 2
    details["ex-al-06-02-004"] = {"(-1)(1,1)": mul(F(-1), (F(1), F(1))),
                                  "u+v di Q": add(u4, v4), "banyak subruang": sum(lolos)}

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
    details["soal"] = {"003": s003, "004": s004, "005": s005}

    results = {
        "ex-al-06-02-001": "4,8",
        "ex-al-06-02-002": "3,1,0,4",
        "ex-al-06-02-003": "2",
        "ex-al-06-02-004": "2",
        "al-06-02-003": "16",
        "al-06-02-004": "3",
        "al-06-02-005": "2",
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
