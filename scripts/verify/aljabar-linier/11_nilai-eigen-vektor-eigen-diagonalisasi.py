"""Verifikasi angka subbab AL 11.1 nilai eigen, vektor eigen, dan diagonalisasi.

Semua hitungan memakai SymPy (eksak: Rational dan pangkat simbolik).
Skrip memeriksa:
- Contoh 1 dosen (P15): A = [[1,2],[4,3]] dan v = (1,2) memenuhi
  Av = 5v; polinom karakteristik det(lam I - A) = (lam-5)(lam+1);
  ruang eigen lam=5 berbasis {(1,2)} dan lam=-1 berbasis {(1,-1)};
  trace = 4 = 5 + (-1) dan det = -5 = 5 * (-1);
- Contoh 2 dosen (P15): A = [[1,0,-2],[0,1,2],[-1,0,0]] berpolinom
  karakteristik (lam-1)(lam-2)(lam+1), nilai eigen -1, 1, 2 masing-masing
  ma = 1, dengan basis ruang eigen {(1,-1,1)}, {(0,1,0)}, {(-2,2,1)};
- Contoh 3 dosen (P15 + papan 02122026): A = [[2,1,1],[1,2,1],[1,1,2]]
  berpolinom karakteristik (lam-1)^2(lam-4); ma(lam=1) = 2 dengan basis
  {(-1,1,0), (-1,0,1)} sehingga mg(lam=1) = 2 (bidang x+y+z=0), dan
  ma(lam=4) = 1 dengan basis {(1,1,1)} sehingga mg(lam=4) = 1; karena
  mg = ma untuk semua lam, A dapat didiagonalisasi (P^-1 A P diagonal);
- Contoh 5 dosen (P15 + papan): A = [[1,0,0],[0,1,1],[0,1,1]] bernilai
  eigen 0, 1, 2 dengan vektor eigen (0,-1,1), (1,0,0), (0,1,1);
  P = [[0,1,0],[-1,0,1],[1,0,1]] mempunyai invers
  [[0,-1/2,1/2],[1,0,0],[0,1/2,1/2]] dan P^-1 A P = diag(0,1,2),
  AP = PD; P lain [[1,0,0],[0,-1,1],[0,1,1]] memberi diag(1,0,2);
- Contoh 7 dosen (P15): A^1000 = P D^1000 P^-1
  = [[1,0,0],[0,2^999,2^999],[0,2^999,2^999]], dengan pola
  A^k = [[1,0,0],[0,2^(k-1),2^(k-1)],[0,2^(k-1),2^(k-1)]] dicek
  untuk k = 1..5 dengan perkalian langsung;
- Latihan P15 No. 1a [[1,4],[2,3]] (lam = 5, -1), No. 1b [[-2,-7],[1,2]]
  (polinom lam^2 + 3, tanpa nilai eigen real), No. 1c
  [[4,0,1],[-2,1,0],[-2,0,1]] (lam = 1, 2, 3), No. 1d
  [[1,0,-2],[0,0,0],[-2,0,4]] (lam = 0 ma 2 mg 2, lam = 5);
- Latihan P15 No. 2: A = [[-1,0,3],[0,2,0],[-1,0,3]] bernilai eigen
  0 (basis {(3,0,1)}) dan 2 (ma 2, basis {(1,0,1), (0,1,0)}, mg 2);
- Latihan P15 No. 3: B = [[3,-2,0],[0,1,0],[-4,4,1]] berpolinom
  (lam-1)^2(lam-3); mg(lam=1) = 2 = ma(lam=1) dengan basis
  {(1,1,0), (0,0,1)}, mg(lam=3) = 1 dengan basis {(1,0,-2)}, jadi B
  dapat didiagonalisasi (P^-1 B P diagonal);
- Latihan P15 No. 4: dari basis ruang eigen lam=-3 {(1,3)} dan lam=1
  {(-1,2)} diperoleh A = P D P^-1 = [[-3/5,-4/5],[-24/5,-7/5]];
- UAS ALIN 2025 A.4: u = (1,-1,1) adalah vektor eigen dari
  A = [[2,-1,-1],[0,3,1],[0,1,3]] dengan lam = 2;
- UAS ALIN 2025 A.5: untuk A = [[1,2],[4,3]] dan v = (1,2) (lam = 5),
  multiplisitas geometri mg(lam=5) = 1;
- UAS ALIN 2025 B.2: A = [[0,0,-2],[1,2,1],[1,0,3]] berpolinom
  (lam-1)(lam-2)^2; lam=1 ma 1 mg 1 basis {(-2,1,1)}; lam=2 ma 2 mg 2
  basis {(-1,0,1), (0,1,0)}; A dapat didiagonalisasi dengan
  P berkolom (-2,1,1), (-1,0,1), (0,1,0) dan D = diag(1,2,2),
  dicek P^-1 A P = D dan AP = PD;
- Remedial UAS (papan 02122026 hlm. 20, 24-26): untuk matriks yang
  sama dengan A.4, u = (-2,2,2) memberi lam = 4 dan v = (0,-1,1)
  memberi lam = 2; polinomnya (lam-2)^2(lam-4) dengan basis
  E_{lam=2} = {(1,0,0), (0,-1,1)} sehingga mg(lam=2) = 2, dan basis
  E_{lam=4} = {(-1,1,1)};
- penyangkal adaptasi berlabel: C = [[2,1],[0,2]] berpolinom
  (lam-2)^2 (ma = 2) tetapi ruang eigennya berdimensi 1 (mg = 1),
  jadi C tidak dapat didiagonalisasi.

Sumber: P15. Nilai dan Vektor Eigen.pdf (13 hlm; slide 2-25: definisi,
Contoh 1-3, diagonalisasi, Contoh 5, catatan P lain, aplikasi A^k,
Contoh 7, Latihan No. 1-4), 02122026.pdf (28 hlm foto papan: Contoh 3
dan Contoh 5 dengan notasi ma/mg, A^1000, remedial UAS No. 4-5), dan
UAS ALIN 2025 (BU ANIT).jpg A.4, A.5, B.2. Syarat mg = ma dinyatakan
dalam bentuk teorema baku yang konsisten dengan pemakaian ma/mg dosen
pada contoh-contohnya; papan dan slide menunjukkan perhitungannya per
contoh, bukan bunyi teoremanya secara eksplisit.

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
from pathlib import Path

import sympy as sp

lam = sp.symbols("lam")


def vec(*entries):
    return sp.Matrix([sp.sympify(entry) for entry in entries])


def mat(rows):
    return sp.Matrix([[sp.sympify(entry) for entry in row] for row in rows])


def charpoly(A):
    """Polinom karakteristik det(lam I - A), terfaktor."""
    return sp.factor(A.charpoly(lam).as_expr())


def eigenspace(A, value):
    """Basis ruang eigen Null(A - value I) menurut SymPy."""
    return (A - value * sp.eye(A.rows)).nullspace()


def check_basis(A, value, basis, label, details):
    """Setiap vektor basis memenuhi A b = value b dan bebas linier."""
    for b in basis:
        assert A * b == value * b, f"{label}: {b.T} bukan vektor eigen lam={value}"
    if basis:
        M = sp.Matrix.hstack(*basis)
        assert M.rank() == len(basis), f"{label}: basis lam={value} tidak bebas linier"
    details.append(f"{label}: basis lam={value} {[tuple(b) for b in basis]} terverifikasi")


def check_diagonalizable(A, columns, diag_values, label, details, expected_det=None):
    """P berkolom vektor eigen memberi P^-1 A P = diag(diag_values) dan AP = PD."""
    P = sp.Matrix.hstack(*columns)
    D = sp.diag(*diag_values)
    assert P.det() != 0, f"{label}: P singular"
    if expected_det is not None:
        # det(P) dihitung eksplisit di sini: audit menemukan MDX lama
        # mengklaim det(P) = 1 untuk Contoh 5, padahal nilainya 2.
        assert P.det() == expected_det, f"{label}: det(P) = {P.det()}, diharapkan {expected_det}"
    assert sp.simplify(P.inv() * A * P - D) == sp.zeros(A.rows), f"{label}: P^-1 A P != D"
    assert A * P == P * D, f"{label}: AP != PD"
    details.append(f"{label}: P^-1 A P = diag{tuple(diag_values)} dan AP = PD terverifikasi")
    return P, D


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = []
    results = {}

    # --- Contoh 1 dosen: A = [[1,2],[4,3]], v = (1,2), lam = 5 ---
    A1 = mat([[1, 2], [4, 3]])
    v1 = vec(1, 2)
    assert A1 * v1 == 5 * v1
    assert charpoly(A1) == (lam - 5) * (lam + 1)
    check_basis(A1, 5, [vec(1, 2)], "Contoh 1", details)
    check_basis(A1, -1, [vec(1, -1)], "Contoh 1", details)
    assert len(eigenspace(A1, 5)) == 1 and len(eigenspace(A1, -1)) == 1
    assert A1.trace() == 4 and A1.det() == -5  # 5 + (-1), 5 * (-1)
    results["ex-al-11-01-001"] = "5"
    details.append("Contoh 1: Av = 5v, polinom (lam-5)(lam+1), trace 4, det -5")

    # --- Contoh 2 dosen: nilai eigen -1, 1, 2 ---
    A2 = mat([[1, 0, -2], [0, 1, 2], [-1, 0, 0]])
    assert charpoly(A2) == (lam - 1) * (lam - 2) * (lam + 1)
    check_basis(A2, -1, [vec(1, -1, 1)], "Contoh 2", details)
    check_basis(A2, 1, [vec(0, 1, 0)], "Contoh 2", details)
    check_basis(A2, 2, [vec(-2, 2, 1)], "Contoh 2", details)
    assert A2.trace() == 2 and A2.det() == -2  # -1+1+2, (-1)*1*2

    # --- Contoh 3 dosen + papan: lam = 1 (ma 2, mg 2), lam = 4 (ma 1, mg 1) ---
    A3 = mat([[2, 1, 1], [1, 2, 1], [1, 1, 2]])
    assert charpoly(A3) == (lam - 1) ** 2 * (lam - 4)
    basis1 = [vec(-1, 1, 0), vec(-1, 0, 1)]
    check_basis(A3, 1, basis1, "Contoh 3", details)
    check_basis(A3, 4, [vec(1, 1, 1)], "Contoh 3", details)
    assert len(eigenspace(A3, 1)) == 2 and len(eigenspace(A3, 4)) == 1
    for b in basis1:  # E_{lam=1} adalah bidang x + y + z = 0
        assert sum(b) == 0
    check_diagonalizable(A3, basis1 + [vec(1, 1, 1)], [1, 1, 4], "Contoh 3", details, expected_det=3)
    results["ex-al-11-01-002"] = "2"  # mg(lam=1)

    # --- Contoh 5 + 7 dosen: diagonalisasi dan A^1000 ---
    A5 = mat([[1, 0, 0], [0, 1, 1], [0, 1, 1]])
    assert charpoly(A5) == lam * (lam - 1) * (lam - 2)
    cols5 = [vec(0, -1, 1), vec(1, 0, 0), vec(0, 1, 1)]
    for value, b in zip([0, 1, 2], cols5):
        check_basis(A5, value, [b], "Contoh 5", details)
    P5, D5 = check_diagonalizable(A5, cols5, [0, 1, 2], "Contoh 5", details, expected_det=2)
    assert P5 == mat([[0, 1, 0], [-1, 0, 1], [1, 0, 1]])
    assert P5.inv() == mat([[0, "-1/2", "1/2"], [1, 0, 0], [0, "1/2", "1/2"]])
    P5b, _ = check_diagonalizable(
        A5, [vec(1, 0, 0), vec(0, -1, 1), vec(0, 1, 1)], [1, 0, 2], "Contoh 5 P lain", details,
        expected_det=-2,
    )
    assert P5b == mat([[1, 0, 0], [0, -1, 1], [0, 1, 1]])
    for k in range(1, 6):  # pola A^k dicek dengan perkalian langsung
        expected = mat([[1, 0, 0], [0, 2 ** (k - 1), 2 ** (k - 1)], [0, 2 ** (k - 1), 2 ** (k - 1)]])
        assert A5**k == expected, f"pola A^{k} gagal"
    A1000 = P5 * (D5**1000) * P5.inv()
    assert A1000 == mat([[1, 0, 0], [0, 2**999, 2**999], [0, 2**999, 2**999]])
    results["ex-al-11-01-003"] = "2^999"  # entri (2,2) dari A^1000
    details.append("Contoh 7: A^1000 = [[1,0,0],[0,2^999,2^999],[0,2^999,2^999]]")

    # --- Latihan No. 1a-1d ---
    L1a = mat([[1, 4], [2, 3]])
    assert charpoly(L1a) == (lam - 5) * (lam + 1)
    check_basis(L1a, 5, [vec(1, 1)], "Latihan 1a", details)
    check_basis(L1a, -1, [vec(-2, 1)], "Latihan 1a", details)

    L1b = mat([[-2, -7], [1, 2]])
    assert charpoly(L1b) == lam**2 + 3
    assert sp.discriminant(lam**2 + 3, lam) < 0  # tanpa nilai eigen real
    details.append("Latihan 1b: polinom lam^2 + 3, nilai eigen +- i*sqrt(3), tidak real")

    L1c = mat([[4, 0, 1], [-2, 1, 0], [-2, 0, 1]])
    assert charpoly(L1c) == (lam - 1) * (lam - 2) * (lam - 3)
    check_basis(L1c, 1, [vec(0, 1, 0)], "Latihan 1c", details)
    check_basis(L1c, 2, [vec(1, -2, -2)], "Latihan 1c", details)
    check_basis(L1c, 3, [vec(1, -1, -1)], "Latihan 1c", details)

    L1d = mat([[1, 0, -2], [0, 0, 0], [-2, 0, 4]])
    assert charpoly(L1d) == lam**2 * (lam - 5)
    check_basis(L1d, 0, [vec(2, 0, 1), vec(0, 1, 0)], "Latihan 1d", details)
    check_basis(L1d, 5, [vec(1, 0, -2)], "Latihan 1d", details)
    assert len(eigenspace(L1d, 0)) == 2

    # --- Latihan No. 2 ---
    L2 = mat([[-1, 0, 3], [0, 2, 0], [-1, 0, 3]])
    assert charpoly(L2) == lam * (lam - 2) ** 2
    check_basis(L2, 0, [vec(3, 0, 1)], "Latihan 2", details)
    check_basis(L2, 2, [vec(1, 0, 1), vec(0, 1, 0)], "Latihan 2", details)
    assert len(eigenspace(L2, 2)) == 2

    # --- Latihan No. 3: B dapat didiagonalisasi ---
    B3 = mat([[3, -2, 0], [0, 1, 0], [-4, 4, 1]])
    assert charpoly(B3) == (lam - 1) ** 2 * (lam - 3)
    basisB1 = [vec(1, 1, 0), vec(0, 0, 1)]
    check_basis(B3, 1, basisB1, "Latihan 3", details)
    check_basis(B3, 3, [vec(1, 0, -2)], "Latihan 3", details)
    assert len(eigenspace(B3, 1)) == 2
    check_diagonalizable(B3, basisB1 + [vec(1, 0, -2)], [1, 1, 3], "Latihan 3", details)

    # --- Latihan No. 4: A dari basis ruang eigen ---
    P4 = sp.Matrix.hstack(vec(1, 3), vec(-1, 2))
    A4 = P4 * sp.diag(-3, 1) * P4.inv()
    assert A4 == mat([["-3/5", "-4/5"], ["-24/5", "-7/5"]])
    assert A4 * vec(1, 3) == -3 * vec(1, 3) and A4 * vec(-1, 2) == vec(-1, 2)
    details.append("Latihan 4: A = [[-3/5,-4/5],[-24/5,-7/5]]")

    # --- UAS A.4: u = (1,-1,1) -> lam = 2 ---
    AU = mat([[2, -1, -1], [0, 3, 1], [0, 1, 3]])
    assert AU * vec(1, -1, 1) == 2 * vec(1, -1, 1)
    results["al-11-01-003"] = "2"
    details.append("UAS A.4: A(1,-1,1) = (2,-2,2) = 2(1,-1,1)")

    # --- UAS A.5: mg(lam=5) = 1 untuk A1, v = (1,2) ---
    assert len(eigenspace(A1, 5)) == 1
    details.append("UAS A.5: v=(1,2) -> lam=5, mg(lam=5) = 1")

    # --- UAS B.2: diagonalisasi penuh ---
    AB = mat([[0, 0, -2], [1, 2, 1], [1, 0, 3]])
    assert charpoly(AB) == (lam - 1) * (lam - 2) ** 2
    check_basis(AB, 1, [vec(-2, 1, 1)], "UAS B.2", details)
    basisB2 = [vec(-1, 0, 1), vec(0, 1, 0)]
    check_basis(AB, 2, basisB2, "UAS B.2", details)
    assert len(eigenspace(AB, 1)) == 1 and len(eigenspace(AB, 2)) == 2
    PB, _ = check_diagonalizable(AB, [vec(-2, 1, 1)] + basisB2, [1, 2, 2], "UAS B.2", details)
    assert PB.det() == 1
    assert AB.trace() == 5 and AB.det() == 4  # 1+2+2, 1*2*2
    results["ex-al-11-01-004"] = "2"  # mg(lam=2)

    # --- Remedial UAS (papan): lam = 4 untuk (-2,2,2); mg(lam=2) = 2 ---
    assert AU * vec(-2, 2, 2) == 4 * vec(-2, 2, 2)
    assert AU * vec(0, -1, 1) == 2 * vec(0, -1, 1)
    assert charpoly(AU) == (lam - 2) ** 2 * (lam - 4)
    check_basis(AU, 2, [vec(1, 0, 0), vec(0, -1, 1)], "Remedial", details)
    check_basis(AU, 4, [vec(-1, 1, 1)], "Remedial", details)
    assert len(eigenspace(AU, 2)) == 2
    results["al-11-01-005"] = "2"  # mg(lam=2)
    details.append("Remedial: A(-2,2,2) = 4(-2,2,2); mg(lam=2) = 2 = ma(lam=2)")

    # --- Penyangkal adaptasi: C = [[2,1],[0,2]] tidak dapat didiagonalisasi ---
    C = mat([[2, 1], [0, 2]])
    assert charpoly(C) == (lam - 2) ** 2
    check_basis(C, 2, [vec(1, 0)], "Penyangkal C", details)
    assert len(eigenspace(C, 2)) == 1  # mg = 1 < ma = 2
    details.append("Penyangkal C: ma(lam=2) = 2 tetapi mg(lam=2) = 1, tidak dapat didiagonalisasi")

    if args.details:
        for line in details:
            print(f"# {line}")
    print(json.dumps(results, ensure_ascii=False, sort_keys=True))

    if args.render_charts:
        render_charts()


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

    out_dir = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/aljabar-linier"
    out_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "figure.dpi": 150})

    # Grafik 1: arah tetap vektor eigen (Contoh 1) + ruang eigen Contoh 3
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1)
    A = np.array([[1.0, 2.0], [4.0, 3.0]])
    v = np.array([1.0, 2.0])
    w = np.array([1.0, -1.0])
    u = np.array([2.0, 0.0])
    ax.plot([-2.2, 5.6], [-4.4, 11.2], color="#1f77b4", lw=1, ls=":", alpha=0.6)
    ax.plot([-2.2, 2.2], [2.2, -2.2], color="#2ca02c", lw=1, ls=":", alpha=0.6)
    ax.quiver(0, 0, *v, color="#1f77b4", lw=2.2, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, *(A @ v), color="#d62728", lw=2.2, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, *w, color="#2ca02c", lw=2.2, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, *(A @ w), color="#ff7f0e", lw=2.2, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, *u, color="#7f7f7f", lw=1.8, angles="xy", scale_units="xy", scale=1)
    ax.quiver(0, 0, *(A @ u), color="#7f7f7f", lw=1.8, ls="--", angles="xy", scale_units="xy", scale=1)
    ax.text(1.15, 2.1, "v = (1, 2)", color="#1f77b4", fontsize=10)
    ax.text(5.15, 9.4, "Av = (5, 10) = 5v", color="#d62728", fontsize=10)
    ax.text(1.15, -1.35, "w = (1, -1)", color="#2ca02c", fontsize=10)
    ax.text(-2.15, 1.3, "Aw = (-1, 1) = -w", color="#ff7f0e", fontsize=10)
    ax.text(2.15, 0.25, "u = (2, 0)", color="#7f7f7f", fontsize=10)
    ax.text(2.15, 7.4, "Au = (2, 8)", color="#7f7f7f", fontsize=10)
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlim(-2.6, 6.4)
    ax.set_ylim(-2.6, 11.4)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Arah tetap: Av = λv (Contoh 1)")
    ax.grid(alpha=0.25)

    ax3 = fig.add_subplot(1, 2, 2, projection="3d")
    b1 = np.array([-1.0, 1.0, 0.0])
    b2 = np.array([-1.0, 0.0, 1.0])
    ss, tt = np.meshgrid(np.linspace(-1.3, 1.3, 8), np.linspace(-1.3, 1.3, 8))
    ax3.plot_surface(
        ss * b1[0] + tt * b2[0], ss * b1[1] + tt * b2[1], ss * b1[2] + tt * b2[2],
        color="#9467bd", alpha=0.18,
    )
    tline = np.linspace(-1.6, 1.6, 2)
    ax3.plot(tline, tline, tline, color="#d62728", lw=2.5)
    ax3.quiver(0, 0, 0, *b1, color="#1f77b4", lw=2, arrow_length_ratio=0.1)
    ax3.quiver(0, 0, 0, *b2, color="#1f77b4", lw=2, arrow_length_ratio=0.1)
    ax3.quiver(0, 0, 0, 1, 1, 1, color="#d62728", lw=2, arrow_length_ratio=0.08)
    ax3.text(-1.35, 1.15, 0.1, "(-1, 1, 0)", color="#1f77b4", fontsize=9)
    ax3.text(-1.35, -0.25, 1.05, "(-1, 0, 1)", color="#1f77b4", fontsize=9)
    ax3.text(1.05, 1.05, 1.15, "(1, 1, 1)", color="#d62728", fontsize=9)
    ax3.text(-1.6, 0.6, 1.55, "E(λ=1): bidang x+y+z=0", color="#9467bd", fontsize=9)
    ax3.text(1.3, -0.9, 0.6, "E(λ=4): garis span{(1,1,1)}", color="#d62728", fontsize=9)
    ax3.set_xlabel("x")
    ax3.set_ylabel("y")
    ax3.set_zlabel("z")
    ax3.set_title("Ruang eigen Contoh 3: bidang dan garis")
    fig.tight_layout()
    fig.savefig(out_dir / "vektor-eigen-arah-tetap.png")
    plt.close(fig)

    # Grafik 2: peta diagonalisasi (Contoh 5/7) + perbandingan ma dan mg
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    boxes = [
        (0.4, 6.4, 3.4, 2.6, "#1f77b4", "A\n[[1,0,0],[0,1,1],[0,1,1]]"),
        (6.2, 6.4, 3.4, 2.6, "#2ca02c", "D = diag(0, 1, 2)"),
        (0.4, 1.2, 3.4, 2.6, "#d62728", "A^1000"),
        (6.2, 1.2, 3.4, 2.6, "#9467bd", "D^1000 =\ndiag(0, 1, 2^1000)"),
    ]
    for x, y, wdt, hgt, color, label in boxes:
        ax.add_patch(FancyBboxPatch((x, y), wdt, hgt, boxstyle="round,pad=0.12",
                                    facecolor=color, alpha=0.14, edgecolor=color, lw=1.6))
        ax.text(x + wdt / 2, y + hgt / 2, label, ha="center", va="center", fontsize=10.5, color=color)
    ax.add_patch(FancyArrowPatch((3.9, 7.7), (6.1, 7.7), arrowstyle="->", mutation_scale=16, color="black"))
    ax.text(5.0, 8.15, "D = P⁻¹AP", ha="center", fontsize=10.5)
    ax.add_patch(FancyArrowPatch((7.9, 6.3), (7.9, 3.9), arrowstyle="->", mutation_scale=16, color="black"))
    ax.text(8.15, 5.1, "pangkatkan\ntiap entri", fontsize=9.5, va="center")
    ax.add_patch(FancyArrowPatch((6.1, 2.5), (3.9, 2.5), arrowstyle="->", mutation_scale=16, color="black"))
    ax.text(5.0, 2.95, "A^1000 = PD^1000P⁻¹", ha="center", fontsize=10.5)
    ax.add_patch(FancyArrowPatch((2.1, 6.3), (2.1, 3.9), arrowstyle="->", mutation_scale=16,
                                 color="#7f7f7f", linestyle="--"))
    ax.text(0.55, 5.1, "perkalian\n1000 kali\n(tidak dipakai)", fontsize=9.5, va="center", color="#7f7f7f")
    ax.set_title("Peta diagonalisasi dan pangkat matriks (Contoh 3)")

    ax2 = fig.add_subplot(1, 2, 2)
    labels = ["Contoh 2\nλ=1", "Contoh 2\nλ=4", "UAS B.2\nλ=1", "UAS B.2\nλ=2", "C=[[2,1],[0,2]]\nλ=2"]
    ma = [2, 1, 1, 2, 2]
    mg = [2, 1, 1, 2, 1]
    xpos = np.arange(len(labels))
    ax2.bar(xpos - 0.19, ma, width=0.38, color="#1f77b4", label="ma (aljabar)")
    ax2.bar(xpos + 0.19, mg, width=0.38, color="#ff7f0e", label="mg (geometri)")
    for i, (a, g) in enumerate(zip(ma, mg)):
        ax2.text(i - 0.19, a + 0.06, str(a), ha="center", fontsize=10)
        ax2.text(i + 0.19, g + 0.06, str(g), ha="center", fontsize=10)
    ax2.annotate("mg < ma:\ntidak dapat\ndidiagonalisasi", xy=(4.19, 1.0), xytext=(3.1, 2.35),
                 fontsize=9.5, color="#d62728",
                 arrowprops=dict(arrowstyle="->", color="#d62728"))
    ax2.set_xticks(xpos)
    ax2.set_xticklabels(labels, fontsize=9)
    ax2.set_ylim(0, 3.1)
    ax2.set_ylabel("multiplisitas")
    ax2.set_title("Syarat diagonalisasi: mg = ma untuk semua λ")
    ax2.legend(fontsize=9)
    ax2.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "diagonalisasi-peta.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
