import math
import subprocess
import sys
from pathlib import Path

import pytest


def test_at_007_req_012_ac_030_startup_module_invocation_reaches_initial_prompt():
    project_root = Path(__file__).resolve().parents[2]
    for interpreter_options in (["-m"], ["-S", "-m"]):
        result = subprocess.run(
            [sys.executable, *interpreter_options, "geometry_calculator"],
            input="",
            text=True,
            capture_output=True,
            cwd=project_root,
            timeout=5,
        )

        assert result.returncode == 0, result.stderr
        assert "Select a shape" in result.stdout


def run_cli_calculation(*entries):
    project_root = Path(__file__).resolve().parents[2]
    input_text = "\n".join((*entries, ""))
    return subprocess.run(
        [sys.executable, "-m", "geometry_calculator"],
        input=input_text,
        text=True,
        capture_output=True,
        cwd=project_root,
        timeout=5,
    )


def test_at_001_req_002_ac_003_square_area():
    result = run_cli_calculation("square", "area", "4")

    assert result.returncode == 0, result.stderr
    assert "Area: 16" in result.stdout


def test_at_001_req_002_ac_004_square_perimeter():
    result = run_cli_calculation("square", "perimeter", "4")

    assert result.returncode == 0, result.stderr
    assert "Perimeter: 16" in result.stdout


def test_at_001_req_003_ac_006_rectangle_area():
    result = run_cli_calculation("rectangle", "area", "3", "5")

    assert result.returncode == 0, result.stderr
    assert "Area: 15" in result.stdout


def test_at_001_req_003_ac_007_rectangle_perimeter():
    result = run_cli_calculation("rectangle", "perimeter", "3", "5")

    assert result.returncode == 0, result.stderr
    assert "Perimeter: 16" in result.stdout


def test_at_001_req_004_ac_009_circle_area():
    result = run_cli_calculation("circle", "area", "1")

    assert result.returncode == 0, result.stderr
    assert "Area: 3.14159" in result.stdout


def test_at_001_req_004_ac_010_circle_circumference():
    result = run_cli_calculation("circle", "circumference", "1")

    assert result.returncode == 0, result.stderr
    assert "Circumference: 6.28319" in result.stdout


def test_at_001_req_005_ac_012_triangle_area():
    result = run_cli_calculation("triangle", "area", "3", "4", "5")

    assert result.returncode == 0, result.stderr
    assert "Area: 6" in result.stdout


def test_at_001_req_005_ac_013_triangle_perimeter():
    result = run_cli_calculation("triangle", "perimeter", "3", "4", "5")

    assert result.returncode == 0, result.stderr
    assert "Perimeter: 12" in result.stdout


@pytest.mark.parametrize("invalid_dimension", ["invalid", "0", "-1", "NaN", "Infinity"])
def test_at_004_req_006_ac_018_ac_019_reprompts_after_invalid_dimension(
    invalid_dimension,
):
    result = run_cli_calculation("square", "area", invalid_dimension, "4")

    assert result.returncode == 0, result.stderr
    assert "Error:" in result.stdout
    assert "Area: 16" in result.stdout


@pytest.mark.parametrize("invalid_radius", ["invalid", "0", "-1", "NaN", "Infinity"])
def test_at_002_req_004_req_006_req_008_ac_011_ac_018_ac_019_reprompts_for_invalid_circle_radius(
    invalid_radius,
):
    result = run_cli_calculation("circle", "area", invalid_radius, "1", "exit")

    assert result.returncode == 0, result.stderr
    assert "Error:" in result.stdout
    assert "Area: 3.14159" in result.stdout


def test_at_004_req_007_ac_034_rejects_input_conversion_underflow():
    result = run_cli_calculation("square", "area", "1e-4000", "4")

    assert result.returncode == 0, result.stderr
    assert "cannot be represented reliably" in result.stdout.lower()
    assert "Area: 16" in result.stdout


def test_at_004_req_007_ac_035_reports_calculation_overflow():
    result = run_cli_calculation("square", "area", "1e200")

    assert result.returncode == 0, result.stderr
    assert "Calculation error:" in result.stdout
    assert "Area:" not in result.stdout


def test_at_004_req_007_ac_036_reports_calculation_underflow():
    result = run_cli_calculation("square", "area", "1e-200")

    assert result.returncode == 0, result.stderr
    assert "Calculation error:" in result.stdout
    assert "Area:" not in result.stdout


def test_at_004_req_007_ac_032_accepts_a_nonzero_subnormal_result():
    result = run_cli_calculation("circle", "area", "1e-160")

    assert result.returncode == 0, result.stderr
    displayed_result = result.stdout.split("Area: ")[-1].splitlines()[0]
    significand = displayed_result.lower().split("e")[0]

    assert math.isfinite(float(displayed_result))
    assert float(displayed_result) > 0
    assert "e-" in displayed_result.lower()
    assert len(significand.replace(".", "").lstrip("0")) <= 6


def test_at_006_req_007_ac_020_ac_022_displays_six_significant_digits():
    result = run_cli_calculation("circle", "circumference", "1.23456789")

    assert result.returncode == 0, result.stderr
    assert "Circumference: 7.75702" in result.stdout


