"""Verify the exact areas in the calculus pilot using rational arithmetic."""

import json
from fractions import Fraction


def area(terms, lower, upper):
    """Integrate (coefficient, exponent) terms on one ordered interval."""
    def primitive(value):
        total = Fraction(0)
        for coefficient, exponent in terms:
            power = exponent + 1
            if power.denominator == 1:
                value_to_power = Fraction(value) ** power.numerator
            else:
                # The sole fractional-power case has perfect-square endpoints.
                assert power.denominator == 2 and value >= 0
                from math import isqrt
                root = isqrt(value)
                assert root * root == value
                value_to_power = Fraction(root) ** power.numerator
            total += Fraction(coefficient) * value_to_power / power
        return total

    terms = [(coefficient, Fraction(exponent)) for coefficient, exponent in terms]
    return primitive(upper) - primitive(lower)


def main():
    horizontal = [(1, 0), (Fraction(3, 4), 1), (Fraction(-1, 4), 2)]
    results = {
        "ex-kal-07-02-001": area([(1, 0), (1, Fraction(1, 2))], 0, 4),
        "ex-kal-07-02-002": area([(2, 1), (-1, 2), (-1, 4)], 0, 1),
        "ex-kal-07-02-003": area(horizontal, -1, 4),
        "kal-07-02-001": area([(1, 1)], 0, 2),
        "kal-07-02-002": area([(2, 1), (-1, 2)], 0, 2),
        "kal-07-02-003": area([(-1, 1)], -1, 0) + area([(1, 1)], 0, 2),
        "kal-07-02-004": area(horizontal, -1, 4),
        "kal-07-02-005": area([(1, 3), (-1, 1)], -1, 0)
        + area([(1, 1), (-1, 3)], 0, 1),
    }
    print(json.dumps({
        key: value.numerator if value.denominator == 1 else str(value)
        for key, value in results.items()
    }))


if __name__ == "__main__":
    main()
