"""Verifikasi subbab MSP 7.1: Metode Sampling dan Kesalahan Survei.

Sumber: Chapter 7 (1)_merged.pdf hlm. 1-13 (Levine 5e) + Chapter07.ppt
slide 1-13. Contoh sistematis hlm. 8 (N=72, n=9, k=8, awal 3) dihitung
ulang persis; contoh stratifikasi dan studi kasus QC adalah buatan portal
yang mengikuti prosedur hlm. 8-9.
"""
import json
from pathlib import Path


def verify():
    # Contoh mudah (hlm. 8): sistematis N=72, n=9 -> k=8, awal acak 3
    k_deck = 72 // 9
    assert 72 % 9 == 0 and k_deck == 8
    posisi_deck = [3 + k_deck * i for i in range(9)]
    assert posisi_deck == [3, 11, 19, 27, 35, 43, 51, 59, 67]

    # Contoh sedang (buatan, prosedur hlm. 9): stratifikasi proporsional
    # Populasi 1200: strata 600/360/240, n=120 -> 60/36/24
    alokasi = [120 * s // 1200 for s in (600, 360, 240)]
    assert alokasi == [60, 36, 24] and sum(alokasi) == 120

    # Contoh ujian (buatan): sistematis N=1500, n=75 -> k=20;
    # peluang satu anggota terpilih pada sampel peluang = n/N = 0,05
    k_ujian = 1500 // 75
    p_terpilih = 75 / 1500
    assert k_ujian == 20 and abs(p_terpilih - 0.05) < 1e-12

    # Bagian II (buatan, QC gudang): N=2400, n=80 -> k=30, awal 12
    k_qc = 2400 // 80
    lima_pertama = [12 + k_qc * i for i in range(5)]
    p_qc = 80 / 2400
    assert k_qc == 30 and lima_pertama == [12, 42, 72, 102, 132]

    # Soal YAML
    k_y003 = 600 // 40                      # msp-07-01-003 -> 15
    alokasi_y004 = 80 * 300 // 800          # msp-07-01-004 -> 30
    p_y005 = 125 / 2500                     # msp-07-01-005 -> 0,05
    assert k_y003 == 15 and alokasi_y004 == 30

    return {
        "ex-msp-07-01-001": f"{k_deck}; " + ", ".join(str(x) for x in posisi_deck),
        "ex-msp-07-01-002": ", ".join(str(x) for x in alokasi),
        "ex-msp-07-01-003": f"{k_ujian}, {p_terpilih:.2f}",
        "ex-msp-07-01-005": f"{k_qc}, " + ", ".join(str(x) for x in lima_pertama) + f", {p_qc:.4f}",
        "msp-07-01-003": str(k_y003),
        "msp-07-01-004": str(alokasi_y004),
        "msp-07-01-005": f"{p_y005:.2f}",
    }


def render_charts():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    out = Path(__file__).resolve().parents[3] / "content/statistika/aset-berbayar/msp"
    out.mkdir(parents=True, exist_ok=True)

    # PNG 1: peta metode sampling peluang vs nonpeluang (hlm. 4-6)
    fig, ax = plt.subplots(figsize=(10, 4.6), layout="constrained")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")

    def box(x, y, w, h, text, face, edge, size=9, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                                    facecolor=face, edgecolor=edge, lw=1.2))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=size, weight="bold" if bold else "normal")

    box(3.7, 4.1, 2.6, 0.7, "Jenis Sampel", "#e2e8f0", "#334155", 11, True)
    box(0.4, 2.9, 4.2, 0.7, "Sampel Peluang\n(peluang terpilih diketahui)", "#dbeafe", "#2563eb", 10, True)
    box(5.4, 2.9, 4.2, 0.7, "Sampel Nonpeluang\n(tanpa peluang terpilih)", "#fee2e2", "#dc2626", 10, True)
    for i, (t, d) in enumerate([
        ("SRS", "peluang\nsama"),
        ("Sistematis", "tiap\nke-k"),
        ("Stratifikasi", "SRS per\nstrata"),
        ("Klaster", "SRS atas\nklaster"),
    ]):
        box(0.4 + i * 1.08, 1.5, 1.02, 1.1, f"{t}\n{d}", "#eff6ff", "#2563eb", 7.5)
    for i, (t, d) in enumerate([
        ("Kemudahan", "yang mudah\ndijangkau"),
        ("Pertimbangan", "opini ahli\nterpilih"),
        ("Kuota", "isi kuota\nkelompok"),
        ("Chunk", "blok yang\ntersedia"),
    ]):
        box(5.4 + i * 1.08, 1.5, 1.02, 1.1, f"{t}\n{d}", "#fef2f2", "#dc2626", 7.5)
    ax.text(2.5, 0.9, "Bisa digeneralisasi ke populasi;\nsampling error terukur", ha="center", fontsize=9, color="#1d4ed8")
    ax.text(7.5, 0.9, "Tidak bisa digeneralisasi;\nrawan bias seleksi", ha="center", fontsize=9, color="#b91c1c")
    ax.set_title("Peta metode sampling: peluang vs nonpeluang (hlm. 4-6)")
    fig.savefig(out / "metode-sampling-peta.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--render-charts", action="store_true")
    a = p.parse_args()
    print(json.dumps(verify()))
    if a.render_charts:
        render_charts()
