import pytest

from geometry_calculator.errors import InputError
from geometry_calculator.validation import parse_dimension


@pytest.mark.parametrize(
    ("dimension_text", "expected"),
    [("3.5", 3.5), ("1e-320", 1e-320), ("5e-324", 5e-324)],
)
def test_ut_002_req_006_ac_017_parses_positive_finite_dimensions(
    dimension_text,
    expected,
):
    assert parse_dimension(dimension_text) == expected


@pytest.mark.parametrize(
    "dimension_text",
    ["invalid", "0", "-1", "NaN", "Infinity", "-Infinity", "1e4000"],
)
def test_ut_002_req_006_ac_018_rejects_invalid_dimensions(dimension_text):
    with pytest.raises(InputError, match="positive finite"):
        parse_dimension(dimension_text)


def test_ut_002_req_007_ac_034_explains_positive_conversion_underflow():
    with pytest.raises(InputError, match="cannot be represented reliably"):
        parse_dimension("1e-4000")
