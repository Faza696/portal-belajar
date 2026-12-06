"""Verification and editorial chart generation for MSP 10.6 — Uji kebaikan-suai chi-square.

Catatan sumber (Risk R-2): sumber dosen chi-square belum ada di repo; materi
10.6 disusun dari teori baku + docs/MSP_EXAM_BLUEPRINT.md §2.2 dengan label
kejujuran di MDX. Skrip ini memverifikasi seluruh angka contoh dan kunci soal.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def gof(observed: list[float], expected: list[float], m: int = 0, alpha: float = 0.05) -> dict[str, float]:
    """Chi-square goodness-of-fit: chi2 = sum (O-E)^2/E, df = k-1-m, right-tail test."""
    o = np.array(observed, dtype=float)
    e = np.array(expected, dtype=float)
    assert abs(o.sum() - e.sum()) < 1e-6, "total O harus sama dengan total E"
    assert (e >= 5).all(), "syarat frekuensi harapan >= 5"
    chi2 = float(((o - e) ** 2 / e).sum())
    df = len(o) - 1 - m
    crit = float(stats.chi2.ppf(1.0 - alpha, df))
    p = float(stats.chi2.sf(chi2, df))
    return {"chi2": chi2, "df": float(df), "crit": crit, "p": p, "n": float(o.sum())}


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah): dadu 120 lemparan, klaim adil -> E = 20 tiap mata
    # O = 18,22,15,25,19,21 -> chi2 = 60/20 = 3.0000, df 5, crit 11.0705
    # ------------------------------------------------------------------
    ex1 = gof([18, 22, 15, 25, 19, 21], [20] * 6)
    assert abs(ex1["chi2"] - 3.0) < 1e-9
    assert ex1["df"] == 5
    assert abs(ex1["crit"] - 11.070497693516351) < 1e-9
    assert abs(ex1["p"] - 0.6999858358786276) < 1e-9
    assert ex1["chi2"] < ex1["crit"]  # gagal menolak H0
    results["ex-msp-10-06-001"] = "3.0000"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang): penjualan 4 kategori vs klaim proporsi
    # pi = (0.4, 0.3, 0.2, 0.1), n=200 -> E = 80,60,40,20
    # O = 70,66,42,22 -> chi2 = 2.1500, df 3, crit 7.8147
    # ------------------------------------------------------------------
    ex2 = gof([70, 66, 42, 22], [80, 60, 40, 20])
    assert abs(ex2["chi2"] - 2.15) < 1e-9
    assert ex2["df"] == 3
    assert abs(ex2["crit"] - 7.814727903251179) < 1e-9
    assert abs(ex2["p"] - 0.5418638335786385) < 1e-9
    assert ex2["chi2"] < ex2["crit"]
    results["ex-msp-10-06-002"] = "2.1500"

    # ------------------------------------------------------------------
    # Contoh 3 (ujian): kecocokan Poisson, lambda ditaksir dari data (m=1)
    # 50 hari: 0->15, 1->17, 2->10, 3->6, 4+->2; lambda_hat = 63/50 = 1.26
    # E(4+) < 5 sehingga kategori 3 dan 4+ digabung -> k=4, df = 4-1-1 = 2
    # ------------------------------------------------------------------
    o_raw = [15, 17, 10, 6, 2]
    lam = sum(o * k for o, k in zip(o_raw, [0, 1, 2, 3, 4])) / 50
    assert abs(lam - 1.26) < 1e-12
    e_raw = [50 * float(stats.poisson.pmf(k, lam)) for k in range(4)] + [50 * float(stats.poisson.sf(3, lam))]
    assert e_raw[4] < 5, "kategori 4+ memang harus digabung"
    o3 = [15, 17, 10, 8]
    e3 = [e_raw[0], e_raw[1], e_raw[2], e_raw[3] + e_raw[4]]
    ex3 = gof(o3, e3, m=1)
    assert ex3["df"] == 2
    assert abs(ex3["crit"] - 5.991464547107979) < 1e-9
    assert ex3["chi2"] < ex3["crit"]
    results["ex-msp-10-06-003"] = f"{ex3['chi2']:.4f}"

    # ------------------------------------------------------------------
    # Bagian II (ujian): QC e-commerce, distribusi 4 jenis keluhan vs klaim
    # klaim pi = (0.50, 0.25, 0.15, 0.10), n=300 -> E = 150,75,45,30
    # O = 132,84,51,33 -> chi2 = 4.3400, df 3, crit 7.8147, p 0.2270
    # ------------------------------------------------------------------
    ex4 = gof([132, 84, 51, 33], [150, 75, 45, 30])
    assert abs(ex4["chi2"] - 4.34) < 1e-9
    assert ex4["df"] == 3
    assert abs(ex4["p"] - 0.22701367854640167) < 1e-9
    assert ex4["chi2"] < ex4["crit"]
    results["ex-msp-10-06-005"] = "4.3400"

    # ------------------------------------------------------------------
    # Kunci soal YAML
    # msp-10-06-003: 5 kategori sama rata, n=60 -> E=12; O=10,14,16,12,8
    #   chi2 = (4+4+16+0+16)/12 = 40/12 = 3.3333, df 4
    # msp-10-06-005: O=45,30,25 vs E=50,30,20 -> chi2 = 0.5+0+1.25 = 1.7500, df 2
    # ------------------------------------------------------------------
    q3 = gof([10, 14, 16, 12, 8], [12] * 5)
    assert abs(q3["chi2"] - 10 / 3) < 1e-9
    assert q3["df"] == 4
    results["msp-10-06-003"] = "3.3333"

    q5 = gof([45, 30, 25], [50, 30, 20])
    assert abs(q5["chi2"] - 1.75) < 1e-9
    assert q5["df"] == 2
    assert abs(q5["p"] - 0.41686201967850856) < 1e-9
    results["msp-10-06-005"] = "1.7500"

    # Nilai kritis tabel chi-square yang dikutip di MDX (alpha = 0.05)
    for df, crit in [(1, 3.841458820694124), (2, 5.991464547107979), (3, 7.814727903251179),
                     (4, 9.487729036781154), (5, 11.070497693516351)]:
        assert abs(float(stats.chi2.ppf(0.95, df)) - crit) < 1e-9

    return {"results": results, "ex3_chi2": ex3["chi2"], "ex3_p": ex3["p"], "e3": e3}


def render_charts(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    x = np.linspace(0, 20, 600)

    # PNG 1: distribusi chi-square untuk beberapa derajat bebas
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for df, color in [(1, "#2563eb"), (3, "#0d9488"), (5, "#d97706"), (10, "#dc2626")]:
        ax.plot(x, stats.chi2.pdf(x, df), lw=2, color=color, label=f"db = {df}")
    ax.set_xlabel("Nilai $\\chi^2$")
    ax.set_ylabel("Kerapatan")
    ax.set_title("Distribusi $\\chi^2$ untuk berbagai derajat bebas")
    ax.set_xlim(0, 20)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "chi-square-distribusi-db.png", dpi=150)
    plt.close(fig)

    # PNG 2: daerah penolakan ekor kanan untuk Contoh 1 (df=5, alpha=0.05)
    crit = float(stats.chi2.ppf(0.95, 5))
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.plot(x, stats.chi2.pdf(x, 5), lw=2, color="#2563eb")
    xr = x[x >= crit]
    ax.fill_between(xr, stats.chi2.pdf(xr, 5), color="#dc2626", alpha=0.45,
                    label=f"Daerah penolakan ($\\alpha=0{{,}}05$, $\\chi^2_{{0{{,}}05;5}}={crit:.4f}$)")
    ax.axvline(3.0, color="#0d9488", lw=2, ls="--", label="$\\chi^2_{hitung}=3{,}0000$ (Contoh 1)")
    ax.set_xlabel("Nilai $\\chi^2$ (db = 5)")
    ax.set_ylabel("Kerapatan")
    ax.set_title("Uji kebaikan-suai selalu ekor kanan: hanya $\\chi^2$ besar yang menolak $H_0$")
    ax.set_xlim(0, 20)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "chi-square-daerah-penolakan.png", dpi=150)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--render-charts", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.render_charts:
        render_charts(Path("content/statistika/aset-berbayar/msp"))
    print(json.dumps(out["results"]))


if __name__ == "__main__":
    main()
