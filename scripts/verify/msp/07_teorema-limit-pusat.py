import json
from decimal import Decimal
from math import ceil, sqrt
from pathlib import Path
from statistics import NormalDist


def standard_error(sigma, size):
    return sigma / sqrt(size)


def standardize(boundary, mean, sigma, size):
    return (boundary - mean) / standard_error(sigma, size)


def table_area(z):
    """Return the area from zero to |z|, rounded as in the course table."""
    return Decimal(f"{NormalDist().cdf(abs(z)) - 0.5:.4f}")


def verify_course_table():
    root = Path(__file__).resolve().parents[3]
    lesson = root / "content/statistika/msp/materi/07-penarikan-sampel/teorema-limit-pusat.mdx"
    text = lesson.read_text(encoding="utf-8")
    table = text.split('<TabelGeser judul="Luas antara 0 dan z pada kurva normal baku">', 1)[1]
    table = table.split("</TabelGeser>", 1)[0].strip().splitlines()
    expected_header = ["Baris $z$"] + [f"0,{column:02d}" for column in range(10)]

    def cells(line):
        return [cell.strip() for cell in line.strip("|").split("|")]

    assert cells(table[0]) == expected_header
    assert len(table) == 42
    for row, line in enumerate(table[2:]):
        expected_areas = [str(table_area((row * 10 + column) / 100)).replace(".", ",") for column in range(10)]
        assert cells(line) == [f"{row // 10},{row % 10}", *expected_areas], f"Baris tabel {row} tidak cocok"


def main():
    verify_course_table()
    half = Decimal("0.5000")
    lower = standardize(7.75, 8, 3, 36)
    upper = standardize(8.25, 8, 3, 36)
    prepare = standardize(31, 30, 10, 100)
    bottle = standardize(497, 500, 12, 64)
    minimum_size = ceil((12 / 2.5) ** 2)
    assert standard_error(12, minimum_size) <= 2.5 < standard_error(12, minimum_size - 1)
    assert f"{standard_error(12, 23):.3f}" == "2.502"
    assert f"{standard_error(12, 24):.3f}" == "2.449"
    package_lower = standardize(201, 200, 16, 64)
    package_upper = standardize(202.5, 200, 16, 64)
    assert (package_lower, package_upper) == (0.50, 1.25)
    results = {
        "ex-msp-07-03-001": f"{standard_error(8, 16):g}",
        "ex-msp-07-03-002": str(table_area(lower) + table_area(upper)),
        "ex-msp-07-03-003": str(half - table_area(prepare)),
        "msp-07-03-002": f"{standard_error(9, 36):g}",
        "msp-07-03-003": str(half - table_area(bottle)),
        "msp-07-03-004": str(minimum_size),
        "msp-07-03-005": str(table_area(package_upper) - table_area(package_lower)),
    }
    print(json.dumps(results))


if __name__ == "__main__":
    main()
