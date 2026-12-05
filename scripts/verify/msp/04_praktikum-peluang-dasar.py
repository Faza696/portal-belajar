"""Verifikasi subbab MSP 4.5: praktikum peluang dasar.

Sumber: Praktikum 2_Chapter 4_MSP.xlsx lembar 1 (ekstrak lembar-01.md;
biner XLSX asli hilang — Risk R-5). Angka empiris dihitung ulang dari
cache hasil simulasi 100 percobaan yang tersimpan di ekstrak, bukan
dari menjalankan ulang RAND/RANDBETWEEN Excel yang volatil.
"""
import json
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path


def f4(fr):
    return f"{float(fr):.4f}"


def cache_counts():
    src = (
        Path(__file__).resolve().parents[3]
        / "research/msp/sumber/Praktikum 2_Chapter 4_MSP.xlsx/lembar-01.md"
    )
    text = src.read_text(encoding="utf-8")
    cats = re.findall(
        r"\[cache: '(Laki-laki & Statistik|Laki-laki & Non-Statistik|"
        r"Perempuan & Statistik|Perempuan & Non-Statistik)'\]",
        text,
    )
    pairs = re.findall(
        r"F\d+ = =IF\(E\d+<\$B\$150,\"S\",\"U\"\) \[cache: '([SU])'\]\n"
        r"G\d+ = =RAND\(\) \[cache: [^\]]+\]\n"
        r"H\d+ = =IF\(G\d+<IF\(F\d+=\"S\",\$B\$152,\$B\$153\),\"Ya\",\"Tidak\"\) "
        r"\[cache: '(Ya|Tidak)'\]",
        text,
    )
    assert len(cats) == 100, len(cats)
    assert len(pairs) == 100, len(pairs)
    return Counter(cats), Counter(pairs)


def verify():
    cats, pairs = cache_counts()
    # Teoritis (tabel 439 mahasiswa & kartu, baris 108-175 ekstrak)
    p_face = Fraction(12, 52)
    p_l_or_s = Fraction(84 + 145 + 76, 439)
    p_s_given_l = Fraction(84, 229)
    # Empiris Simulasi A (100 percobaan cache)
    emp_l_or_s = Fraction(
        cats["Laki-laki & Statistik"]
        + cats["Laki-laki & Non-Statistik"]
        + cats["Perempuan & Statistik"],
        100,
    )
    emp_ls = Fraction(cats["Laki-laki & Statistik"], 100)
    emp_s_given_l = Fraction(
        cats["Laki-laki & Statistik"],
        cats["Laki-laki & Statistik"] + cats["Laki-laki & Non-Statistik"],
    )
    # Bayes sumur minyak: prior P(S)=0,4; P(D|S)=0,6; P(D|U)=0,2
    p_d = Fraction(4, 10) * Fraction(6, 10) + Fraction(6, 10) * Fraction(2, 10)
    p_s_given_d = Fraction(4, 10) * Fraction(6, 10) / p_d
    emp_s = Fraction(pairs[("S", "Ya")] + pairs[("S", "Tidak")], 100)
    emp_d = Fraction(pairs[("S", "Ya")] + pairs[("U", "Ya")], 100)
    emp_s_given_d = Fraction(pairs[("S", "Ya")], pairs[("S", "Ya")] + pairs[("U", "Ya")])
    return {
        "ex-msp-04-05-001": f4(p_face),
        "ex-msp-04-05-002": f"{f4(p_l_or_s)}, {float(emp_l_or_s):g}, {f4(emp_l_or_s - p_l_or_s)}",
        "ex-msp-04-05-003": (
            f"{float(p_d):g}, {f4(p_s_given_d)}, {float(emp_s):g}, "
            f"{float(emp_d):g}, {f4(emp_s_given_d)}"
        ),
        "ex-msp-04-05-006": (
            f"{f4(emp_s_given_l)}, {f4(p_s_given_l)}, {f4(emp_s_given_l - p_s_given_l)}"
        ),
        "msp-04-05-003": f"{float(emp_ls):g}",
        "msp-04-05-004": f4(p_s_given_d),
        "msp-04-05-005": f4(emp_s_given_d),
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)
    cats, pairs = cache_counts()
    labels = [
        "Laki-laki &\nStatistik",
        "Laki-laki &\nNon-Statistik",
        "Perempuan &\nStatistik",
        "Perempuan &\nNon-Statistik",
    ]
    keys = [
        "Laki-laki & Statistik",
        "Laki-laki & Non-Statistik",
        "Perempuan & Statistik",
        "Perempuan & Non-Statistik",
    ]
    emp = [cats[k] / 100 for k in keys]
    teo = [84 / 439, 145 / 439, 76 / 439, 134 / 439]
    fig, ax = plt.subplots(figsize=(8, 4.2), layout="constrained")
    x = range(4)
    ax.bar([i - 0.2 for i in x], emp, width=0.4, label="Empiris (100 percobaan cache)", color="#2563eb")
    ax.bar([i + 0.2 for i in x], teo, width=0.4, label="Teoritis (tabel 439)", color="#f59e0b")
    for i, (e, t) in enumerate(zip(emp, teo)):
        ax.text(i - 0.2, e + 0.008, f"{e:.2f}", ha="center", fontsize=9)
        ax.text(i + 0.2, t + 0.008, f"{t:.4f}", ha="center", fontsize=9)
    ax.set_xticks(list(x), labels)
    ax.set_ylabel("Peluang")
    ax.set_ylim(0, 0.42)
    ax.set_title("Praktikum Simulasi A: empiris 100 percobaan vs teoritis")
    ax.legend()
    fig.savefig(out / "praktikum-empiris-teoritis.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
