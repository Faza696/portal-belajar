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


def main():
    # Separator rows do not represent units and are excluded before analysis.
    results = {
        "ex-msp-01-04-002": summarize([4, 6, 8]),
        "ex-msp-01-04-003": summarize([0, 5, None, 7], include_missing=True),
        "msp-01-04-002": summarize([3, 6, 12]),
        "msp-01-04-004": summarize([0, None, 6, None, 9], include_missing=True),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()

