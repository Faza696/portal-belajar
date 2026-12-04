"""Verify coefficients in the linear-combination lesson and problem bank."""

import json

try:
    from sympy import Matrix
except ModuleNotFoundError as error:
    if error.name != "sympy":
        raise
    Matrix = None

from fractions import Fraction


def exact_rref(rows):
    """Reduce a matrix over rational numbers when SymPy is unavailable."""
    reduced = [[Fraction(entry) for entry in row] for row in rows]
    pivots = []
    for col in range(len(rows[0])):
        target = len(pivots)
        pivot = next(
            (index for index in range(target, len(rows)) if reduced[index][col]),
            None,
        )
        if pivot is None:
            continue
        reduced[target], reduced[pivot] = reduced[pivot], reduced[target]
        divisor = reduced[target][col]
        reduced[target] = [entry / divisor for entry in reduced[target]]
        for index, row in enumerate(reduced):
            if index == target:
                continue
            factor = row[col]
            reduced[index] = [
                entry - factor * pivot_entry
                for entry, pivot_entry in zip(row, reduced[target])
            ]
        pivots.append(col)
    return reduced, pivots


def coefficients(columns, target):
    """Return the unique coefficients, family in t, or inconsistent status."""
    rows = list(zip(*columns, target))
    if Matrix is None:
        reduced, pivots = exact_rref(rows)
    else:
        sympy_reduced, pivots = Matrix(rows).rref()
        reduced = sympy_reduced.tolist()

    variable_count = len(columns)
    if variable_count in pivots:
        return "tidak-ada"

    if len(pivots) == variable_count:
        solution = [row[-1] for row in reduced[:variable_count]]
        assert [
            sum(entry * value for entry, value in zip(row[:-1], solution))
            for row in rows
        ] == list(target)
        return ",".join(map(str, solution))

    # This lesson contains one parametrized data set with the second
    # coefficient free. Validate both the particular and direction vectors.
    assert variable_count == 2 and tuple(pivots) == (0,)
    constant, slope = reduced[0][-1], -reduced[0][1]
    assert [constant * entry for entry in columns[0]] == list(target)
    assert all(
        slope * first + second == 0
        for first, second in zip(columns[0], columns[1])
    )
    return f"{constant}{'+' if slope >= 0 else ''}{slope}t,t"


def main():
    unit_vectors = ((1, 0), (0, 1))
    matrix_units = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    monomials = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    lecture_vectors = ((2, 4, 0), (1, -1, 3))
    data = {
        "al-kl-satuan": (unit_vectors, (2, 3)),
        "al-kl-matriks": (matrix_units, (3, 5, 0, 1)),
        "al-kl-polinom": (monomials, (3, 2, 5)),
        "al-kl-polinom-pasangan": (((1, 0, 0), (0, 1, 1)), (3, 2, 5)),
        "al-kl-a": (lecture_vectors, (4, 2, 6)),
        "al-kl-b": (lecture_vectors, (1, 5, 6)),
        "al-kl-c": (lecture_vectors, (0, 0, 0)),
        "al-03-01-001": (unit_vectors, (-2, 3)),
        "al-03-01-002": (((1, 2), (2, 4)), (3, 6)),
        "al-03-01-003": (((1, 1, 0), (0, 1, 1)), (2, 5, 4)),
        "al-03-01-004": (((1, 2, -1, 3), (0, 1, 2, 4), (4, -2, 0, -2)), (6, 3, 0, 8)),
        "al-03-01-005": (((1, 1, 1), (0, 1, 2)), (-1, 2, 5)),
    }
    print(json.dumps({
        case_id: coefficients(columns, target)
        for case_id, (columns, target) in data.items()
    }))


if __name__ == "__main__":
    main()

