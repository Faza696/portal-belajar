import json
from fractions import Fraction


def difference_and_ratio(first, second):
    difference = second - first
    ratio = Fraction(second, first)
    assert first + difference == second
    assert first * ratio == second
    return f"{difference}, {ratio}"


def main():
    initial_temperature, final_temperature = 10, 20
    temperature_difference = final_temperature - initial_temperature
    assert initial_temperature + temperature_difference == final_temperature

    results = {
        "ex-msp-01-03-002": str(temperature_difference),
        "ex-msp-01-03-003": difference_and_ratio(2, 6),
        "msp-01-03-003": difference_and_ratio(12, 36),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()

