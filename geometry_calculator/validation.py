import math
from decimal import Decimal, InvalidOperation

from geometry_calculator.errors import InputError


def parse_dimension(dimension_text):
    try:
        dimension = float(dimension_text)
    except (TypeError, ValueError, OverflowError) as error:
        raise InputError("Dimensions must be positive finite numbers.") from error

    if not math.isfinite(dimension):
        raise InputError("Dimensions must be positive finite numbers.")

    if dimension <= 0:
        if dimension == 0 and _is_positive_decimal(dimension_text):
            raise InputError("Positive dimensions cannot be represented reliably.")
        raise InputError("Dimensions must be positive finite numbers.")

    return dimension


def format_result(result):
    return format(result, ".6g")


def _is_positive_decimal(dimension_text):
    try:
        return Decimal(dimension_text) > 0
    except (InvalidOperation, TypeError, ValueError):
        return False
