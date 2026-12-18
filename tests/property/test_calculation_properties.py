from itertools import permutations

from hypothesis import given, strategies as st

from geometry_calculator.calculations import triangle_area, triangle_perimeter


@given(
    base=st.floats(min_value=0.1, max_value=100, allow_nan=False, allow_infinity=False),
    ratio=st.floats(min_value=0.1, max_value=1.9, allow_nan=False, allow_infinity=False),
)
def test_pt_001_req_005_ac_012_ac_013_triangle_results_are_side_permutation_invariant(
    base,
    ratio,
):
    sides = (base, base, base * ratio)
    area = triangle_area(*sides)
    perimeter = triangle_perimeter(*sides)

    for side_order in set(permutations(sides)):
        assert triangle_area(*side_order) == area
        assert triangle_perimeter(*side_order) == perimeter
