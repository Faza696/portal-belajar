"""Verifikasi subbab MSP 3.5: eksplorasi grafis dan pencilan (Chapter 3 hlm. 51-55).

Semua angka contoh dan soal hitungan subbab ini dihitung ulang dari data sumber:
- Ringkasan lima angka (minimum, Q1, median, Q3, maksimum) hlm. 51.
- Box-and-whisker plot sebagai gambar ringkasan lima angka hlm. 52-53.
- Pencilan dan nilai ekstrem dengan pagar 1,5 x IQR dan 3 x IQR hlm. 54.
  Catatan: hlm. 54 mencetak batas atas sebagai "Q1 + 1,5 IQR" dan "Q1 + 3 IQR";
  batas atas yang benar berangkat dari Q3 (kuartil atas), seperti batas bawah
  berangkat dari Q1. Skrip ini memakai Q3 untuk batas atas.
- Hubungan boxplot dengan kemencengan (menceng kanan, menceng kiri, simetris) hlm. 55.

Kuartil memakai aturan posisi dosen (hlm. 13): posisi Q1 = (n+1)/4,
Q2 = (n+1)/2, Q3 = 3(n+1)/4; posisi bulat diambil nilainya, posisi berakhiran
setengah dirata-ratakan dua nilai pengapitnya, posisi lain dibulatkan ke
bilangan bulat terdekat.

Pakai --details untuk rincian langkah, --render-charts untuk menggambar ulang PNG.
"""
import json
from fractions import Fraction
from pathlib import Path

# Contoh dosen hlm. 25 (dipakai ulang dari subbab 3.3): ringkasan lima angka
# minimum 12, Q1 30, median 45, Q3 57, maksimum 70.
DOSEN_FIVE = {"min": 12, "q1": 30, "med": 45, "q3": 57, "max": 70}

# Adaptasi berlabel (sumber hlm. 51-55 tidak mencetak dataset mentah):
# 12 nilai dengan satu nilai jauh di kanan (95) untuk latihan pagar pencilan.
DATA_A = [12, 18, 22, 25, 28, 30, 33, 36, 40, 45, 52, 95]

# Adaptasi berlabel untuk membaca kemencengan (hlm. 55), masing-masing n = 11
# sehingga posisi kuartilnya bulat (3, 6, 9).
SIMETRIS = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110]
MENCENG_KANAN = [10, 15, 20, 25, 30, 35, 45, 60, 80, 110, 160]
MENCENG_KIRI = [40, 90, 120, 140, 155, 165, 175, 180, 185, 190, 200]

# Soal 003 (pengganti duplikat lama): median DATA_A, posisi (12+1)/2 = 6,5.
# Soal lama msp-03-05-003 (Q1 data 9 nilai) identik dengan msp-03-02-003,
# jadi diganti soal median yang tidak duplikat (Batch B-4).
# Latihan Bagian II (ex-msp-03-05-007): waktu pengiriman 12 pesanan QC.
PENGIRIMAN = [3, 4, 4, 5, 6, 6, 7, 8, 9, 10, 12, 30]
# Soal 004/005: ringkasan lima angka untuk pagar dalam/luar
SOAL_Q1B, SOAL_Q3B = 20, 50


def fmt(v):
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{float(v):g}"
    return f"{v:g}" if isinstance(v, float) else str(v)


def quantile_at_position(sorted_data, pos):
    """Ambil nilai pada posisi 1-based menurut Aturan 1/2/3 dosen (hlm. 13)."""
    pos = Fraction(pos)
    whole = pos.numerator // pos.denominator
    frac = pos - whole
    if frac == 0:  # Aturan 1: posisi bulat
        return Fraction(sorted_data[whole - 1])
    if frac == Fraction(1, 2):  # Aturan 2: berakhiran setengah
        return (Fraction(sorted_data[whole - 1]) + Fraction(sorted_data[whole])) / 2
    # Aturan 3: bulatkan ke bilangan bulat terdekat (setengah ke atas tidak terjadi di sini)
    nearest = whole + 1 if frac > Fraction(1, 2) else whole
    return Fraction(sorted_data[nearest - 1])


