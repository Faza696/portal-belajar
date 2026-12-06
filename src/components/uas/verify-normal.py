"""Compare the UAS normal tool's TypeScript functions with Python's normal model."""

from decimal import Decimal, ROUND_HALF_UP
import json
import math
from pathlib import Path
from statistics import NormalDist
import subprocess


ROOT = Path(__file__).resolve().parents[3]
MODULE = ROOT / "src" / "components" / "uas" / "uas-normal-math.ts"
NORMAL = NormalDist()
FORWARD = [
    ("left", -1, -1),
    ("left", 1.645, 1.645),
    ("right", 2, 2),
    ("right", -2, -2),
    ("left", 0, 0),
    ("between", -1, 1.5),
    ("between", -2, -1),
    ("between", 1, 2),
    ("between", 1, 1),
    ("between", -0.00000000000001, 0.00000000000001),
    ("between", -8, -7.99),
    ("tails", 0, 0),
    ("tails", 1.96, 1.96),
    ("tails", 8, 8),
]
INVERSE = [
    (region, probability)
    for region in ("left", "right", "between", "tails")
    for probability in (0.000001, 0.05, 0.5, 0.95, 0.999999)
]
TABLE = (
    [index / 100 for index in range(801)]
    + [(2 * index + 1) / 200 for index in range(800)]
    + [-1.96, -1.003, 1.507, -1.005, 2e-8]
)


def tail(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


def expected_area(region, z, end):
    if region == "left":
        return tail(-z)
    if region == "right":
        return tail(z)
    if region == "tails":
        return 2 * tail(z)
    if end - z < 1e-9:
        middle = (z + end) / 2
        return math.exp(-middle**2 / 2) / math.sqrt(2 * math.pi) * (end - z)
    if z >= 0:
        return tail(z) - tail(end)
    return tail(-end) - tail(-z)


def expected_inverse(region, probability):
    if region == "left":
        return NORMAL.inv_cdf(probability)
    if region == "right":
        return -NORMAL.inv_cdf(probability)
    if region == "tails":
        return -NORMAL.inv_cdf(probability / 2)
    return -NORMAL.inv_cdf((1 - probability) / 2)


def verify():
    script = """
      const tool = await import(process.argv[1]);
      const { forward, inverse, table } = JSON.parse(process.argv[2]);
      const lampZ = tool.inverseBoundary("left", 0.05);
      const centralZ = tool.inverseBoundary("between", 0.95);
      console.log(JSON.stringify({
        forward: forward.map((args) => tool.normalArea(...args)),
        inverse: inverse.map((args) => tool.inverseBoundary(...args)),
        table: table.map(tool.tableArea),
        scores: table.map(tool.tableScore),
        lampCutoff: 1200 + 100 * lampZ,
        preciseCutoffs: tool.inverseCutoffs(1000000, 0.1, -centralZ, centralZ),
        lostCutoffs: tool.inverseCutoffs(1e16, 0.1, -centralZ, centralZ),
        exactMedian: tool.inverseCutoffs(1e16, 0.1, tool.inverseBoundary("left", 0.5)),
      }));
    """
    run = subprocess.run(
        [
            "node", "--import", "tsx", "--input-type=module", "-e", script,
            MODULE.as_uri(),
            json.dumps({"forward": FORWARD, "inverse": INVERSE, "table": TABLE}),
        ],
        cwd=ROOT, capture_output=True, text=True, check=True,
    )
    values = json.loads(run.stdout)
    for case, actual in zip(FORWARD, values["forward"], strict=True):
        expected = expected_area(*case)
        assert math.isclose(actual, expected, rel_tol=1e-5, abs_tol=1e-30), (case, actual, expected)
    for case, actual in zip(INVERSE, values["inverse"], strict=True):
        expected = expected_inverse(*case)
        assert math.isclose(actual, expected, abs_tol=1e-6), (case, actual, expected)
    for z, actual, score in zip(TABLE, values["table"], values["scores"], strict=True):
        rounded_z = Decimal(str(abs(z))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        assert score == float(rounded_z), (z, score, rounded_z)
        expected = round(0.5 - tail(float(rounded_z)), 4)
        assert actual == expected, (z, actual, expected)
    cutoff = 1200 + 100 * NORMAL.inv_cdf(0.05)
    assert math.isclose(values["lampCutoff"], cutoff, abs_tol=1e-5)
    low, high = values["preciseCutoffs"]
    offset = 0.1 * NORMAL.inv_cdf(0.975)
    assert math.isclose(low, 1000000 - offset, rel_tol=0, abs_tol=1e-8)
    assert math.isclose(high, 1000000 + offset, rel_tol=0, abs_tol=1e-8)
    assert values["lostCutoffs"] is None
    assert values["exactMedian"] == [1e16, 1e16]
    print(f"Lulus {len(FORWARD)} peluang, {len(INVERSE)} invers, {len(TABLE)} sel tabel, dan contoh umur lampu.")


if __name__ == "__main__":
    verify()

