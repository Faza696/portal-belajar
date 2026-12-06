"""Verification and editorial chart generation for MSP 10.7 — Uji independensi & homogenitas chi-square.

Catatan sumber (Risk R-2): sumber dosen chi-square belum ada di repo; materi
10.7 disusun dari teori baku + docs/MSP_EXAM_BLUEPRINT.md §2.2 dengan label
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


def contingency(table: list[list[float]], alpha: float = 0.05) -> dict[str, Any]:
    """Chi-square test for an r x c table: E_ij = (row_i * col_j)/N, df = (r-1)(c-1)."""
    t = np.array(table, dtype=float)
    row = t.sum(axis=1, keepdims=True)
    col = t.sum(axis=0, keepdims=True)
    n = t.sum()
    e = row @ col / n
    assert (e >= 5).all(), "syarat frekuensi harapan >= 5"
    chi2 = float(((t - e) ** 2 / e).sum())
    df = (t.shape[0] - 1) * (t.shape[1] - 1)
    crit = float(stats.chi2.ppf(1.0 - alpha, df))
    p = float(stats.chi2.sf(chi2, df))
    # cross-check against scipy's own routine (no Yates correction)
    ref = stats.chi2_contingency(t, correction=False)
    assert abs(chi2 - float(ref.statistic)) < 1e-9
    assert df == int(ref.dof)
    return {"chi2": chi2, "df": float(df), "crit": crit, "p": p, "expected": e, "n": float(n)}


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah): 2x2 merek x gender (lanjutan 2.4), independensi
    # [[120,80],[90,110]] -> E [[105,95],[105,95]], chi2 = 9.0226, df 1
    # ------------------------------------------------------------------
    ex1 = contingency([[120, 80], [90, 110]])
    assert abs(ex1["chi2"] - 9.022556390977442) < 1e-9
    assert ex1["df"] == 1
    assert abs(ex1["crit"] - 3.841458820694124) < 1e-9
    assert abs(ex1["p"] - 0.0026666817936140982) < 1e-9
    assert ex1["chi2"] > ex1["crit"]  # tolak H0
    # Kesetaraan 2x2: chi2 = Z^2 dari uji dua proporsi (10.4)
    p1, p2 = 120 / 200, 90 / 200
    p_pool = (120 + 90) / 400
    z = (p1 - p2) / math.sqrt(p_pool * (1 - p_pool) * (1 / 200 + 1 / 200))
    assert abs(z ** 2 - ex1["chi2"]) < 1e-9
    results["ex-msp-10-07-001"] = "9.0226"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang): 3x3 pendidikan x kepuasan, independensi
    # [[40,30,20],[30,40,30],[20,30,60]] -> chi2 = 29.8488, df 4
    # ------------------------------------------------------------------
    ex2 = contingency([[40, 30, 20], [30, 40, 30], [20, 30, 60]])
    assert abs(ex2["chi2"] - 29.848790939700024) < 1e-9
    assert ex2["df"] == 4
    assert abs(ex2["crit"] - 9.487729036781154) < 1e-9
    assert ex2["p"] < 0.0001
    assert ex2["chi2"] > ex2["crit"]
    results["ex-msp-10-07-002"] = "29.8488"

    # ------------------------------------------------------------------
    # Contoh 3 (ujian): homogenitas 3 cabang (total baris tetap n=100)
    # [[80,20],[70,30],[60,40]] -> E tiap baris [70,30], chi2 = 9.5238, df 2
    # ------------------------------------------------------------------
    ex3 = contingency([[80, 20], [70, 30], [60, 40]])
    assert abs(ex3["chi2"] - 9.523809523809524) < 1e-9
    assert ex3["df"] == 2
    assert abs(ex3["crit"] - 5.991464547107979) < 1e-9
    assert abs(ex3["p"] - 0.008549309479686051) < 1e-9
    assert ex3["chi2"] > ex3["crit"]
    results["ex-msp-10-07-003"] = "9.5238"

    # ------------------------------------------------------------------
    # Bagian II (ujian): preferensi merek (A,B,C) x gender, 2x3
    # [[60,45,35],[40,55,65]] -> chi2 = 12.7232, df 2, p 0.0017
    # ------------------------------------------------------------------
    ex4 = contingency([[60, 45, 35], [40, 55, 65]])
    assert abs(ex4["chi2"] - 12.723214285714286) < 1e-9
    assert ex4["df"] == 2
    assert abs(ex4["p"] - 0.0017265896047005296) < 1e-9
    assert ex4["chi2"] > ex4["crit"]
    results["ex-msp-10-07-005"] = "12.7232"

    # ------------------------------------------------------------------
    # Kunci soal YAML
    # msp-10-07-003: E sel = (total baris 150 x total kolom 120)/400 = 45
    # msp-10-07-005: 2x2 [[30,20],[15,35]] -> E [[22.5,27.5],[22.5,27.5]]
    #   chi2 = 9.0909, df 1
    # ------------------------------------------------------------------
    assert abs(150 * 120 / 400 - 45.0) < 1e-12
    results["msp-10-07-003"] = "45"

    q5 = contingency([[30, 20], [15, 35]])
    assert abs(q5["chi2"] - 9.09090909090909) < 1e-9
    assert q5["df"] == 1
    assert abs(q5["p"] - 0.0025688315270227164) < 1e-9
    results["msp-10-07-005"] = "9.0909"

    return {"results": results}


def render_charts(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    # PNG 1: frekuensi amatan vs harapan untuk Contoh 1 (2x2)
    labels = ["Pria–A", "Pria–B", "Wanita–A", "Wanita–B"]
    obs = [120, 80, 90, 110]
    exp = [105, 95, 105, 95]
    x = np.arange(4)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.bar(x - 0.2, obs, width=0.4, color="#2563eb", label="Amatan ($O$)")
    ax.bar(x + 0.2, exp, width=0.4, color="#f59e0b", label="Harapan di bawah $H_0$ ($E$)")
    for i, (o, e) in enumerate(zip(obs, exp)):
        ax.text(i - 0.2, o + 2, str(o), ha="center", fontsize=9)
        ax.text(i + 0.2, e + 2, str(e), ha="center", fontsize=9)
    ax.set_xticks(x, labels)
    ax.set_ylabel("Frekuensi")
    ax.set_title("Amatan vs harapan Contoh 1: selisih 15 di tiap sel menghasilkan $\\chi^2=9{,}0226$")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "chi-square-amatan-vs-harapan.png", dpi=150)
    plt.close(fig)

    # PNG 2: daerah penolakan ekor kanan df=1 untuk Contoh 1
    xs = np.linspace(0, 12, 600)
    crit = float(stats.chi2.ppf(0.95, 1))
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.plot(xs, stats.chi2.pdf(xs, 1), lw=2, color="#2563eb")
    xr = xs[xs >= crit]
    ax.fill_between(xr, stats.chi2.pdf(xr, 1), color="#dc2626", alpha=0.45,
                    label=f"Daerah penolakan ($\\alpha=0{{,}}05$, $\\chi^2_{{0{{,}}05;1}}={crit:.4f}$)")
    ax.axvline(9.0226, color="#0d9488", lw=2, ls="--", label="$\\chi^2_{hitung}=9{,}0226$ (Contoh 1)")
    ax.set_xlabel("Nilai $\\chi^2$ (db = 1)")
    ax.set_ylabel("Kerapatan")
    ax.set_title("Uji independensi/homogenitas juga ekor kanan")
    ax.set_xlim(0, 12)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_dir / "chi-square-independensi-daerah-penolakan.png", dpi=150)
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
