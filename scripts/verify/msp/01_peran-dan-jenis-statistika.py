"""Verifikasi hitungan subbab MSP 1.1 dengan bilangan rasional eksak."""

import json
from fractions import Fraction
from itertools import accumulate


def checked_mean(values, subtotals, *, claim=None, gap=None):
    """Periksa jumlah bertahap, rataan, dan selisih terhadap klaim."""
    running_totals = tuple(accumulate(values))
    if running_totals != subtotals:
        raise ValueError(f"Jumlah bertahap {running_totals} tidak cocok dengan {subtotals}.")

    total = running_totals[-1]
    mean = Fraction(total, len(values))
    if not min(values) <= mean <= max(values) or mean * len(values) != total:
        raise ValueError(f"Rataan {mean} tidak konsisten dengan data {values}.")
    if claim is not None and mean - claim != gap:
        raise ValueError(f"Selisih terhadap klaim {claim} tidak cocok dengan {gap}.")

    result = mean.numerator if mean.denominator == 1 else float(mean)
    return str(result)


def mean_and_gap(values, subtotals, *, claim):
    """Kembalikan 'rataan; selisih terhadap klaim' untuk studi kasus Bagian II."""
    mean = checked_mean(values, subtotals, claim=claim, gap=Fraction(sum(values), len(values)) - claim)
    gap = Fraction(sum(values), len(values)) - claim
    gap_text = gap.numerator if gap.denominator == 1 else float(gap)
    return f"{mean}; {gap_text}"


def main():
    results = {
        "ex-msp-01-01-001": checked_mean((2, 3, 4, 5, 6), (2, 5, 9, 14, 20)),
        "ex-msp-01-01-002": checked_mean((116, 118, 120), (116, 234, 354)),
        "ex-msp-01-01-003": checked_mean(
            (118, 120, 124, 126), (118, 238, 362, 488), claim=120, gap=2
        ),
        # Latihan Bagian II (studi kasus QC e-commerce): rataan sampel 10 menit,
        # selisih terhadap target layanan 9 menit adalah +1 menit.
        "ex-msp-01-01-006": mean_and_gap((6, 8, 10, 12, 14), (6, 14, 24, 36, 50), claim=9),
        # Bank soal Bab 1 hasil rombak B-1 (pola baku 6 soal/subbab).
        "msp-01-01-003": checked_mean((2, 5, 7, 12), (2, 7, 14, 26)),
        "msp-01-01-005": checked_mean(
            (247, 249, 250, 254), (247, 496, 746, 1000), claim=250, gap=0
        ),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()
