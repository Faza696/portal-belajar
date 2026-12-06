"""Verifikasi angka subbab AL 7.2 span dan kebebasan linear.

Semua hitungan memakai Fraction (eksak) dengan RREF sendiri. Skrip memeriksa:
- uji membangun: S membangun R^m jika dan hanya jika matriks kolomnya
  mempunyai pivot di setiap baris (SPL ruas umum selalu konsisten),
- uji bebas linier: S bebas linier jika dan hanya jika matriks kolomnya
  mempunyai pivot di setiap kolom (SPL homogen hanya solusi trivial),
- relasi bergantung konkret dan syarat konsistensi ruas umum,
- polinom P2 lewat vektor koefisien (konstanta, x, x^2),
- kunci bank soal subbab 7.2: huruf jawaban PG plus nilai numerik opsi yang
  ditunjuk untuk soal hitungan (003, 005, 007), dan nilai kebenaran tiap opsi
  untuk soal pernyataan (002, 006).

Sumber: 21102026 .pdf hlm. 10-17, 19 (definisi membangun, papan vektor
satuan dan matriks elementer, hubungan tiga definisi), 04112026.pdf hlm. 7
(Latihan 2a dan 3), ilovepdf_merged (10).pdf hlm. 10, 67-70, 74 (definisi
membangun dan bebas linier, Contoh 1-2, Latihan 2a/2b/3).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
Opsi: --details (rincian pemeriksaan), --render-charts (dua PNG editorial).
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/07-kombinasi-span-dan-basis.yaml"
SUBBAB = "span-dan-kebebasan-linear"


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


def matrix_of(columns):
    """Matriks dengan vektor-vektor S sebagai kolom."""
    return [list(row) for row in zip(*columns)]


def rank(columns):
    return len(rref(matrix_of(columns))[1])


def spans(columns, m):
    """S membangun R^m jika rank = m (pivot di setiap baris)."""
    return rank(columns) == m


def independent(columns):
    """S bebas linier jika rank = banyak vektor (pivot di setiap kolom)."""
    return rank(columns) == len(columns)


def solve(columns, target):
    """Solusi tunggal A k = target, atau None bila tidak konsisten / tak tunggal."""
    rows = [list(row) for row in zip(*columns, target)]
    reduced, pivots = rref(rows)
    n = len(columns)
    if n in pivots:
        return None  # baris kontradiksi: target bukan kombinasi linier
    if len(pivots) < n:
        return "banyak"
    return tuple(reduced[i][-1] for i in range(n))


def null_relation(columns):
    """Satu relasi tak trivial k1 v1 + ... + kn vn = 0, atau None bila bebas."""
    reduced, pivots = rref(matrix_of(columns))
    n = len(columns)
    free = [col for col in range(n) if col not in pivots]
    if not free:
        return None
    free_col = free[0]
    relation = [F(0)] * n
    relation[free_col] = F(1)
    for row, col in enumerate(pivots):
        relation[col] = -reduced[row][free_col]
    # Skalakan ke bilangan bulat terkecil agar relasi mudah dibaca.
    from math import gcd
    den = 1
    for value in relation:
        den = den * value.denominator // gcd(den, value.denominator)
    ints = [int(value * den) for value in relation]
    common = 0
    for value in ints:
        common = gcd(common, abs(value))
    if common > 1:
        ints = [value // common for value in ints]
    first = next((value for value in ints if value), 0)
    if first < 0:
        ints = [-value for value in ints]
    return tuple(ints)


def parse_int_option(text):
    """Ambil bilangan bulat dari teks opsi PG (mis. '$5$' -> 5, '$-2$' -> -2)."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip()
    return int(cleaned)


