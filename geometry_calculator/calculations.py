import math

from geometry_calculator.errors import CalculationError, InputError


def _validated_dimensions(*dimensions):
    converted = []
    for dimension in dimensions:
        if isinstance(dimension, bool) or not isinstance(dimension, (int, float)):
            raise InputError("Dimensions must be positive finite numbers.")
        try:
            value = float(dimension)
        except OverflowError as error:
            raise InputError("Dimensions must be positive finite numbers.") from error
        if not math.isfinite(value) or value <= 0:
            raise InputError("Dimensions must be positive finite numbers.")
        converted.append(value)
    return converted


def _validated_result(result):
    if not math.isfinite(result) or result <= 0:
        raise CalculationError("The calculation result is outside the representable range.")
    return result


def square_area(side):
    side, = _validated_dimensions(side)
    return _validated_result(side * side)


def square_perimeter(side):
    side, = _validated_dimensions(side)
    return _validated_result(4.0 * side)


def rectangle_area(width, height):
    width, height = _validated_dimensions(width, height)
    return _validated_result(width * height)


def rectangle_perimeter(width, height):
    width, height = _validated_dimensions(width, height)
    return _validated_result(2.0 * (width + height))


def circle_area(radius):
    radius, = _validated_dimensions(radius)
    return _validated_result(math.pi * radius * radius)


def circle_circumference(radius):
    radius, = _validated_dimensions(radius)
    return _validated_result(2.0 * math.pi * radius)


def _validated_triangle_sides(first_side, second_side, third_side):
    largest_side, middle_side, smallest_side = sorted(
        _validated_dimensions(first_side, second_side, third_side),
        reverse=True,
    )
    if largest_side - middle_side >= smallest_side:
        raise InputError("Triangle sides must satisfy the triangle inequality.")
    return largest_side, middle_side, smallest_side


def triangle_area(first_side, second_side, third_side):
    largest_side, middle_side, smallest_side = _validated_triangle_sides(
        first_side,
        second_side,
        third_side,
    )
    scale = largest_side
    scaled_largest = 1.0
    scaled_middle = middle_side / scale
    scaled_smallest = smallest_side / scale
    largest_minus_middle = largest_side - middle_side
    scaled_difference = largest_minus_middle / scale
    heron_factors = (
        scaled_largest + (scaled_middle + scaled_smallest),
        (smallest_side - largest_minus_middle) / scale,
        scaled_smallest + scaled_difference,
        scaled_largest + (scaled_middle - scaled_smallest),
    )
    if any(factor <= 0.0 for factor in heron_factors):
        raise CalculationError("The triangle area is outside the representable range.")
    scaled_area = math.sqrt(math.prod(heron_factors)) / 4.0
    return _validated_result((scaled_area * scale) * scale)


def triangle_perimeter(first_side, second_side, third_side):
    sides = _validated_triangle_sides(first_side, second_side, third_side)
    return _validated_result(sum(sides))
