import math

import pytest

from geometry_calculator.calculations import (
    circle_area,
    circle_circumference,
    rectangle_area,
    rectangle_perimeter,
    square_area,
    square_perimeter,
    triangle_area,
    triangle_perimeter,
)
from geometry_calculator.errors import CalculationError, InputError


def test_ut_001_req_002_ac_003_square_area_reference():
    assert square_area(4) == 16.0


def test_ut_001_req_002_ac_004_square_perimeter_reference():
    assert square_perimeter(4) == 16.0


def test_ut_001_req_003_ac_006_rectangle_area_reference():
    assert rectangle_area(3, 5) == 15.0


def test_ut_001_req_003_ac_007_rectangle_perimeter_reference():
    assert rectangle_perimeter(3, 5) == 16.0


def test_ut_001_req_004_ac_009_circle_area_reference():
    assert circle_area(1) == 3.141592653589793


def test_ut_001_req_004_ac_010_circle_circumference_reference():
    assert circle_circumference(1) == 6.283185307179586


@pytest.mark.parametrize("dimension", [0, -1, math.nan, math.inf, -math.inf, "invalid", None])
def test_ut_001_req_002_req_004_ac_005_ac_011_rejects_invalid_scalar_dimensions(
    dimension,
):
    for calculation in (
        square_area,
        square_perimeter,
        circle_area,
        circle_circumference,
    ):
        with pytest.raises(InputError):
            calculation(dimension)


@pytest.mark.parametrize(
    ("width", "height"),
    [
        (0, 5),
        (-1, 5),
        (3, 0),
        (3, -1),
        (math.nan, 5),
        (3, math.inf),
        ("invalid", 5),
    ],
)
def test_ut_001_req_003_ac_008_rejects_invalid_rectangle_dimensions(width, height):
    for calculation in (rectangle_area, rectangle_perimeter):
        with pytest.raises(InputError):
            calculation(width, height)


def test_ut_001_req_007_ac_035_square_area_overflow_is_a_calculation_error():
    with pytest.raises(CalculationError):
        square_area(1e200)


def test_ut_001_req_007_ac_036_square_area_underflow_is_a_calculation_error():
    with pytest.raises(CalculationError):
        square_area(1e-200)


def test_ut_001_req_005_ac_012_triangle_area_3_4_5_reference():
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_ut_001_req_005_ac_013_triangle_perimeter_3_4_5_reference():
    assert triangle_perimeter(3, 4, 5) == 12.0


def test_ut_001_req_005_ac_016_triangle_2_2_3_reference():
    assert triangle_area(2, 2, 3) == pytest.approx(1.9843134832984429)
    assert triangle_perimeter(2, 2, 3) == 7.0


def test_ut_001_req_005_ac_014_rejects_degenerate_triangle_for_both_calculations():
    for calculation in (triangle_area, triangle_perimeter):
        with pytest.raises(InputError, match="triangle inequality"):
            calculation(1, 2, 3)


def test_ut_001_req_005_ac_016_nearly_degenerate_area_matches_decimal_reference():
    assert triangle_area(1, 1, 1.9999999999999998) == pytest.approx(
        1.4901161193882259e-8,
        rel=1e-10,
    )


def test_ut_001_req_007_ac_035_triangle_area_overflow_is_a_calculation_error():
    with pytest.raises(CalculationError):
        triangle_area(1e200, 1e200, 1e200)


def test_ut_001_req_007_ac_036_triangle_area_underflow_is_a_calculation_error():
    with pytest.raises(CalculationError):
        triangle_area(1e-200, 1e-200, 1e-200)


def test_ut_001_req_005_an_002_small_equal_sides_keep_representable_area():
    assert triangle_area(1e-100, 1e-100, 1e-100) == pytest.approx(
        4.330127018922193e-201,
        rel=1e-12,
    )


def test_ut_001_req_005_an_002_large_equal_sides_keep_representable_area():
    assert triangle_area(1e154, 1e154, 1e154) == pytest.approx(
        4.330127018922193e307,
        rel=1e-12,
    )
