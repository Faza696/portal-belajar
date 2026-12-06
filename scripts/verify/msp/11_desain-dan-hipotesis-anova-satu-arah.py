"""Verification and editorial chart generation for MSP 11.1 — Desain dan hipotesis ANOVA satu arah."""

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


def family_error(c: int, alpha: float = 0.05) -> dict[str, float]:
    m = c * (c - 1) // 2
    return {"m": float(m), "p": 1.0 - (1.0 - alpha) ** m}


def verify() -> dict[str, Any]:
    results: dict[str, str] = {}

    # ------------------------------------------------------------------
    # Contoh 1 (mudah): galat keluarga c = 3 -> m = 3 pasangan, alpha = 0.05
    # ------------------------------------------------------------------
    fe3 = family_error(3)
    assert fe3["m"] == 3 and abs(fe3["p"] - 0.142625) < 1e-12
    results["ex-msp-11-01-001"] = f"{fe3['p']:.4f}"

    # ------------------------------------------------------------------
    # Contoh 2 (sedang): 4 metode, n = 8/metode -> db (3, 28, 31), FU = 2.9467
    # ------------------------------------------------------------------
    db2 = (4 - 1, 32 - 4, 32 - 1)
    fu2 = float(stats.f.ppf(0.95, db2[0], db2[1]))
    assert db2 == (3, 28, 31) and db2[0] + db2[1] == db2[2]
    assert abs(fu2 - 2.9466852660172655) < 1e-9
    results["ex-msp-11-01-002"] = f"{db2[0]}, {db2[1]}, {db2[2]}"

    # ------------------------------------------------------------------
    # Contoh 3 (sedang): n tak sama 5,6,7,6 -> db (3, 20), F_hit = 3.90
    # ------------------------------------------------------------------
    n_t3 = 5 + 6 + 7 + 6
    db3 = (4 - 1, n_t3 - 4, n_t3 - 1)
    fu3 = float(stats.f.ppf(0.95, db3[0], db3[1]))
    p3 = float(stats.f.sf(3.90, db3[0], db3[1]))
    assert db3 == (3, 20, 23) and 3.90 > fu3
    assert abs(fu3 - 3.09839121214078) < 1e-9
    results["ex-msp-11-01-003"] = f"{fu3:.4f}"

    # ------------------------------------------------------------------
    # Contoh 4 (ujian): 3 metode, n = 9/metode -> db (2, 24), FU = 3.4028
    # ------------------------------------------------------------------
    db4 = (3 - 1, 27 - 3, 27 - 1)
    fu4 = float(stats.f.ppf(0.95, db4[0], db4[1]))
    assert db4 == (2, 24, 26) and db4[0] + db4[1] == db4[2]
    results["ex-msp-11-01-004"] = f"{fu4:.4f}"

    # ------------------------------------------------------------------
    # Bagian II (latihan blueprint): 5 merek ban, n = 10 -> db (4, 45)
    # F_hit = 4.80 (diberikan), FU = 2.5787, p = 0.0026 -> tolak H0
    # ------------------------------------------------------------------
    db_b2 = (5 - 1, 50 - 5, 50 - 1)
    fu_b2 = float(stats.f.ppf(0.95, db_b2[0], db_b2[1]))
    p_b2 = float(stats.f.sf(4.80, db_b2[0], db_b2[1]))
    assert db_b2 == (4, 45, 49) and 4.80 > fu_b2
    assert abs(fu_b2 - 2.5787391843115586) < 1e-9
    assert abs(p_b2 - 0.002605344517130126) < 1e-9
    results["ex-msp-11-01-006"] = f"{4.80:.4f}"

    # ------------------------------------------------------------------
    # Bank Soal MSP 11.1 (auto-verifiable)
    # ------------------------------------------------------------------
    # msp-11-01-003 (isian): c = 5, n = 6/kelompok -> db dalam = 30 - 5 = 25
    q3_db = 5 * 6 - 5
    assert q3_db == 25
    results["msp-11-01-003"] = f"{q3_db:.0f}"

    # msp-11-01-004 (pg): SSA = 82 (db 2), SSW = 180 (db 18) -> F = 41/10 = 4.10
    # FU = F0.05;2,18 = 3.5546 -> tolak H0
    q4_f = (82 / 2) / (180 / 18)
    q4_fu = float(stats.f.ppf(0.95, 2, 18))
    assert abs(q4_f - 4.10) < 1e-12 and q4_f > q4_fu
    assert abs(q4_fu - 3.554557145661787) < 1e-9
    results["msp-11-01-004"] = f"{q4_f:.2f}"

    # msp-11-01-005 (isian): galat keluarga c = 5 -> m = 10 -> 0.4013
    q5 = family_error(5)
    assert q5["m"] == 10 and abs(q5["p"] - 0.4012630607616213) < 1e-12
    results["msp-11-01-005"] = f"{q5['p']:.4f}"

    return {
        "verify_map": results,
        "details": {
            "fe3": fe3,
            "fe4": family_error(4),
            "fe5": q5,
            "db2": {"db": list(db2), "fu": fu2},
            "db3": {"db": list(db3), "fu": fu3, "p": p3},
            "db4": {"db": list(db4), "fu": fu4},
            "b2": {"db": list(db_b2), "fu": fu_b2, "p": p_b2},
            "q4": {"f": q4_f, "fu": q4_fu},
        },
    }