def combine(columns, coeffs):
    return tuple(
        sum(F(k) * F(v[i]) for k, v in zip(coeffs, columns))
        for i in range(len(columns[0]))
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()

    details = {}

    # --- Contoh 1 (mudah, adaptasi): span dua vektor R^2 + bebas terpandu ---
    u1, v1 = (F(1), F(1)), (F(1), F(-1))
    assert spans((u1, v1), 2) and independent((u1, v1))
    k1 = solve((u1, v1), (F(3), F(1)))
    assert k1 == (F(2), F(1)) and combine((u1, v1), k1) == (F(3), F(1))
    assert solve((u1, v1), (F(0), F(0))) == (F(0), F(0))  # homogen hanya trivial
    # Span satu vektor hanya garis: (1, 1) tidak membangun R^2.
    assert not spans((u1,), 2)
    assert solve((u1,), (F(1), F(0))) is None  # (1, 0) di luar garis y = x
    details["ex-al-07-02-001"] = {"koefisien (3,1)": k1, "rank": rank((u1, v1))}

    # --- Contoh 2 (sedang, sumber): (1,1,2),(1,0,1),(2,1,3) tidak membangun R^3 ---
    w1, w2, w3 = (F(1), F(1), F(2)), (F(1), F(0), F(1)), (F(2), F(1), F(3))
    trio = (w1, w2, w3)
    assert rank(trio) == 2 and not spans(trio, 3) and not independent(trio)
    rel2 = null_relation(trio)
    assert rel2 == (1, 1, -1) and combine(trio, rel2) == (F(0), F(0), F(0))
    # Syarat konsistensi sumber (hlm. 68): u3 - u1 - u2 = 0 untuk ruas umum.
    for target in [(F(1), F(1), F(2)), (F(3), F(1), F(4)), (F(0), F(0), F(0))]:
        assert target[2] - target[0] - target[1] == 0
        assert solve(trio, target) == "banyak" or target == (F(0), F(0), F(0))
    for target in [(F(0), F(0), F(1)), (F(1), F(0), F(0))]:
        assert target[2] - target[0] - target[1] != 0
        assert solve(trio, target) is None  # di luar span: tidak konsisten
    details["ex-al-07-02-002"] = {"relasi": rel2, "rank": rank(trio),
                                  "w3 = w1 + w2": combine((w1, w2), (1, 1)) == w3}

    # Prosa papan (21102026 hlm. 11-13): vektor satuan membangun R^3 dan R^2,
    # matriks elementer membangun M2x2; contoh (1,2,3) dan [[3,17],[20,10]].
    e_r3 = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))
    assert spans(e_r3, 3) and independent(e_r3)
    assert solve(e_r3, (F(1), F(2), F(3))) == (F(1), F(2), F(3))
    e_r2 = ((F(1), F(0)), (F(0), F(1)))
    assert spans(e_r2, 2) and solve(e_r2, (F(-5), F(7))) == (F(-5), F(7))
    e_m = ((F(1), F(0), F(0), F(0)), (F(0), F(1), F(0), F(0)),
           (F(0), F(0), F(1), F(0)), (F(0), F(0), F(0), F(1)))
    assert spans(e_m, 4)
    assert solve(e_m, (F(3), F(17), F(20), F(10))) == (F(3), F(17), F(20), F(10))
    details["papan satuan"] = {"(1,2,3)": solve(e_r3, (F(1), F(2), F(3))),
                               "[[3,17],[20,10]]": solve(e_m, (F(3), F(17), F(20), F(10)))}

    # Prosa slide Contoh 1 (hlm. 69): u = (-1,3,2), a = (1,1,-1) bebas linier.
    s1, s2 = (F(-1), F(3), F(2)), (F(1), F(1), F(-1))
    assert independent((s1, s2)) and solve((s1, s2), (F(0), F(0), F(0))) == (F(0), F(0))
    assert not spans((s1, s2), 3)  # dua vektor tidak membangun R^3
    details["slide contoh 1"] = {"rank": rank((s1, s2))}

    # --- Contoh 3 (sedang, sumber Latihan 2a + 3): polinom P2 ---
    # Koefisien ditulis (konstanta, x, x^2): 6 - x^2 -> (6, 0, -1);
    # 6 + x + 4x^2 -> (6, 1, 4).
    p1, p2 = (F(6), F(0), F(-1)), (F(6), F(1), F(4))
    pair = (p1, p2)
    assert independent(pair)  # Latihan 2a: bebas linier
    assert solve(pair, (F(0), F(0), F(0))) == (F(0), F(0))
    assert not spans(pair, 3)  # Latihan 3: tidak membangun P2
    # Syarat konsistensi ruas umum (a, b, c): a - 30b + 6c = 0.
    for target in [(F(6), F(0), F(-1)), (F(12), F(1), F(3)), (F(0), F(1), F(5))]:
        assert target[0] - 30 * target[1] + 6 * target[2] == 0
        assert solve(pair, target) is not None
    x2 = (F(0), F(0), F(1))  # polinom x^2 tidak terjangkau
    assert x2[0] - 30 * x2[1] + 6 * x2[2] == 6 and solve(pair, x2) is None
    details["ex-al-07-02-003"] = {"homogen": solve(pair, (F(0), F(0), F(0))),
                                  "x^2 konsisten": solve(pair, x2)}

    # Prosa Latihan 2b (hlm. 74): empat polinom di P2 pasti bergantung.
    q1 = (F(1), F(3), F(3))    # 1 + 3x + 3x^2
    q2 = (F(0), F(1), F(4))    # x + 4x^2
    q3 = (F(5), F(6), F(3))    # 5 + 6x + 3x^2
    q4 = (F(7), F(2), F(-1))   # 7 + 2x - x^2
    quad = (q1, q2, q3, q4)
    assert not independent(quad) and rank(quad) == 3
    rel2b = null_relation(quad)
    assert rel2b == (17, -5, -9, 4) and combine(quad, rel2b) == (F(0), F(0), F(0))
    details["latihan 2b"] = {"relasi": rel2b, "rank": rank(quad)}

    # --- Ilustrasi tiga vektor bergantung (sumber slide Contoh 2) ---
    a4, b4, c4 = (F(-1), F(3), F(2)), (F(1), F(1), F(-1)), (F(2), F(-6), F(-4))
    trio4 = (a4, b4, c4)
    assert not independent(trio4) and rank(trio4) == 2
    rel4 = null_relation(trio4)
    assert rel4 == (2, 0, 1) and combine(trio4, rel4) == (F(0), F(0), F(0))
    # Solusi umum homogen: (k1, k2, k3) = (2t, 0, t); cek t = 1 dan t = -3.
    for t in (F(1), F(-3), F(0)):
        assert combine(trio4, (2 * t, F(0), t)) == (F(0), F(0), F(0))
    assert combine((a4, b4), (-2, 0)) == c4  # c = -2a + 0b
    details["ilustrasi bergantung"] = {"relasi": rel4, "c = -2a": combine((a4,), (-2,)) == c4}

    # Uji cepat turunan definisi: vektor nol dan kelipatan skalar bergantung.
    assert not independent(((F(0), F(0)), (F(1), F(2))))
    assert null_relation(((F(0), F(0)), (F(1), F(2)))) == (1, 0)
    assert not independent(((F(1), F(2)), (F(2), F(4))))
    assert null_relation(((F(1), F(2)), (F(2), F(4)))) == (2, -1)
    details["uji cepat"] = {"nol": null_relation(((F(0), F(0)), (F(1), F(2)))),
                            "kelipatan": null_relation(((F(1), F(2)), (F(2), F(4))))}

    # Pola Kuis B.2 (11112026.pdf hlm. 14-16): span dan bebas dari tiga vektor.
    b2_trio = ((F(3), F(1), F(-4)), (F(2), F(5), F(6)), (F(1), F(4), F(8)))
    assert independent(b2_trio) and spans(b2_trio, 3) and rank(b2_trio) == 3
    # Pola Kuis A.5: S = {(1,1,1), (0,1,1), (0,0,a)} bebas jika dan hanya jika a != 0.
    for a_val, bebas in [(F(-2), True), (F(-1), True), (F(0), False),
                         (F(1), True), (F(2), True), (F(6), True)]:
        s_a5 = ((F(1), F(1), F(1)), (F(0), F(1), F(1)), (F(0), F(0), a_val))
        assert independent(s_a5) == bebas
    details["kuis"] = {"B.2 rank": rank(b2_trio)}

    # --- Soal hitungan ---
    # al-07-02-003: k1 untuk w = (7, 4) dari u = (1, 1), v = (2, -1).
    s003 = solve(((F(1), F(1)), (F(2), F(-1))), (F(7), F(4)))
    assert s003 == (F(5), F(1))
    # al-07-02-005: t pada c = t a + s b untuk trio slide Contoh 2.
    s005 = solve((a4, b4), c4)
    assert s005 == (F(-2), F(0))
    # al-07-02-007: a = 0 membuat S = {(1,1,1),(0,1,1),(0,0,a)} bergantung;
    # nilai a lain pada pilihan (-2, -1, 1) membuatnya bebas linier.
    trio_a5 = lambda a_val: ((F(1), F(1), F(1)), (F(0), F(1), F(1)), (F(0), F(0), a_val))
    assert not independent(trio_a5(F(0)))
    for a_val in (F(-2), F(-1), F(1)):
        assert independent(trio_a5(a_val))
    details["soal"] = {"003": s003, "005": s005, "007": 0}

    # --- Nilai kebenaran tiap opsi soal pernyataan ---
    # al-07-02-002: D benar (vektor satuan membangun R^2); A salah (vektor
    # nol tidak menambah jangkauan); B salah (pasangan segaris (1, 1), (2, 2)
    # hanya menjangkau garis y = x); C salah (satu vektor hanya menjangkau
    # satu garis).
    assert spans(((F(1), F(0)), (F(0), F(1))), 2)
    assert not spans(((F(1), F(1)), (F(2), F(2))), 2)
    assert not spans(((F(1), F(2)),), 2)
    assert not spans(((F(0), F(0)), (F(1), F(0))), 2)
    # al-07-02-006: D benar (e1, e2, e3, (1, 1, 0) membangun R^3 tetapi
    # bergantung); A salah (himpunan yang memuat vektor nol selalu
    # bergantung); B salah (membangun tidak mengimplikasikan bebas — himpunan
    # D sendiri adalah penyangkalnya); C salah (bebas tidak mengimplikasikan
    # membangun — {(1, 0, 0), (0, 1, 0)} bebas tetapi tidak membangun R^3).
    span_trio_plus = ((F(1), F(0), F(0)), (F(0), F(1), F(0)),
                      (F(0), F(0), F(1)), (F(1), F(1), F(0)))
    assert spans(span_trio_plus, 3) and not independent(span_trio_plus)
    assert independent(((F(1), F(0), F(0)), (F(0), F(1), F(0))))
    assert not spans(((F(1), F(0), F(0)), (F(0), F(1), F(0))), 3)
    assert not independent(((F(0), F(0), F(0)), (F(1), F(0), F(0))))
    details["opsi pernyataan"] = {"002": "D", "006": "D"}

    # --- Cek kunci bank soal subbab ini ---
    # huruf jawaban PG + nilai numerik opsi yang ditunjuk (soal hitungan)
    expected = {
        "al-07-02-008": ("B", None),
        "al-07-02-001": ("B", None),
        "al-07-02-002": ("D", None),
        "al-07-02-003": ("C", "5"),
        "al-07-02-004": ("A", None),
        "al-07-02-005": ("B", "-2"),
        "al-07-02-006": ("D", None),
        "al-07-02-007": ("C", "0"),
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
        "ex-al-07-02-001": "2,1",
        "ex-al-07-02-002": "1,1,-1",
        "ex-al-07-02-003": "0,0",
        "al-07-02-003": "5",
        "al-07-02-005": "-2",
        "al-07-02-007": "0",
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

    # Grafik 1: span satu vektor (garis) melawan span dua vektor bebas (bidang)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9))
    ax = axes[0]
    ts = np.linspace(-3.2, 3.2, 50)
    ax.plot(ts, ts, color="#1f77b4", lw=2, label="Span{(1, 1)}: garis y = x")
    for vec, color, label, dx, dy in [((1, 1), "#1f77b4", "(1, 1)", 0.15, 0.1),
                                      ((2, 2), "#9467bd", "2(1, 1) = (2, 2)", 0.15, 0.1),
                                      ((-1, -1), "#2ca02c", "-(1, 1) = (-1, -1)", -2.6, -0.45),
                                      ((1, 0), "#d62728", "(1, 0) ∉ Span", 0.15, -0.45)]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + dx, vec[1] + dy, label, color=color, fontsize=9)
    ax.plot(0, 0, "ko", ms=5)
    ax.set_xlim(-3.4, 3.6); ax.set_ylim(-3.4, 3.6); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.legend(fontsize=9, loc="upper left")
    ax.set_title("Span satu vektor di R²: hanya garis")
    ax.set_xlabel("x"); ax.set_ylabel("y")

    ax = axes[1]
    ax.axhspan(-3.4, 3.6, color="#1f77b4", alpha=0.08)
    for vec, color, label, dx, dy in [((1, 1), "#1f77b4", "u = (1, 1)", 0.15, 0.1),
                                      ((1, -1), "#2ca02c", "v = (1, -1)", 0.15, -0.45),
                                      ((2, 2), "#9467bd", "2u = (2, 2)", 0.15, 0.1),
                                      ((3, 1), "#d62728", "(3, 1) = 2u + v", 0.15, 0.1)]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + dx, vec[1] + dy, label, color=color, fontsize=9)
    ax.plot([2, 3], [2, 1], color="#d62728", lw=1.5, ls="--")
    ax.plot(0, 0, "ko", ms=5)
    ax.text(-3.2, 3.0, "Span{u, v} = seluruh R²", fontsize=10, fontweight="bold",
            color="#1f77b4")
    ax.set_xlim(-3.4, 4.6); ax.set_ylim(-3.4, 3.6); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.set_title("Span dua vektor bebas di R²: seluruh bidang")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    fig.tight_layout()
    fig.savefig(out_dir / "span-garis-bidang.png")
    plt.close(fig)

    # Grafik 2: bebas linier (R^2) melawan bergantung linier (R^3, bidang)
    fig = plt.figure(figsize=(11.2, 4.9))
    ax = fig.add_subplot(1, 2, 1)
    for vec, color, label, dx, dy in [((-1, 3), "#1f77b4", "u = (-1, 3, 2)", -2.6, 0.15),
                                      ((1, 1), "#2ca02c", "a = (1, 1, -1)", 0.15, 0.1)]:
        ax.annotate("", xy=vec, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(vec[0] + dx, vec[1] + dy, label, color=color, fontsize=9)
    ax.plot(0, 0, "ko", ms=5)
    ax.text(-3.2, -1.6, "k₁u + k₂a = 0 hanya untuk k₁ = k₂ = 0", fontsize=10,
            fontweight="bold", color="#2ca02c")
    ax.text(-3.2, -2.1, "dua pivot pada dua kolom: bebas linier", fontsize=10)
    ax.set_xlim(-3.4, 2.6); ax.set_ylim(-2.6, 3.8); ax.grid(alpha=0.3); ax.set_aspect("equal")
    ax.set_title("Bebas linier: hanya kombinasi trivial ke nol")
    ax.set_xlabel("koordinat pertama"); ax.set_ylabel("koordinat kedua")

    ax = fig.add_subplot(1, 2, 2, projection="3d")
    # Bidang span{(1,1,2), (1,0,1)}: titik (s + t, s, 2s + t), s, t di [-0.6, 1.6]
    ss, tt = np.meshgrid(np.linspace(-0.6, 1.6, 8), np.linspace(-0.6, 1.6, 8))
    ax.plot_surface(ss + tt, ss, 2 * ss + tt, color="#1f77b4", alpha=0.18)
    for vec, color, label in [((1, 1, 2), "#1f77b4", "v₁ = (1, 1, 2)"),
                              ((1, 0, 1), "#2ca02c", "v₂ = (1, 0, 1)"),
                              ((2, 1, 3), "#d62728", "v₃ = (2, 1, 3) = v₁ + v₂")]:
        ax.quiver(0, 0, 0, *vec, color=color, lw=2, arrow_length_ratio=0.08)
        ax.text(vec[0] + 0.1, vec[1] + 0.1, vec[2] + 0.1, label, color=color, fontsize=9)
    ax.quiver(0, 0, 0, 0, 0, 1, color="#000000", lw=2, arrow_length_ratio=0.12)
    ax.text(0.1, 0.1, 1.15, "(0, 0, 1) ∉ Span", fontsize=9)
    ax.set_xlim(-1, 3); ax.set_ylim(-1, 2.4); ax.set_zlim(-1, 4)
    ax.set_title("Bergantung linier: v₃ sudah di dalam bidang")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    fig.tight_layout()
    fig.savefig(out_dir / "bebas-bergantung.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
