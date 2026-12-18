import pytest

from geometry_calculator.calculations import circle_circumference
from geometry_calculator.validation import format_result


def test_ut_003_req_007_ac_020_ac_022_formats_to_six_significant_digits():
    result = circle_circumference(1.23456789)

    assert format_result(result) == "7.75702"
    assert result == pytest.approx(7.757018827163704, rel=1e-15)


def test_ut_003_req_007_ac_031_omits_unnecessary_decimal_places():
    assert format_result(12.0) == "12"


def test_ut_003_req_007_ac_032_formats_large_and_subnormal_values():
    assert format_result(4e307) == "4e+307"
    assert format_result(3.14176e-320) == "3.14176e-320"


def test_ut_003_req_007_ac_033_does_not_round_the_calculation_result():
    result = circle_circumference(1.23456789)

    displayed_result = format_result(result)

    assert displayed_result == "7.75702"
    assert result == pytest.approx(7.757018827163704, rel=1e-15)