def five_number_summary(data):
    s = sorted(data)
    n = len(s)
    q1 = quantile_at_position(s, Fraction(n + 1, 4))
    med = quantile_at_position(s, Fraction(n + 1, 2))
    q3 = quantile_at_position(s, Fraction(3 * (n + 1), 4))
    return {"min": Fraction(s[0]), "q1": q1, "med": med, "q3": q3, "max": Fraction(s[-1])}


def fences(q1, q3):
    iqr = q3 - q1
    return {
        "iqr": iqr,
        "dalam_bawah": q1 - Fraction(3, 2) * iqr,
        "dalam_atas": q3 + Fraction(3, 2) * iqr,
        "luar_bawah": q1 - 3 * iqr,
        "luar_atas": q3 + 3 * iqr,
    }


def classify(x, f):
    x = Fraction(x)
    if x < f["luar_bawah"] or x > f["luar_atas"]:
        return "ekstrem"
    if x < f["dalam_bawah"] or x > f["dalam_atas"]:
        return "pencilan"
    return "biasa"


def verify(details=False):
    # Contoh 1 (mudah): ringkasan lima angka dosen hlm. 25 -> IQR
    iqr_dosen = DOSEN_FIVE["q3"] - DOSEN_FIVE["q1"]
    assert iqr_dosen == 27

    # Contoh 2 (sedang): lima angka DATA_A dengan aturan posisi (n+1)
    five_a = five_number_summary(DATA_A)
    assert five_a == {"min": 12, "q1": 22, "med": Fraction(63, 2), "q3": 45, "max": 95}

    # Contoh 3 (sedang): pagar dalam/luar DATA_A dan klasifikasi nilai 95
    f_a = fences(five_a["q1"], five_a["q3"])
    assert f_a["iqr"] == 23
    assert f_a["dalam_bawah"] == Fraction(-25, 2) and f_a["dalam_atas"] == Fraction(159, 2)
    assert f_a["luar_bawah"] == -47 and f_a["luar_atas"] == 114
    assert classify(95, f_a) == "pencilan"  # 79,5 < 95 < 114
    assert classify(52, f_a) == "biasa"
    whisker_atas_a = max(x for x in DATA_A if classify(x, f_a) == "biasa")
    assert whisker_atas_a == 52

    # Contoh 4 (ujian): tiga bentuk sebaran hlm. 55
    five_sim = five_number_summary(SIMETRIS)
    five_kanan = five_number_summary(MENCENG_KANAN)
    five_kiri = five_number_summary(MENCENG_KIRI)
    assert five_sim == {"min": 10, "q1": 30, "med": 60, "q3": 90, "max": 110}
    assert five_kanan == {"min": 10, "q1": 20, "med": 35, "q3": 80, "max": 160}
    assert five_kiri == {"min": 40, "q1": 120, "med": 165, "q3": 185, "max": 200}
    # Simetris: median tepat di tengah kotak (jarak ke Q1 = jarak ke Q3)
    assert five_sim["med"] - five_sim["q1"] == five_sim["q3"] - five_sim["med"] == 30
    # Menceng kanan: median lebih dekat Q1; menceng kiri: median lebih dekat Q3
    assert five_kanan["med"] - five_kanan["q1"] == 15 and five_kanan["q3"] - five_kanan["med"] == 45
    assert five_kiri["med"] - five_kiri["q1"] == 45 and five_kiri["q3"] - five_kiri["med"] == 20
    # Nilai 160 pada data menceng kanan bukan pencilan (pagar atas dalam = 170)
    f_kanan = fences(five_kanan["q1"], five_kanan["q3"])
    assert f_kanan["iqr"] == 60 and f_kanan["dalam_atas"] == 170
    assert classify(160, f_kanan) == "biasa"
    # Cek silang mean melawan median pada Contoh 4 (disebut di MDX)
    assert Fraction(sum(SIMETRIS), len(SIMETRIS)) == 60
    assert f"{float(Fraction(sum(MENCENG_KANAN), len(MENCENG_KANAN))):.2f}" == "53.64"
    assert f"{float(Fraction(sum(MENCENG_KIRI), len(MENCENG_KIRI))):.2f}" == "149.09"

    # Soal 003 (pengganti duplikat): median DATA_A, posisi (12+1)/2 = 6,5
    median_soal = quantile_at_position(sorted(DATA_A), Fraction(len(DATA_A) + 1, 2))
    assert median_soal == Fraction(63, 2)  # (30 + 33) / 2 = 31,5

    # Latihan Bagian II: lima angka + pagar data pengiriman QC
    five_kirim = five_number_summary(PENGIRIMAN)
    assert five_kirim == {"min": 3, "q1": 4, "med": Fraction(13, 2), "q3": 10, "max": 30}
    f_kirim = fences(five_kirim["q1"], five_kirim["q3"])
    assert f_kirim["iqr"] == 6
    assert f_kirim["dalam_atas"] == 19 and f_kirim["luar_atas"] == 28
    assert classify(30, f_kirim) == "ekstrem"  # 30 > 28
    assert max(x for x in PENGIRIMAN if classify(x, f_kirim) == "biasa") == 12

    # Soal 004: pagar atas dalam untuk Q1 = 20, Q3 = 50 -> IQR 30, pagar 95
    f_soal = fences(Fraction(SOAL_Q1B), Fraction(SOAL_Q3B))
    assert f_soal["iqr"] == 30 and f_soal["dalam_atas"] == 95
    # Soal 005: pagar bawah luar untuk Q1 = 20, Q3 = 50 -> 20 - 3*30 = -70
    assert f_soal["luar_bawah"] == -70

    results = {
        # Contoh 1 (mudah): IQR contoh dosen hlm. 25 (57 - 30)
        "ex-msp-03-05-001": f"{iqr_dosen}",
        # Contoh 2 (sedang): ringkasan lima angka DATA_A (min, Q1, median, Q3, maks)
        "ex-msp-03-05-002": ", ".join(fmt(five_a[k]) for k in ("min", "q1", "med", "q3", "max")),
        # Contoh 3 (sedang): IQR, pagar dalam bawah/atas, pagar luar bawah/atas DATA_A
        "ex-msp-03-05-003": ", ".join(
            fmt(f_a[k]) for k in ("iqr", "dalam_bawah", "dalam_atas", "luar_bawah", "luar_atas")
        ),
        # Contoh 4 (ujian): lima angka data menceng kanan + pagar atas dalamnya
        "ex-msp-03-05-004": ", ".join(fmt(five_kanan[k]) for k in ("min", "q1", "med", "q3", "max"))
        + f", {fmt(f_kanan['dalam_atas'])}",
        # Latihan Bagian II: Q1, median, Q3, IQR, pagar dalam atas, pagar luar atas
        "ex-msp-03-05-007": ", ".join(
            [fmt(five_kirim[k]) for k in ("q1", "med", "q3")]
            + [fmt(f_kirim[k]) for k in ("iqr", "dalam_atas", "luar_atas")]
        ),
        # Soal hitungan
        "msp-03-05-003": fmt(median_soal),
        "msp-03-05-004": fmt(f_soal["dalam_atas"]),
        "msp-03-05-005": fmt(f_soal["luar_bawah"]),
    }
    if details:
        print(f"contoh dosen hlm. 25: {DOSEN_FIVE}, IQR = {iqr_dosen}")
        print(f"DATA_A terurut = {sorted(DATA_A)}, n = {len(DATA_A)}")
        print(f"posisi Q1 = {Fraction(len(DATA_A) + 1, 4)}, median = {Fraction(len(DATA_A) + 1, 2)}, Q3 = {Fraction(3 * (len(DATA_A) + 1), 4)}")
        print(f"lima angka DATA_A = {{{', '.join(f'{k}: {fmt(v)}' for k, v in five_a.items())}}}")
        print(f"pagar DATA_A = {{{', '.join(f'{k}: {fmt(v)}' for k, v in f_a.items())}}}")
        print(f"klasifikasi 95 = {classify(95, f_a)}, ujung whisker atas = {whisker_atas_a}")
        print(f"simetris = {{{', '.join(f'{k}: {fmt(v)}' for k, v in five_sim.items())}}}")
        print(f"menceng kanan = {{{', '.join(f'{k}: {fmt(v)}' for k, v in five_kanan.items())}}}, pagar atas dalam = {fmt(f_kanan['dalam_atas'])}")
        print(f"menceng kiri = {{{', '.join(f'{k}: {fmt(v)}' for k, v in five_kiri.items())}}}")
        print(f"soal 003 median DATA_A = {fmt(median_soal)}; soal 004 pagar atas dalam = {fmt(f_soal['dalam_atas'])}; soal 005 pagar bawah luar = {fmt(f_soal['luar_bawah'])}")
        print(f"pengiriman QC: lima angka = {{{', '.join(f'{k}: {fmt(v)}' for k, v in five_kirim.items())}}}, pagar = {{{', '.join(f'{k}: {fmt(v)}' for k, v in f_kirim.items())}}}, klasifikasi 30 = {classify(30, f_kirim)}")
    return results


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # 1. Boxplot DATA_A dengan pagar dalam/luar dan pencilan 95
    five_a = five_number_summary(DATA_A)
    f_a = fences(five_a["q1"], five_a["q3"])
    stats_a = {
        "label": "Data contoh (adaptasi)",
        "whislo": float(five_a["min"]),
        "q1": float(five_a["q1"]),
        "med": float(five_a["med"]),
        "q3": float(five_a["q3"]),
        "whishi": 52.0,
        "fliers": [95.0],
    }
    fig, ax = plt.subplots(figsize=(9, 3.4), layout="constrained")
    ax.bxp([stats_a], vert=False, patch_artist=True, showfliers=True,
           boxprops=dict(facecolor="#c7d8f2", edgecolor="#245ba8"),
           medianprops=dict(color="#b91c1c", lw=2),
           flierprops=dict(marker="o", markerfacecolor="#b91c1c", markeredgecolor="#b91c1c"))
    for x, label, color in [
        (float(f_a["dalam_atas"]), "pagar dalam atas 79,5", "#444444"),
        (float(f_a["luar_atas"]), "pagar luar atas 114", "#888888"),
    ]:
        ax.axvline(x, color=color, lw=1, ls="--")
        ax.annotate(label, (x, 1.32), ha="center", fontsize=8, rotation=0)
    for x, label in [(12, "min 12"), (22, "Q1 22"), (31.5, "median 31,5"), (45, "Q3 45"), (52, "whisker 52"), (95, "95 pencilan")]:
        ax.annotate(label, (x, 0.62), ha="center", fontsize=8, rotation=90)
    ax.set_xlim(-20, 125)
    ax.set_xlabel("Nilai")
    ax.set_title("Boxplot data contoh: 95 berada di antara pagar dalam dan pagar luar", fontweight="bold")
    ax.grid(axis="x", alpha=0.3)
    fig.savefig(out / "boxplot-lima-angka-pencilan.png", dpi=160)
    plt.close(fig)

    # 2. Tiga boxplot: simetris, menceng kanan, menceng kiri (hlm. 55)
    def stats_for(data, label):
        f = five_number_summary(data)
        return {
            "label": label,
            "whislo": float(f["min"]),
            "q1": float(f["q1"]),
            "med": float(f["med"]),
            "q3": float(f["q3"]),
            "whishi": float(f["max"]),
            "fliers": [],
        }

    fig, ax = plt.subplots(figsize=(9, 4.2), layout="constrained")
    ax.bxp(
        [
            stats_for(SIMETRIS, "Simetris"),
            stats_for(MENCENG_KANAN, "Menceng kanan"),
            stats_for(MENCENG_KIRI, "Menceng kiri"),
        ],
        vert=False,
        patch_artist=True,
        boxprops=dict(facecolor="#c7d8f2", edgecolor="#245ba8"),
        medianprops=dict(color="#b91c1c", lw=2),
    )
    ax.set_xlabel("Nilai")
    ax.set_title("Bentuk sebaran dari boxplot: posisi median dan panjang whisker", fontweight="bold")
    ax.grid(axis="x", alpha=0.3)
    fig.savefig(out / "boxplot-simetris-menceng.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--details", action="store_true")
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify(details=a.details)))
    if a.render_charts:
        render_charts()
