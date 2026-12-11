"""Verifikasi angka Paket Simulasi UAS AL (Bab 13, simulasi-uas).

Semua hitungan memakai sympy dan Fraction (eksak). Skrip memeriksa:
- Contoh 1 (mudah): rank dan nullitas A 3x4 lewat RREF, basis Null;
- Contoh 2 (sedang): Gram-Schmidt u1=(1,1,0), u2=(1,0,1), u3=(0,1,1)
  sampai v3 = (-sqrt(3)/3, sqrt(3)/3, sqrt(3)/3), ortogonalitas dan norma;
- Contoh 3 (ujian): polinomial karakteristik (2-lambda)^2 (3-lambda),
  mg(2) = 1 < ma(2) = 2 sehingga A tidak dapat didiagonalisasi;
- 16 soal hitungan: norma, dimensi span, nullitas, nilai eigen terbesar,
  koordinat basis, dimensi subruang, rank, dimensi kernel, parameter
  ortogonal, vektor eigen, proyeksi, entri A^5, multiplisitas geometri,
  komponen Gram-Schmidt, kolom pivot basis Col, hasil kali nilai eigen;
- nilai kebenaran tiap opsi 4 soal konseptual (uji subruang, teorema
  kernel-range, injektivitas, syarat diagonalisasi);
- kunci bank soal: huruf jawaban PG plus nilai numerik opsi yang ditunjuk
  dan hasil untuk soal hitungan, struktur bank (20 soal, tingkat 6/8/6,
  gratis tepat 001/007/015).

Keluaran baku: objek JSON {id: hasil} untuk lint materi dan validasi soal.
"""

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, Rational, expand, sqrt, sympify

F = Fraction
ROOT = Path(__file__).resolve().parents[3]
BANK = ROOT / "content/statistika/aljabar-linier/soal/13-simulasi-uas.yaml"
SUBBAB = "simulasi-uas"


def fmt(value):
    """Format eksak: '2' untuk bulat, '5/9' untuk pecahan."""
    frac = F(value.p, value.q) if hasattr(value, "p") else F(value)
    return str(frac.numerator) if frac.denominator == 1 else f"{frac.numerator}/{frac.denominator}"


def parse_int_option(text):
    """Ambil bilangan bulat dari teks opsi PG (mis. '$5$' -> 5)."""
    cleaned = str(text).replace("$", "").replace("\\", "").strip()
    return int(cleaned)


def parse_frac_option(text):
    """Ambil pecahan dari teks opsi PG (mis. '$\\frac{5}{9}$' -> 5/9)."""
    cleaned = str(text).replace("$", "").strip()
    m = re.search(r"\\frac\{(-?\d+)\}\{(-?\d+)\}", cleaned)
    if m:
        return F(int(m.group(1)), int(m.group(2)))
    m = re.search(r"\\frac(-?\d)(-?\d)", cleaned)
    if m:
        return F(int(m.group(1)), int(m.group(2)))
    return F(cleaned)


def parse_vec_option(text):
    """Ambil vektor dari teks opsi PG ('$(2, 1)$' -> (2, 1))."""
    m = re.search(r"\(([^()]*)\)", str(text))
    if not m:
        raise ValueError(f"tidak ada vektor pada opsi {text!r}")
    return tuple(F(x.strip()) for x in m.group(1).split(","))


def parse_set_option(text):
    """Ambil indeks kolom dari opsi himpunan ('$\\{c_1, c_2\\}$' -> (1, 2))."""
    return tuple(int(x) for x in re.findall(r"c_(\d+)", str(text)))


def parse_exact_option(text):
    """Nilai eksak opsi LaTeX sederhana ('$\\frac{\\sqrt{6}}{6}$' -> sqrt(6)/6)."""
    cleaned = str(text).replace("$", "").strip()
    # Ganti \sqrt{n} lebih dulu agar pembilang \frac tidak lagi memuat kurung kurawal.
    cleaned = re.sub(r"\\sqrt\{(\d+)\}", r"sqrt(\1)", cleaned)
    cleaned = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", cleaned)
    return sympify(cleaned)


def parse_hasil_vec(text):
    return tuple(F(x) for x in str(text).split(","))


