import json
from fractions import Fraction


def difference_and_ratio(first, second):
    difference = second - first
    ratio = Fraction(second, first)
    assert first + difference == second
    assert first * ratio == second
    return f"{difference}, {ratio}"


def difference_only(first, second):
    difference = second - first
    assert first + difference == second
    return str(difference)


def ratio_only(first, second):
    ratio = Fraction(second, first)
    assert first * ratio == second
    return str(ratio.numerator if ratio.denominator == 1 else float(ratio))


def main():
    initial_temperature, final_temperature = 10, 20
    temperature_difference = final_temperature - initial_temperature
    assert initial_temperature + temperature_difference == final_temperature

    results = {
        "ex-msp-01-03-002": str(temperature_difference),
        "ex-msp-01-03-003": difference_and_ratio(2, 6),
        # Latihan Bagian II (studi kasus audit kolom marketplace):
        # berat paket 2 kg -> 8 kg, selisih 6 kg dan kelipatan 4.
        "ex-msp-01-03-006": difference_and_ratio(2, 8),
        # Bank soal Bab 1 hasil rombak B-1 (pola baku 6 soal/subbab).
        "msp-01-03-003": difference_only(12, 36),
        "msp-01-03-005": ratio_only(12, 36),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()

