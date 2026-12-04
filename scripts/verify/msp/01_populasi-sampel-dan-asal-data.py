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
        "msp-01-02-001": verified_means((1, 2, 3)),
        "msp-01-02-002": verified_means((72, 76, 84, 88)),
        "msp-01-02-003": verified_means((5, 6, 8, 9)),
        "msp-01-02-004": verified_means((10, 12, 14, 16, 18, 20), (10, 14, 18)),
        "msp-01-02-005": verified_means((2, 3, 5, 6, 9)),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()