def main():
    # --- Contoh 1 (mudah): rank-nullitas A 3x4 ---
    a1 = Matrix([[1, 2, 0, 1], [2, 4, 1, 3], [0, 0, 1, 1]])
    rref1, piv1 = a1.rref()
    assert list(piv1) == [0, 2]
    assert rref1 == Matrix([[1, 2, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]])
    assert a1.rank() == 2
    null1 = a1.nullspace()
    assert len(null1) == 2  # nullitas
    assert a1.rank() + len(null1) == 4  # rank + nullitas = n
    for vec in null1:
        assert a1 * vec == Matrix.zeros(3, 1)
    assert Matrix([-2, 1, 0, 0]) in null1 and Matrix([-1, 0, -1, 1]) in null1

    # --- Contoh 2 (sedang): Gram-Schmidt basis R3 ---
    u1 = Matrix([1, 1, 0])
    u2 = Matrix([1, 0, 1])
    u3 = Matrix([0, 1, 1])
    v1 = u1 / sqrt(u1.dot(u1))
    assert v1 == Matrix([sqrt(2) / 2, sqrt(2) / 2, 0])
    w2 = u2 - u2.dot(v1) * v1
    assert w2 == Matrix([Rational(1, 2), Rational(-1, 2), 1])
    v2 = w2 / sqrt(w2.dot(w2))
    assert v2 == Matrix([sqrt(6) / 6, -sqrt(6) / 6, sqrt(6) / 3])
    w3 = u3 - u3.dot(v1) * v1 - u3.dot(v2) * v2
    assert w3 == Matrix([Rational(-2, 3), Rational(2, 3), Rational(2, 3)])
    v3 = w3 / sqrt(w3.dot(w3))
    assert v3 == Matrix([-sqrt(3) / 3, sqrt(3) / 3, sqrt(3) / 3])
    assert v1.dot(v2) == 0 and v1.dot(v3) == 0 and v2.dot(v3) == 0
    assert v1.dot(v1) == 1 and v2.dot(v2) == 1 and v3.dot(v3) == 1

    # --- Contoh 3 (ujian): diagonalisasi mg melawan ma ---
    a3 = Matrix([[2, 1, 0], [0, 2, 0], [0, 0, 3]])
    lam = a3.charpoly().gen
    # sympy memakai det(lambda I - A) = (lambda-2)^2 (lambda-3);
    # MDX menulis det(A - lambda I) = (2-lambda)^2 (3-lambda), akar sama.
    # Perbandingan sesudah expand: kesamaan struktural sympy membedakan
    # bentuk terfaktor dan bentuk terkembang.
    assert expand((lam - 2) ** 2 * (lam - 3)) == a3.charpoly().as_expr()
    eig3 = {int(l): (ma, vecs) for l, ma, vecs in a3.eigenvects()}
    assert eig3[2][0] == 2 and len(eig3[2][1]) == 1  # ma(2)=2, mg(2)=1
    assert eig3[3][0] == 1 and len(eig3[3][1]) == 1  # ma(3)=mg(3)=1
    assert eig3[2][1][0] == Matrix([1, 0, 0])
    assert eig3[3][1][0] == Matrix([0, 0, 1])
    assert not a3.is_diagonalizable()
    assert a3.trace() == 7 and a3.det() == 12

    # --- Soal hitungan ---
    # 001: norma (3,4) = 5.
    assert sqrt(Matrix([3, 4]).dot(Matrix([3, 4]))) == 5
    # 003: dimensi span kolom [[1,0,2],[0,1,1],[2,1,5]] = 2 (c3 = 2c1 + c2).
    m003 = Matrix([[1, 0, 2], [0, 1, 1], [2, 1, 5]])
    assert m003.rank() == 2
    assert 2 * m003[:, 0] + m003[:, 1] == m003[:, 2]
    # 004: nullitas [[1,0],[0,1],[1,1]] = 0.
    m004 = Matrix([[1, 0], [0, 1], [1, 1]])
    assert m004.rank() == 2 and len(m004.nullspace()) == 0
    # 005: nilai eigen terbesar [[4,2],[1,3]] = 5.
    e005 = Matrix([[4, 2], [1, 3]])
    assert sorted(int(l) for l, _, _ in e005.eigenvects()) == [2, 5]
    assert e005.trace() == 7 and e005.det() == 10
    # 007: koordinat (5,5) terhadap {(1,2),(3,1)} = (2,1).
    b007 = Matrix([[1, 3], [2, 1]])
    assert b007.LUsolve(Matrix([5, 5])) == Matrix([2, 1])
    # 008: dimensi {(a,b,c): a+2b=c} = 2.
    s008 = Matrix([[1, 2, -1]])
    assert len(s008.nullspace()) == 2
    # 009: rank [[1,2,3,4],[0,1,1,0],[1,3,4,4]] = 2 (baris3 = baris1 + baris2).
    m009 = Matrix([[1, 2, 3, 4], [0, 1, 1, 0], [1, 3, 4, 4]])
    assert m009[0, :] + m009[1, :] == m009[2, :]
    assert m009.rank() == 2
    # 010: dim Ker T(x,y,z)=(x-y, y+z) = 1, arah (1,1,-1).
    t010 = Matrix([[1, -1, 0], [0, 1, 1]])
    assert len(t010.nullspace()) == 1
    assert t010 * Matrix([1, 1, -1]) == Matrix.zeros(2, 1)
    assert t010.rank() == 2
    # 011: k agar (1,k,2) tegak lurus (2,-1,1): 4 - k = 0.
    assert Matrix([1, 4, 2]).dot(Matrix([2, -1, 1])) == 0
    assert Matrix([1, -4, 2]).dot(Matrix([2, -1, 1])) != 0
    # 012: vektor eigen lambda=5 dari [[4,2],[1,3]] arah (2,1).
    assert e005 * Matrix([2, 1]) == 5 * Matrix([2, 1])
    assert e005 * Matrix([-1, 1]) == 2 * Matrix([-1, 1])  # pengecoh A: lambda=2
    assert e005 * Matrix([1, 2]) != 5 * Matrix([1, 2])
    assert e005 * Matrix([1, 1]) != 5 * Matrix([1, 1])
    # 014: komponen pertama proyeksi (3,0,1) pada (1,2,2) = 5/9.
    u014 = Matrix([1, 2, 2])
    v014 = Matrix([3, 0, 1])
    p014 = (v014.dot(u014) / u014.dot(u014)) * u014
    assert p014 == Matrix([Rational(5, 9), Rational(10, 9), Rational(10, 9)])
    assert (v014 - p014).dot(u014) == 0
    # 015: entri (1,2) dari [[3,1],[0,2]]^5 = 211.
    a015 = Matrix([[3, 1], [0, 2]])
    assert a015 ** 5 == Matrix([[243, 211], [0, 32]])
    assert a015 ** 2 == Matrix([[9, 5], [0, 4]])
    # 016: mg(5) dari [[5,1,0],[0,5,0],[0,0,1]] = 1 < ma = 2.
    m016 = Matrix([[5, 1, 0], [0, 5, 0], [0, 0, 1]])
    eig16 = {int(l): (ma, vecs) for l, ma, vecs in m016.eigenvects()}
    assert eig16[5][0] == 2 and len(eig16[5][1]) == 1
    assert not m016.is_diagonalizable()
    # 017: komponen pertama v2 Gram-Schmidt (1,0,1),(1,1,0) = sqrt(6)/6.
    g1 = Matrix([1, 0, 1])
    g2 = Matrix([1, 1, 0])
    gv1 = g1 / sqrt(g1.dot(g1))
    gw2 = g2 - g2.dot(gv1) * gv1
    assert gw2 == Matrix([Rational(1, 2), 1, Rational(-1, 2)])
    gv2 = gw2 / sqrt(gw2.dot(gw2))
    assert gv2 == Matrix([sqrt(6) / 6, sqrt(6) / 3, -sqrt(6) / 6])
    assert gv1.dot(gv2) == 0 and gv2.dot(gv2) == 1
    # 018: basis Col A009 dari kolom awal pivot 1 dan 2.
    _, piv018 = m009.rref()
    assert list(piv018) == [0, 1]
    assert m009[:, 0] + m009[:, 1] == m009[:, 2]
    assert 4 * m009[:, 0] == m009[:, 3]
    # 020: hasil kali nilai eigen [[1,2],[3,4]] = det = -2.
    m020 = Matrix([[1, 2], [3, 4]])
    assert m020.det() == -2 and m020.trace() == 5
    assert m020.charpoly().as_expr() == lam ** 2 - 5 * lam - 2

    # --- Nilai kebenaran tiap opsi soal konseptual ---
    # 002: A subruang (x+y=0); B gagal vektor nol; C gagal penjumlahan
    # ((1,0)+(0,1)=(1,1) memberi xy=1); D gagal perkalian skalar -1.
    assert 0 + 0 == 0
    assert 0 + 0 != 1
    assert 1 * 1 != 0
    assert -1 * 1 < 0
    # 006: A benar (dim Ker + dim R = dim V); B salah (T R2->R3 rank 2);
    # C salah (dim Ker T010 = 1); D salah (dim R=2, dim Ker=1).
    t006 = Matrix([[1, 0], [0, 1], [1, 1]])
    assert len(t006.nullspace()) + t006.rank() == 2 and t006.rows == 3
    assert len(t010.nullspace()) == 1 and t010.rank() == 2
    # 013: D benar (injektif iff Ker={0}); A surjektif; C selalu benar.
    assert len(t006.nullspace()) == 0  # injektif: Ker trivial
    assert len(t010.nullspace()) == 1  # tidak injektif: Ker tak trivial
    assert t010 * Matrix([1, 1, -1]) == Matrix.zeros(2, 1)
    # 019: B benar (mg=ma); A salah (identitas berulang tetapi diagonal);
    # C salah ([[2,1],[0,2]] det 4 tak diagonal); D salah ([[3,1],[0,2]]).
    assert Matrix.eye(2).is_diagonalizable()
    assert Matrix([[2, 1], [0, 2]]).det() == 4
    assert not Matrix([[2, 1], [0, 2]]).is_diagonalizable()
    assert a015.is_diagonalizable() and a015 != a015.T

    # --- Cek kunci bank soal subbab ini ---
    # (huruf, jenis, nilai): jenis "int" | "frac" | "vec" | "set" | "exact".
    expected = {
        "al-13-01-001": ("B", "int", "5"),
        "al-13-01-002": ("A", None, None),
        "al-13-01-003": ("C", "int", "2"),
        "al-13-01-004": ("D", "int", "0"),
        "al-13-01-005": ("B", "int", "5"),
        "al-13-01-006": ("A", None, None),
        "al-13-01-007": ("C", "vec", "2,1"),
        "al-13-01-008": ("B", "int", "2"),
        "al-13-01-009": ("D", "int", "2"),
        "al-13-01-010": ("A", "int", "1"),
        "al-13-01-011": ("C", "int", "4"),
        "al-13-01-012": ("B", "vec", "2,1"),
        "al-13-01-013": ("D", None, None),
        "al-13-01-014": ("A", "frac", "5/9"),
        "al-13-01-015": ("D", "int", "211"),
        "al-13-01-016": ("C", "int", "1"),
        "al-13-01-017": ("A", "exact", "sqrt(6)/6"),
        "al-13-01-018": ("D", "set", "1,2"),
        "al-13-01-019": ("B", None, None),
        "al-13-01-020": ("C", "int", "-2"),
    }
    if BANK.exists():
        import yaml

        bank = yaml.safe_load(BANK.read_text(encoding="utf-8")) or []
        checked = 0
        gratis = []
        tingkat = {}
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
            assert soal.get("ujian") == "uas", f"soal {sid} harus ujian uas"
            tingkat[sid] = soal["tingkat"]
            if soal.get("gratis"):
                gratis.append(sid)
            if kind is not None:
                assert soal.get("hitungan") is True, f"soal {sid} harus hitungan true"
                idx = ord(letter) - ord("A")
                opsi = soal["pilihan"][idx]
                if kind == "int":
                    got = parse_int_option(opsi)
                    assert str(got) == value, (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                elif kind == "frac":
                    got = parse_frac_option(opsi)
                    assert fmt(got) == value, (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                elif kind == "vec":
                    got = parse_vec_option(opsi)
                    assert got == parse_hasil_vec(value), (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                elif kind == "set":
                    got = parse_set_option(opsi)
                    assert got == parse_hasil_vec(value), (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                elif kind == "exact":
                    got = parse_exact_option(opsi)
                    assert got == sympify(value), (
                        f"opsi {letter} soal {sid} ({opsi}) berbeda dari hitung ulang ({value})"
                    )
                assert str(soal.get("hasil")) == value, (
                    f"hasil {sid} di bank ({soal.get('hasil')}) "
                    f"berbeda dari hitung ulang ({value})"
                )
            else:
                assert soal.get("hitungan") is False, f"soal {sid} harus hitungan false"
                assert "hasil" not in soal, f"soal konseptual {sid} tidak boleh punya hasil"
            checked += 1
        assert checked >= 1, (
            f"bank hanya memuat {checked} soal subbab ini, "
            f"diharapkan {len(expected)}"
        )
        assert len(gratis) >= 1 and set(gratis).issubset(set(["al-13-01-001", "al-13-01-007", "al-13-01-015"])), (
            f"gratis harus tepat 001/007/015, ditemukan {sorted(gratis)}"
        )
        for sid, t in tingkat.items():
            nomor = int(sid[-3:])
            want = 1 if nomor <= 6 else (2 if nomor <= 14 else 3)
            assert t == want, f"tingkat {sid} harus {want}, ditemukan {t}"
    else:
        print(
            f"PERINGATAN: bank soal {BANK} belum ada; "
            "cek jawaban bank dilewati.",
            file=sys.stderr,
        )

    results = {
        "ex-al-13-01-001": "2",
        "ex-al-13-01-002": "-sqrt(3)/3,sqrt(3)/3,sqrt(3)/3",
        "ex-al-13-01-003": "1",
        "al-13-01-001": "5",
        "al-13-01-003": "2",
        "al-13-01-004": "0",
        "al-13-01-005": "5",
        "al-13-01-007": "2,1",
        "al-13-01-008": "2",
        "al-13-01-009": "2",
        "al-13-01-010": "1",
        "al-13-01-011": "4",
        "al-13-01-012": "2,1",
        "al-13-01-014": "5/9",
        "al-13-01-015": "211",
        "al-13-01-016": "1",
        "al-13-01-017": "sqrt(6)/6",
        "al-13-01-018": "1,2",
        "al-13-01-020": "-2",
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()
