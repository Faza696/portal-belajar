"""Verifikasi angka subbab AL 3.1 persamaan linear, SPL, eselon, dan OBE.

Semua hitungan memakai Fraction (eksak) dan sympy untuk RREF.
Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, Poly, sin, sqrt, symbols

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/03-spl-obe-dan-cramer.yaml"
SUBBAB = "persamaan-linear-spl-dan-obe"


def rref(rows):
    """Kembalikan RREF eksak sebagai daftar baris Fraction."""
    reduced, _pivots = Matrix(rows).rref()
    return [[F(entry) for entry in row] for row in reduced.tolist()]


def solve_unique(rows):
    """Selesaikan SPL dengan solusi tunggal; kembalikan tuple solusinya."""
    reduced = rref(rows)
    n = len(rows[0]) - 1
    assert all(reduced[i][i] == 1 for i in range(n))
    assert all(reduced[i][j] == 0 for i in range(n) for j in range(n) if j != i)
    sol = tuple(reduced[i][n] for i in range(n))
    # Solusi yang dibaca dari RREF harus memenuhi sistem asal (substitusi
    # balik) — assert tautologis sebelumnya (x == x) tidak memeriksa apa pun.
    assert all(
        sum(rows[i][j] * sol[j] for j in range(n)) == rows[i][n]
        for i in range(len(rows))
    )
    return sol


def fmt(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def rowop(rows, target, source, k):
    """Satu OBE: b_target <- b_target + k*b_source (k Fraction)."""
    out = [list(r) for r in rows]
    out[target] = [out[target][j] + k * out[source][j] for j in range(len(out[0]))]
    return out


def rowscale(rows, i, k):
    """Satu OBE: b_i <- k*b_i (k Fraction)."""
    out = [list(r) for r in rows]
    out[i] = [k * x for x in out[i]]
    return out


def rowswap(rows, i, j):
    """Satu OBE: b_i <-> b_j."""
    out = [list(r) for r in rows]
    out[i], out[j] = out[j], out[i]
    return out


def is_linear(expr, variables):
    """True bila expr linear (afin) dalam peubah-peubah itu.

    Dipakai sympy Poly: suatu ekspresi linear tepat bila ia polinom
    berderajat total <= 1 dalam peubahnya. Ekspresi yang gagal menjadi
    polinom (sin x, 1/x, x**k dengan k simbolik) otomatis bukan linear.
    """
    try:
        return Poly(expr, *variables).total_degree() <= 1
    except Exception:
        return False


def is_eb(rows):
    """True bila matriks memenuhi syarat EB (i)-(iii) slide."""
    pivots = []
    seen_zero = False
    for row in rows:
        if all(v == 0 for v in row):
            seen_zero = True
        else:
            if seen_zero:
                return False
            p = next(i for i, v in enumerate(row) if v != 0)
            if row[p] != 1:
                return False
            pivots.append(p)
    return all(pivots[i] < pivots[i + 1] for i in range(len(pivots) - 1))


def is_ebt(rows):
    """True bila matriks memenuhi syarat EB (i)-(iii) + (iv)."""
    if not is_eb(rows):
        return False
    for j in range(len(rows[0])):
        col = [rows[i][j] for i in range(len(rows))]
        if any(v == 1 for v in col) and sum(1 for v in col if v != 0) > 1:
            return False
    return True


def main():
    # --- Contoh 1 (mudah): x + y = 3, 2x - y = 3 ---
    ex1 = [[1, 1, 3], [2, -1, 3]]
    # b2 <- b2 - 2b1 memberi [0, -3, -3]; b2 <- (-1/3)b2 memberi [0, 1, 1];
    # b1 <- b1 - b2 memberi [1, 0, 2].
    assert rref(ex1) == [[F(1), F(0), F(2)], [F(0), F(1), F(1)]]
    sol1 = solve_unique(ex1)
    assert sol1 == (F(2), F(1))

    # --- Contoh 2 (sedang): 3x3 dengan solusi (1, 2, 3) ---
    # x + y + z = 6; 2x + y - z = 1; x - y + 2z = 5.
    ex2 = [[1, 1, 1, 6], [2, 1, -1, 1], [1, -1, 2, 5]]
    assert rref(ex2) == [
        [F(1), F(0), F(0), F(1)],
        [F(0), F(1), F(0), F(2)],
        [F(0), F(0), F(1), F(3)],
    ]
    sol2 = solve_unique(ex2)
    assert sol2 == (F(1), F(2), F(3))
    # Langkah tengah yang ditulis di materi:
    # b2 <- b2 - 2b1 = [0, -1, -3, -11]; b3 <- b3 - b1 = [0, -2, 1, -1];
    # b2 <- -b2 = [0, 1, 3, 11]; b3 <- b3 + 2b2 = [0, 0, 7, 21].
    assert [a - 2 * b for a, b in zip(ex2[1], ex2[0])] == [0, -1, -3, -11]
    assert [a - b for a, b in zip(ex2[2], ex2[0])] == [0, -2, 1, -1]

    # --- Contoh 3 (ujian): tak hingga banyak solusi ---
    # x + y + z = 4; 2x + y - z = 3; 3x + 2y = 7 (baris ketiga = jumlah
    # dua baris pertama, jadi bergantung).
    ex3 = [[1, 1, 1, 4], [2, 1, -1, 3], [3, 2, 0, 7]]
    assert rref(ex3) == [
        [F(1), F(0), F(-2), F(-1)],
        [F(0), F(1), F(3), F(5)],
        [F(0), F(0), F(0), F(0)],
    ]
    # EBT dibaca x - 2z = -1 dan y + 3z = 5; dengan z = t:
    # x = 2t - 1, y = 5 - 3t. Periksa satu anggota keluarga, t = 1:
    # (x, y, z) = (1, 2, 1) memenuhi ketiga persamaan.
    for row in ex3:
        assert row[0] * 1 + row[1] * 2 + row[2] * 1 == row[3]

    # --- Sistem penutup (tidak ada pemecahan): EBT lengkap ---
    # x + y = 3; 2x + 2y = 7; x - y = 1.
    close = [[F(1), F(1), F(3)], [F(2), F(2), F(7)], [F(1), F(-1), F(1)]]
    close = rowop(close, 1, 0, F(-2))
    assert close[1] == [F(0), F(0), F(1)]
    close = rowop(close, 2, 0, F(-1))
    assert close[2] == [F(0), F(-2), F(-2)]
    close = rowscale(close, 2, F(-1, 2))
    assert close[2] == [F(0), F(1), F(1)]
    close = rowop(close, 0, 2, F(-1))
    assert close[0] == [F(1), F(0), F(2)]
    close = rowswap(close, 1, 2)
    assert close[1] == [F(0), F(1), F(1)] and close[2] == [F(0), F(0), F(1)]
    close = rowop(close, 0, 2, F(-2))
    assert close[0] == [F(1), F(0), F(0)]
    close = rowop(close, 1, 2, F(-1))
    assert close[1] == [F(0), F(1), F(0)]
    assert close == [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]]
    assert rref([[1, 1, 3], [2, 2, 7], [1, -1, 1]]) == close

    # --- Klasifikasi enam persamaan sumber (11112026.pdf hlm. 20) ---
    # Jawaban sumber: linear adalah (a), (d), (e).
    x1, x2, x3, a, b, c, k = symbols("x1 x2 x3 a b c k")
    klasifikasi = {
        "a": is_linear(x1 + 5 * x2 - sqrt(2) * x3 - 2, (x1, x2, x3)),
        "b": is_linear(x1**2 + x2 - 8 * x3 - 5, (x1, x2, x3)),
        "c": is_linear(a + 2 * b + a * c - 7, (a, b, c)),
        "d": is_linear(a + b + c - sin(k), (a, b, c)),
        "e": is_linear(k * x1 - (1 / k) * x2 - 8, (x1, x2)),
        "f": is_linear(x1**k + 2 * x2 - x3 - 6, (x1, x2, x3)),
    }
    assert klasifikasi == {
        "a": True, "b": False, "c": False,
        "d": True, "e": True, "f": False,
    }, klasifikasi
    # Kontras penentu soal 001: sin x dan 1/x bukan linear (peubah di
    # dalam fungsi / di penyebut), sedangkan sin k dan 1/k linear
    # (k konstanta); x + sqrt(2) y linear (koefisien boleh irasional).
    x, y = symbols("x y")
    assert not is_linear(sin(x) + y - 2, (x, y))
    assert not is_linear(1 / x + y - 2, (x, y))
    assert is_linear(x + sqrt(2) * y - 3, (x, y))

    # --- Contoh OBE slide P4 (x=1, y=2, z=3): rantai lengkap ---
    # x + y + 2z = 9; 2x + 4y - 3z = 1; 3x + 6y - 5z = 0.
    obe = [[F(1), F(1), F(2), F(9)], [F(2), F(4), F(-3), F(1)], [F(3), F(6), F(-5), F(0)]]
    obe = rowop(obe, 1, 0, F(-2))
    assert obe[1] == [F(0), F(2), F(-7), F(-17)]
    obe = rowop(obe, 2, 0, F(-3))
    assert obe[2] == [F(0), F(3), F(-11), F(-27)]
    obe = rowscale(obe, 1, F(1, 2))
    assert obe[1] == [F(0), F(1), F(-7, 2), F(-17, 2)]
    obe = rowop(obe, 2, 1, F(-3))
    assert obe[2] == [F(0), F(0), F(-1, 2), F(-3, 2)]
    obe = rowscale(obe, 2, F(-2))
    assert obe[2] == [F(0), F(0), F(1), F(3)]
    obe = rowop(obe, 0, 1, F(-1))
    assert obe[0] == [F(1), F(0), F(11, 2), F(35, 2)]
    obe = rowop(obe, 0, 2, F(-11, 2))
    assert obe[0] == [F(1), F(0), F(0), F(1)]
    obe = rowop(obe, 1, 2, F(7, 2))
    assert obe[1] == [F(0), F(1), F(0), F(2)]
    assert obe == [[F(1), F(0), F(0), F(1)], [F(0), F(1), F(0), F(2)], [F(0), F(0), F(1), F(3)]]
    assert solve_unique([[1, 1, 2, 9], [2, 4, -3, 1], [3, 6, -5, 0]]) == (F(1), F(2), F(3))

    # --- Contoh Gauss-Jordan slide P4 (enam peubah): rantai lengkap ---
    gj = [[F(1), F(3), F(-2), F(0), F(2), F(0), F(0)],
          [F(2), F(6), F(-5), F(-2), F(4), F(-3), F(-1)],
          [F(0), F(0), F(5), F(10), F(0), F(15), F(5)],
          [F(2), F(6), F(0), F(8), F(4), F(18), F(6)]]
    gj = rowop(gj, 1, 0, F(-2))
    assert gj[1] == [F(0), F(0), F(-1), F(-2), F(0), F(-3), F(-1)]
    gj = rowop(gj, 3, 0, F(-2))
    assert gj[3] == [F(0), F(0), F(4), F(8), F(0), F(18), F(6)]
    gj = rowscale(gj, 1, F(-1))
    assert gj[1] == [F(0), F(0), F(1), F(2), F(0), F(3), F(1)]
    gj = rowop(gj, 2, 1, F(-5))
    assert gj[2] == [F(0)] * 7
    gj = rowop(gj, 3, 1, F(-4))
    assert gj[3] == [F(0), F(0), F(0), F(0), F(0), F(6), F(2)]
    gj = rowscale(gj, 3, F(1, 6))
    assert gj[3] == [F(0), F(0), F(0), F(0), F(0), F(1), F(1, 3)]
    gj = rowop(gj, 1, 3, F(-3))
    assert gj[1] == [F(0), F(0), F(1), F(2), F(0), F(0), F(0)]
    gj = rowop(gj, 0, 1, F(2))
    assert gj[0] == [F(1), F(3), F(0), F(4), F(2), F(0), F(0)]
    gj = rowswap(gj, 2, 3)
    assert gj == [[F(1), F(3), F(0), F(4), F(2), F(0), F(0)],
                  [F(0), F(0), F(1), F(2), F(0), F(0), F(0)],
                  [F(0), F(0), F(0), F(0), F(0), F(1), F(1, 3)],
                  [F(0), F(0), F(0), F(0), F(0), F(0), F(0)]]
    # Keluarga parametrik slide: x1=-3r-4s-2t, x2=r, x3=-2s, x4=s, x5=t, x6=1/3.
    r, s, t = symbols("r s t")
    fam = (-3 * r - 4 * s - 2 * t, r, -2 * s, s, t, F(1, 3))
    for row in [[1, 3, -2, 0, 2, 0, 0], [2, 6, -5, -2, 4, -3, -1],
                [0, 0, 5, 10, 0, 15, 5], [2, 6, 0, 8, 4, 18, 6]]:
        assert sum(row[j] * fam[j] for j in range(6)) == row[6]

    # --- Contoh SPL homogen slide P4: rantai lengkap + keluarga parametrik ---
    hg = [[F(2), F(2), F(-1), F(0), F(1), F(0)],
          [F(-1), F(-1), F(2), F(-3), F(1), F(0)],
          [F(1), F(1), F(-2), F(0), F(-1), F(0)],
          [F(0), F(0), F(1), F(1), F(1), F(0)]]
    hg = rowswap(hg, 0, 2)
    assert hg[0] == [F(1), F(1), F(-2), F(0), F(-1), F(0)]
    hg = rowop(hg, 1, 0, F(1))
    assert hg[1] == [F(0), F(0), F(0), F(-3), F(0), F(0)]
    hg = rowop(hg, 2, 0, F(-2))
    assert hg[2] == [F(0), F(0), F(3), F(0), F(3), F(0)]
    hg = rowscale(hg, 1, F(-1, 3))
    assert hg[1] == [F(0), F(0), F(0), F(1), F(0), F(0)]
    hg = rowop(hg, 3, 1, F(-1))
    assert hg[3] == [F(0), F(0), F(1), F(0), F(1), F(0)]
    hg = rowscale(hg, 2, F(1, 3))
    assert hg[2] == [F(0), F(0), F(1), F(0), F(1), F(0)]
    hg = rowop(hg, 3, 2, F(-1))
    assert hg[3] == [F(0)] * 6
    hg = rowop(hg, 0, 2, F(2))
    assert hg[0] == [F(1), F(1), F(0), F(0), F(1), F(0)]
    hg = rowswap(hg, 1, 2)
    assert hg == [[F(1), F(1), F(0), F(0), F(1), F(0)],
                  [F(0), F(0), F(1), F(0), F(1), F(0)],
                  [F(0), F(0), F(0), F(1), F(0), F(0)],
                  [F(0), F(0), F(0), F(0), F(0), F(0)]]
    assert rref([[2, 2, -1, 0, 1, 0], [-1, -1, 2, -3, 1, 0],
                 [1, 1, -2, 0, -1, 0], [0, 0, 1, 1, 1, 0]]) == hg
    # Keluarga slide: x1=-s-t, x2=s, x3=-t, x4=0, x5=t (trivial bila s=t=0).
    fam_h = (-s - t, s, -t, F(0), t)
    for row in [[2, 2, -1, 0, 1], [-1, -1, 2, -3, 1],
                [1, 1, -2, 0, -1], [0, 0, 1, 1, 1]]:
        assert sum(row[j] * fam_h[j] for j in range(5)) == 0

    # --- Lima matriks penguji EB/EBT slide P4 ---
    e1 = [[1, 3, 5, 6], [0, 1, 2, 1]]
    e2 = [[1, 0, 0, 5], [0, 1, 0, -1], [0, 0, 1, 3]]
    e3 = [[1, 0, 0, 7], [0, 0, 1, 2], [0, 1, 0, 4]]
    e4 = [[1, 4, 0, 2, 0], [1, 0, 2, 2, 0], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]]
    e5 = [[1, 0, 0, 3], [0, 1, 0, 2], [0, 0, 0, 1]]
    assert is_eb(e1) and not is_ebt(e1)
    assert is_eb(e2) and is_ebt(e2)
    assert not is_eb(e3) and not is_ebt(e3)
    assert not is_eb(e4) and not is_ebt(e4)
    # Matriks kelima: slide melabelinya EBT, tetapi kolom ke-4 memuat
    # 1 utama baris ketiga dengan entri 3 dan 2 di atasnya, sehingga
    # menurut syarat (iv) ia hanya EB. Baris terakhir 0 = 1 tetap
    # membuatnya tidak punya pemecahan.
    assert is_eb(e5) and not is_ebt(e5)

    # --- Soal hitungan subbab ini ---
    # al-03-01-002: nilai x dari Contoh 1.
    # al-03-01-004: entri (2,2) setelah b2 <- b2 - 2b1 pada
    #   [[1, 2, 3], [2, 5, 7]]: 5 - 2*2 = 1.
    # al-03-01-005: nilai z dari Contoh 2.
    # al-03-01-007: banyak peubah bebas pada Contoh 3 (3 peubah - 2 pivot).
    assert 5 - 2 * 2 == 1
    assert len(ex3[0]) - 1 - 2 == 1

    # --- Soal 006: keempat opsi dihitung ulang via EBT ---
    # A: x+y=3, 2x+2y=6 -> baris nol, tak hingga banyak pemecahan.
    # B: x+y=3, 2x+2y=7 -> baris [0,0,1], tidak punya pemecahan.
    # C: x+y=3, x-y=1 -> pemecahan tunggal (2,1).
    # D: x+y=5, x-y=1 -> pemecahan tunggal (3,2).
    assert rref([[1, 1, 3], [2, 2, 6]]) == [[F(1), F(1), F(3)], [F(0), F(0), F(0)]]
    assert rref([[1, 1, 3], [2, 2, 7]]) == [[F(1), F(1), F(0)], [F(0), F(0), F(1)]]
    assert solve_unique([[1, 1, 3], [1, -1, 1]]) == (F(2), F(1))
    assert solve_unique([[1, 1, 5], [1, -1, 1]]) == (F(3), F(2))

    # --- Cek bank soal bila sudah ada ---
    # Kunci jawaban dihitung ulang dari matematika di atas:
    # 001 A (pernyataan (d) sumber linear; (f), 1/x, dan akar-2 salah),
    # 002 C (x = 2 dari Contoh 1), 003 B (syarat (iv) milik EBT),
    # 004 B (entri = 1), 005 D (z = 3 dari Contoh 2),
    # 006 B (hanya opsi B yang tak punya pemecahan),
    # 007 B (1 peubah bebas), 008 C (ketiga jenis pemecahan terjadi).
    expected = {
        "al-03-01-001": "A",
        "al-03-01-002": "C",
        "al-03-01-003": "B",
        "al-03-01-004": "B",
        "al-03-01-005": "D",
        "al-03-01-006": "B",
        "al-03-01-007": "B",
        "al-03-01-008": "C",
    }
    # Opsi numerik yang benar, dihitung ulang (untuk PG numerik, huruf
    # jawaban harus menunjuk ke opsi yang nilainya sama dengan hitungan).
    numeric = {
        "al-03-01-002": fmt(sol1[0]),
        "al-03-01-004": "1",
        "al-03-01-005": fmt(sol2[2]),
        "al-03-01-007": "1",
    }
    assert klasifikasi["d"] and not klasifikasi["f"]
    assert not is_linear(1 / x + y - 2, (x, y))
    assert is_linear(x + sqrt(2) * y - 3, (x, y))
    assert is_ebt(e2) and not is_ebt(e1)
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
                letter = soal["jawaban"]
                shown = str(soal["pilihan"][ord(letter) - 65]).strip().strip("$")
                assert F(shown) == F(numeric[sid]), (
                    f"opsi {letter} soal {sid} bernilai {shown}, "
                    f"bukan {numeric[sid]}"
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
        "ex-al-03-01-001": ",".join(fmt(v) for v in sol1),
        "ex-al-03-01-002": ",".join(fmt(v) for v in sol2),
        "ex-al-03-01-003": "2t-1,5-3t,t",
        "al-03-01-002": fmt(sol1[0]),
        "al-03-01-004": "1",
        "al-03-01-005": fmt(sol2[2]),
        "al-03-01-007": "1",
    }))


if __name__ == "__main__":
    main()
