import json
from fractions import Fraction


def summarize(observations, include_missing=False):
    """Use None for a missing value on a row that represents an observed unit."""
    recorded = [value for value in observations if value is not None]
    n = len(recorded)
    total = sum(recorded)
    mean = Fraction(total, n)
    assert min(recorded) <= mean <= max(recorded)
    result = [total, n]
    if include_missing:
        result.append(len(observations) - n)
    result.append(mean)
    return ", ".join(map(str, result))


def mean_only(observations):
    """Rataan nilai terukur saja (None = nilai hilang pada unit yang ada)."""
    recorded = [value for value in observations if value is not None]
    mean = Fraction(sum(recorded), len(recorded))
    assert min(recorded) <= mean <= max(recorded)
    return str(mean.numerator if mean.denominator == 1 else float(mean))


def main():
    # Separator rows do not represent units and are excluded before analysis.
    results = {
        "ex-msp-01-04-002": summarize([4, 6, 8]),
        "ex-msp-01-04-003": summarize([0, 5, None, 7], include_missing=True),
        # Latihan Bagian II (studi kasus audit tabel 6 unit):
        # jumlah 24, terukur 4, hilang 2, rataan terukur 6.
        "ex-msp-01-04-006": summarize([0, 4, None, 8, None, 12], include_missing=True),
        # Bank soal Bab 1 hasil rombak B-1 (pola baku 6 soal/subbab).
        "msp-01-04-003": mean_only([3, 6, 12]),
        "msp-01-04-005": mean_only([0, None, 6, None, 9]),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()

