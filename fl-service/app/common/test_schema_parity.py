from __future__ import annotations

import re
from pathlib import Path

from app.common.schema import FEATURE_BOUNDS, FEATURE_COUNT, FEATURE_NAMES

_JAVA_SCHEMA = Path(__file__).resolve().parents[3] / "api/src/main/java/com/cohort/api/service/fl/FlFeatureSchema.java"
_BOUND_LINE = re.compile(r'bounds\.put\("([a-z_]+)", new double\[\] \{([-\d.]+), ([-\d.]+)\}\);')
_COUNT_LINE = re.compile(r"FEATURE_COUNT = (\d+);")


def java_bounds() -> dict[str, tuple[float, float]]:
    source = _JAVA_SCHEMA.read_text(encoding="utf-8")
    return {name: (float(lo), float(hi)) for name, lo, hi in _BOUND_LINE.findall(source)}


def test_java_schema_matches_python_names_order_and_bounds() -> None:
    assert tuple(java_bounds()) == FEATURE_NAMES
    assert java_bounds() == FEATURE_BOUNDS


def test_java_schema_declares_python_feature_count() -> None:
    source = _JAVA_SCHEMA.read_text(encoding="utf-8")
    count = _COUNT_LINE.search(source)

    assert count is not None
    assert int(count.group(1)) == FEATURE_COUNT