def render_charts(details: dict[str, Any]) -> None:
    root = Path(__file__).resolve().parents[3]
    out_dir = root / "content" / "statistika" / "aset-berbayar" / "msp"
    out_dir.mkdir(parents=True, exist_ok=True)

    paper = "#faf8f4"
    ink = "#1e293b"
    emerald = "#0f766e"
    crimson = "#be123c"
    blue = "#2563eb"
    amber = "#b45309"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": ink,
        "axes.linewidth": 0.9,
    })

    # ------------------------------------------------------------------
    # Chart: inflasi galat keluarga 1 - (1 - alpha)^m vs banyak pasangan m
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7.0, 3.5), facecolor=paper, constrained_layout=True)
    ax.set_facecolor(paper)

    m_vals = np.arange(1, 16)
    p_vals = 1.0 - 0.95 ** m_vals
    ax.plot(m_vals, p_vals, color=ink, lw=2.0, marker="o", ms=4, zorder=3)
    ax.axhline(0.05, color=crimson, lw=1.3, ls="--", zorder=2)
    ax.text(15.0, 0.065, "$\\alpha = 0{,}05$ (satu uji)", ha="right", fontsize=8.2, color=crimson, fontweight="bold")

    for c in (3, 4, 5):
        fe = details[f"fe{c}"]
        m_c, p_c = int(fe["m"]), fe["p"]
        p_s = f"{p_c:.4f}".replace(".", "{,}")
        ax.scatter([m_c], [p_c], color=blue, s=42, zorder=4)
        ax.annotate(
            f"$c={c}$ ({m_c} pasangan): ${p_s}$",
            xy=(m_c, p_c),
            xytext=(m_c + 0.7, p_c + 0.045),
            fontsize=8.2,
            fontweight="bold",
            color=blue,
            arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.1},
        )

    ax.set_xlabel("Banyak pasangan uji $m = c(c-1)/2$", color=ink, labelpad=4)
    ax.set_ylabel("$P$(paling sedikit satu keliru menolak)", color=ink)
    ax.set_title("Inflasi Galat Keluarga bila Uji $t$ Berpasangan Diulang ($\\alpha = 0{,}05$ per uji)", fontsize=9.6, fontweight="bold", color=ink, pad=8)
    ax.set_xlim(0.5, 15.5)
    ax.set_ylim(0, 0.58)
    ax.set_xticks(m_vals)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)

    fig.savefig(out_dir / "anova-inflasi-galat-uji-berganda.png", dpi=200, facecolor=paper)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify MSP 11.1 ANOVA design & hypotheses and render chart.")
    parser.add_argument("--render-charts", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    out = verify()
    if args.details:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out["verify_map"]))
    if args.render_charts:
        render_charts(out["details"])
