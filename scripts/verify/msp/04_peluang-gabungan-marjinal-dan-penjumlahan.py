"""Verifikasi subbab MSP 4.2: peluang gabungan, marjinal, dan penjumlahan (Chapter 4 hlm. 14-20).

Hasil pecahan B-5 dari 04_peluang-dasar-dan-bayes.py.
"""
import json
from fractions import Fraction


def f4(fr):
    return f"{float(fr):.4f}"


def verify():
    # Contoh 1 (mudah): gabungan merah dan as hlm. 15
    red_ace = Fraction(2, 52)
    # Contoh 2 (sedang): marjinal as hlm. 16
    ace = Fraction(2, 52) + Fraction(2, 52)
    # Contoh 3 (ujian): aturan penjumlahan umum hlm. 20 (suku terakhir P(M dan S))
    male_or_stat = Fraction(229, 439) + Fraction(160, 439) - Fraction(84, 439)
    # Bagian II: QC 200 pesanan; kurir A 120, terlambat 40, keduanya 25
    joint_qc = Fraction(25, 200)
    or_qc = Fraction(120, 200) + Fraction(40, 200) - Fraction(25, 200)
    return {
        "ex-msp-04-02-001": f"{red_ace}",
        "ex-msp-04-02-002": f"{ace}",
        "ex-msp-04-02-003": f"{male_or_stat}",
        "ex-msp-04-02-006": f"{float(joint_qc):g}, {float(or_qc):g}",
        "msp-04-02-001": f4(Fraction(2, 52)),
        "msp-04-02-002": f"{float(Fraction(3, 10) + Fraction(4, 10)):g}",
        "msp-04-02-003": f4(Fraction(1, 6) + Fraction(1, 6)),
        "msp-04-02-004": f4(Fraction(160, 439)),
        "msp-04-02-005": f"{float(Fraction(26, 52)):g}",
        "msp-04-02-006": f4(Fraction(210, 439) + Fraction(279, 439) - Fraction(134, 439)),
    }


if __name__ == "__main__":
    print(json.dumps(verify()))
