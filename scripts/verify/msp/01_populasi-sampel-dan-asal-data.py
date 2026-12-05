import json
from statistics import mean


def verified_means(*groups):
    """Calculate the means in the order shown in the worked solution."""
    return ", ".join(str(mean(group)) for group in groups)


def main():
    results = {
        "ex-msp-01-02-001": verified_means((2, 4, 6, 8)),
        "ex-msp-01-02-002": verified_means((40, 42, 44, 46, 48, 50), (40, 44)),
        "ex-msp-01-02-003": verified_means((3, 4, 6, 7, 10)),
        # Latihan Bagian II (studi kasus audit 8 gerai): rataan populasi 34,
        # rataan sampel 3 gerai terpilih 32.
        "ex-msp-01-02-006": verified_means(
            (20, 24, 28, 32, 36, 40, 44, 48), (24, 32, 40)
        ),
        # Bank soal Bab 1 hasil rombak B-1 (pola baku 6 soal/subbab).
        "msp-01-02-003": verified_means((1, 2, 3)),
        "msp-01-02-005": verified_means((72, 76, 84, 88)),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()
