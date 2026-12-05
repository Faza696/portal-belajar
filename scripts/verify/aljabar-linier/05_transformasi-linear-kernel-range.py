"""Verifikasi angka subbab AL 5.1-5.2 transformasi linear, kernel dan range.

Semua hitungan memakai Fraction (eksak) dengan RREF dan invers sendiri.
Skrip memeriksa:
- dua syarat transformasi linear (aditivitas dan homogenitas) pada Contoh 1
  T(x,y) = (x-y, -x, y) dan Contoh 3 T(a+bx+cx^2) = (a-b, a-c), termasuk
  T(1,2) dan T(1+x+2x^2);
- penyangkal Contoh 2: T(A) = det A memberi T(alpha A) = alpha^2 det A,
  bukan alpha det A (ekspansi benar det = a1*a4 - a2*a3; slide menulis
  pasangan indeks a1*a2 - a3*a4, dicatat sebagai selisih penulisan);
- matriks standar Contoh 4 [[1,-1],[-1,0],[0,1]] dan citra basis standar;
- Contoh 5: A = [U][V]^{-1} = [[0,1,0],[-1,2,2]] dan T(1,-1,2) = -1+x;
- Contoh 6: koordinat 1-x+x^2 terhadap basis (1+x, -x+x^2, 1+x-x^2) adalah
  (0,2,1) dan citranya (4,5,0);
- Latihan 3 No. 1 (T(a,b,c) = (a-2b, a+c) linear), No. 2 (T(3-x) = 1-4x+4x^2),
  No. 3-4 (matriks dari dua citra dan T(1,3) = (-47,4,-9));
- kernel dan range lewat matriks transformasi: Ker(T) = Null(A) dan
  R(T) = Col(A), dimensi keduanya, dan dim Ker + dim R = dim domain
  (jembatan Bab 4; definisi Ker/Range tidak ada pada ekstrak dosen,
  jadi ditulis dari definisi baku yang konsisten dengan matriks).

Sumber: P13. Transformasi linear.pdf hlm. 1-11 (definisi, Contoh 1-6,
teorema citra kombinasi basis, Latihan 3 No. 1-4; No. 5 tidak ada pada
scan), 11112026.pdf hlm. 21-29, 30-32 (definisi, Contoh 1-3), dan
materi dan bahas kuis tahun lalu.pdf hlm. 1-5 (papan definisi dan T(1,2)).
Berkas UAS ALIN 2025 (BU ANIT).jpg tidak ditemukan di repo; pola UAS
diambil dari uasTopics kurikulum Bab 5 (Ker(T), R(T) A.6-A.8).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path

F = Fraction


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
    details["ex-al-05-01-001"] = {"T(1,2)": t1((1, 2))}

    # --- Contoh 2 (penyangkal, P13 hlm. 4): T(A) = det A bukan linear ---
    # det [[a1,a2],[a3,a4]] = a1*a4 - a2*a3 (ekspansi benar).
    assert det2(1, 0, 0, 1) == 1
    assert det2(2, 0, 0, 2) == 4  # T(2I) = 4, sedangkan 2*T(I) = 2
    assert det2(2, 0, 0, 2) == 2 ** 2 * det2(1, 0, 0, 1)  # alpha^2 det A
    assert det2(2, 0, 0, 2) != 2 * det2(1, 0, 0, 1)
    details["contoh-2-det"] = {"T(2I)": 4, "2*T(I)": 2}

    # --- Contoh 3 (prosa, P13 hlm. 4-6): T(a+bx+cx^2) = (a-b, a-c) ---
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
    details["contoh-3"] = {"T(1+x+2x^2)": t3((1, 1, 2)), "Ker": basis_null(a_t3)}

    # --- Contoh 4 (prosa, P13 hlm. 6): matriks standar Contoh 1 ---
    a_std = [[1, -1], [-1, 0], [0, 1]]
    for vec in [(1, 0), (0, 1), (1, 2), (-4, 7)]:
        assert matvec(a_std, vec) == t1(vec)
    assert matvec(a_std, (1, 0)) == (F(1), F(-1), F(0))   # kolom 1 = T(e1)
    assert matvec(a_std, (0, 1)) == (F(-1), F(0), F(1))   # kolom 2 = T(e2)
    # Ker = {0}, Range = Col(A) berdimensi 2; 0 + 2 = 2 = dim R^2.
    assert basis_null(a_std) == []
    assert basis_col(a_std) == [(F(1), F(-1), F(0)), (F(-1), F(0), F(1))]
    details["contoh-4"] = {"A": a_std, "Ker": [], "dim Range": 2}

    # --- Contoh 5 (sedang, P13 hlm. 7-9): A = [U][V]^{-1} ---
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
    details["ex-al-05-01-002"] = {"A": a5, "T(1,-1,2) koord B": matvec(a5, (1, -1, 2))}

    # --- Contoh 6 (prosa, P13 hlm. 9-10): citra kombinasi basis ---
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
    details["contoh-6"] = {"koordinat": coords6, "T(1-x+x^2)": t6}

    # --- Latihan 3 No. 1 + Contoh 3 (sedang): Ker dan Range ---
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
    details["ex-al-05-01-003"] = {"Ker basis": ker_no1, "dim Ker": 1, "dim Range": 2}

    # --- Latihan 3 No. 2 (prosa): T(3-x) dari dua citra ---
    # 3-x = 2(2+x) - 1(1+3x); T = 2(4-x+x^2) - (7+2x-2x^2) = 1-4x+4x^2.
    sol2, piv2 = rref([[2, 1, 3], [1, 3, -1]])
    assert piv2 == [0, 1] and (sol2[0][2], sol2[1][2]) == (F(2), F(-1))
    t_no2 = tuple(2 * F(a) - F(b) for a, b in zip((4, -1, 1), (7, 2, -2)))
    assert t_no2 == (F(1), F(-4), F(4))
    details["latihan-no2"] = {"koef": (2, -1), "T(3-x) koef": t_no2}

    # --- Contoh 4 (ujian, Latihan 3 No. 3-4): matriks dari dua citra ---
    v34 = [[1, -3], [-2, 5]]
    u34 = [[3, 1], [-1, 2], [1, -1]]
    v34_inv = inverse(v34)
    assert v34_inv == [[F(-5), F(-3)], [F(-2), F(-1)]]
    a34 = matmul(u34, v34_inv)
    assert a34 == [[F(-17), F(-10)], [F(1), F(1)], [F(-3), F(-2)]]
    assert matvec(a34, (1, -2)) == (F(3), F(-1), F(1))
    assert matvec(a34, (-3, 5)) == (F(1), F(2), F(-1))
    assert matvec(a34, (1, 3)) == (F(-47), F(4), F(-9))
    details["ex-al-05-01-004"] = {"A": a34, "T(1,3)": matvec(a34, (1, 3))}

    # --- Soal hitungan ---
    # al-05-01-003: koefisien x dari T(1,-1,2) = -1+x (Contoh 5).
    assert matvec(a5, (1, -1, 2))[1] == F(1)
    # al-05-01-005: komponen pertama T(1,3) Latihan 3 No. 4.
    assert matvec(a34, (1, 3))[0] == F(-47)
    details["soal"] = {"003 koef x": 1, "005 T(1,3) pertama": -47}

    results = {
        "ex-al-05-01-001": "-1,-1,2",
        "ex-al-05-01-002": "-1,1",
        "ex-al-05-01-003": "2,1,-2",
        "ex-al-05-01-004": "-47,4,-9",
        "al-05-01-003": "1",
        "al-05-01-005": "-47",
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