def test_at_006_req_007_ac_031_omits_unnecessary_decimal_places():
    result = run_cli_calculation("square", "area", "2")

    assert result.returncode == 0, result.stderr
    assert "Area: 4" in result.stdout
    assert "Area: 4.0" not in result.stdout


def test_at_006_req_007_ac_032_formats_large_finite_results_in_scientific_notation():
    result = run_cli_calculation("square", "perimeter", "1e307")

    assert result.returncode == 0, result.stderr
    assert "Perimeter: 4e+307" in result.stdout


def test_at_003_req_005_ac_016_accepts_valid_triangle_sides_2_2_3():
    result = run_cli_calculation("triangle", "area", "2", "2", "3")

    assert result.returncode == 0, result.stderr
    assert "Area: 1.98431" in result.stdout


def test_at_003_req_005_ac_016_nearly_degenerate_area_matches_reference():
    result = run_cli_calculation(
        "triangle", "area", "1", "1", "1.9999999999999998"
    )

    assert result.returncode == 0, result.stderr
    assert "Area: 1.49012e-08" in result.stdout


def test_at_003_req_005_req_008_ac_014_ac_025_degenerate_triangle_reprompts_after_area_error():
    result = run_cli_calculation(
        "triangle", "area", "1", "2", "3", "3", "4", "5"
    )

    assert result.returncode == 0, result.stderr
    assert "Triangle sides must satisfy the triangle inequality" in result.stdout
    assert "Area: 6" in result.stdout


def test_at_003_req_005_req_008_ac_014_ac_025_degenerate_triangle_reprompts_after_perimeter_error():
    result = run_cli_calculation(
        "triangle", "perimeter", "1", "2", "3", "3", "4", "5"
    )

    assert result.returncode == 0, result.stderr
    assert "Triangle sides must satisfy the triangle inequality" in result.stdout
    assert "Perimeter: 12" in result.stdout


@pytest.mark.parametrize(
    ("shape", "calculation", "dimensions", "available_calculations"),
    [
        ("square", "area", ("4",), "area, perimeter"),
        ("rectangle", "area", ("3", "5"), "area, perimeter"),
        ("circle", "area", ("1",), "area, circumference"),
        ("triangle", "area", ("3", "4", "5"), "area, perimeter"),
    ],
)
def test_at_001_req_001_req_011_ac_001_ac_029_offers_only_supported_2d_options(
    shape,
    calculation,
    dimensions,
    available_calculations,
):
    result = run_cli_calculation(shape, calculation, *dimensions, "exit")

    assert result.returncode == 0, result.stderr
    assert "Available shapes: square, rectangle, circle, triangle" in result.stdout
    assert f"Available calculations: {available_calculations}" in result.stdout


def test_at_002_req_001_req_008_ac_002_ac_023_reprompts_after_invalid_shape():
    result = run_cli_calculation("pyramid", "square", "area", "4", "exit")

    assert result.returncode == 0, result.stderr
    assert "Invalid shape" in result.stdout
    assert "Area: 16" in result.stdout


def test_at_002_req_001_req_008_ac_002_ac_023_reprompts_after_invalid_calculation():
    result = run_cli_calculation(
        "square", "circumference", "area", "4", "exit"
    )

    assert result.returncode == 0, result.stderr
    assert "Invalid calculation" in result.stdout
    assert "Area: 16" in result.stdout


@pytest.mark.parametrize(
    ("invalid_width", "invalid_height", "retry_dimensions"),
    [
        ("invalid", "5", ("3", "5")),
        ("3", "NaN", ("5",)),
    ],
)
def test_at_002_req_003_req_006_req_008_ac_008_ac_024_reprompts_for_invalid_rectangle_dimension(
    invalid_width,
    invalid_height,
    retry_dimensions,
):
    if invalid_width == "invalid":
        entries = ("rectangle", "area", invalid_width, *retry_dimensions)
    else:
        entries = ("rectangle", "area", invalid_width, invalid_height, *retry_dimensions)
    result = run_cli_calculation(*entries, "exit")

    assert result.returncode == 0, result.stderr
    assert "Error:" in result.stdout
    assert "Area: 15" in result.stdout


@pytest.mark.parametrize(
    "invalid_side",
    ["invalid", "0", "-1", "NaN", "Infinity"],
)
def test_at_002_req_005_req_006_req_008_ac_015_ac_024_reprompts_for_invalid_triangle_side(
    invalid_side,
):
    result = run_cli_calculation(
        "triangle", "area", "3", invalid_side, "4", "5", "exit"
    )

    assert result.returncode == 0, result.stderr
    assert "Error:" in result.stdout
    assert "Area: 6" in result.stdout


def test_at_005_req_009_req_010_ac_027_ac_028_repeats_calculations_then_exits():
    result = run_cli_calculation(
        "square", "area", "4", "rectangle", "perimeter", "3", "5", "exit"
    )

    assert result.returncode == 0, result.stderr
    assert "Area: 16" in result.stdout
    assert "Perimeter: 16" in result.stdout
    assert result.stdout.count("Select a shape") == 3


def test_at_008_req_008_ac_037_recovers_after_calculation_error():
    result = run_cli_calculation(
        "square", "area", "1e200", "square", "area", "4", "exit"
    )

    assert result.returncode == 0, result.stderr
    assert "Calculation error:" in result.stdout
    assert "Area: 16" in result.stdout
    assert result.stdout.count("Select a shape") == 3
