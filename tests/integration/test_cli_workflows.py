import subprocess
import sys
from pathlib import Path


def run_cli_session(*entries):
    project_root = Path(__file__).resolve().parents[2]
    result = subprocess.run(
        [sys.executable, "-m", "geometry_calculator"],
        input="\n".join((*entries, "")),
        text=True,
        capture_output=True,
        cwd=project_root,
        timeout=5,
    )
    return result


def test_it_001_req_001_req_006_req_008_ac_001_ac_018_ac_023_ac_024_ac_026_recovers_from_invalid_choices_and_dimensions():
    result = run_cli_session(
        "pyramid", "square", "circumference", "area", "0", "4", "exit"
    )

    assert result.returncode == 0, result.stderr
    assert "Invalid shape" in result.stdout
    assert "Invalid calculation" in result.stdout
    assert "Dimensions must be positive finite numbers" in result.stdout
    assert "Area: 16" in result.stdout


def test_it_001_req_005_req_008_ac_014_ac_025_retries_degenerate_triangle():
    result = run_cli_session(
        "triangle", "area", "1", "2", "3", "3", "4", "5", "exit"
    )

    assert result.returncode == 0, result.stderr
    assert "Triangle sides must satisfy the triangle inequality" in result.stdout
    assert "Area: 6" in result.stdout
    assert result.stdout.count("Select a shape") == 2


def test_it_001_req_008_req_009_req_010_ac_027_ac_028_ac_037_recovers_after_calculation_error_then_exits():
    result = run_cli_session(
        "square", "area", "1e200", "circle", "circumference", "1", "exit"
    )

    assert result.returncode == 0, result.stderr
    assert "Calculation error:" in result.stdout
    assert "Circumference: 6.28319" in result.stdout
    assert result.stdout.count("Select a shape") == 3
