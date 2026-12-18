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
from geometry_calculator.validation import format_result, parse_dimension


_SHAPES = {
    "square": (
        ("Enter side: ",),
        {
            "area": ("Area", square_area),
            "perimeter": ("Perimeter", square_perimeter),
        },
    ),
    "rectangle": (
        ("Enter width: ", "Enter height: "),
        {
            "area": ("Area", rectangle_area),
            "perimeter": ("Perimeter", rectangle_perimeter),
        },
    ),
    "circle": (
        ("Enter radius: ",),
        {
            "area": ("Area", circle_area),
            "circumference": ("Circumference", circle_circumference),
        },
    ),
    "triangle": (
        ("Enter first side: ", "Enter second side: ", "Enter third side: "),
        {
            "area": ("Area", triangle_area),
            "perimeter": ("Perimeter", triangle_perimeter),
        },
    ),
}


def _select_shape():
    available_shapes = ", ".join(_SHAPES)
    while True:
        print(f"Available shapes: {available_shapes}")
        shape = input("Select a shape or exit: ").strip().lower()
        if shape == "exit":
            return None
        if shape not in _SHAPES:
            print(f"Invalid shape. Choose one of: {available_shapes}")
            continue
        return shape


def _select_calculation(shape):
    calculations = _SHAPES[shape][1]
    available_calculations = ", ".join(calculations)
    while True:
        print(f"Available calculations: {available_calculations}")
        calculation_name = input("Select a calculation: ").strip().lower()
        if calculation_name not in calculations:
            print(f"Invalid calculation. Choose one of: {available_calculations}")
            continue
        return calculations[calculation_name]


def _read_dimensions(dimension_prompts):
    dimensions = []
    for prompt in dimension_prompts:
        while True:
            try:
                dimensions.append(parse_dimension(input(prompt)))
            except InputError as error:
                print(f"Error: {error}")
                continue
            break
    return dimensions


def _run_calculation(shape, label, calculation):
    dimension_prompts = _SHAPES[shape][0]
    while True:
        dimensions = _read_dimensions(dimension_prompts)
        try:
            result = calculation(*dimensions)
        except InputError as error:
            print(f"Error: {error}")
            continue
        except CalculationError as error:
            print(f"Calculation error: {error}")
            return
        print(f"{label}: {format_result(result)}")
        return


def run():
    print("Geometry Calculator")
    try:
        while True:
            shape = _select_shape()
            if shape is None:
                return
            label, calculation = _select_calculation(shape)
            _run_calculation(shape, label, calculation)
    except EOFError:
        return
