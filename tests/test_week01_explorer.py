# Automated testing, 6 tests
import sys

import pandas as pd
import pytest
from explore import display_summary, load_data, main, save_charts


# Testing concept: @pytest.fixture — Creates reusable test data.
@pytest.fixture
def sample_data():
    """Create a small dataset for testing."""
    return pd.DataFrame(
        {
            "est_diameter_min": [0.1, 0.2, 0.3],
            "est_diameter_max": [0.2, 0.4, 0.6],
            "relative_velocity": [20000, 35000, 50000],
            "miss_distance": [100000, 300000, 200000],
            "absolute_magnitude": [22.0, 21.0, 20.0],
            "hazardous": [False, True, False],
        }
    )


# Test 1: Verify CSV loading
# Testing concept: @pytest.fixture — Creates reusable test data.
def test_load_data(tmp_path, sample_data):
    file_path = tmp_path / "sample.csv"
    sample_data.to_csv(file_path, index=False)

    result = load_data(file_path)

    pd.testing.assert_frame_equal(result, sample_data)


# Test 2: Verify missing file handling
def test_missing_file(tmp_path):
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_data(file_path)


# Test 3: Verify summary and row count
# The application prints the required information and correct row count.
# Testing concept: capsys — Captures printed terminal output so we can test it.
def test_display_summary(capsys, sample_data):
    display_summary(sample_data)

    output = capsys.readouterr().out

    assert "Row count:\n3" in output
    assert "Missing values:" in output
    assert "Column types:" in output
    assert "Summary statistics:" in output


# Test 4: Verify missing value detection
def test_missing_values(capsys):
    df = pd.DataFrame({"velocity": [100.0, None, 300.0]})

    display_summary(df)

    output = capsys.readouterr().out

    missing_section = output.split("Missing values:\n")[1]
    missing_line = missing_section.splitlines()[0]

    assert missing_line.split() == ["velocity", "1"]


# Test 5: Verify three valid PNG chart files
def test_save_charts(tmp_path, sample_data):
    output_dir = tmp_path / "outputs"

    save_charts(sample_data, output_dir)

    expected_files = {
        "distribution.png",
        "correlation.png",
        "hazardous.png",
    }

    # Testing concept: assert — Checks whether a condition is true.
    assert {file.name for file in output_dir.iterdir()} == expected_files

    for filename in expected_files:
        file_path = output_dir / filename
        assert file_path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")


# Test 6: Verify the complete application
# Testing concept: monkeypatch — Temporarily changes application
# settings, such as command-line arguments and working directories.
def test_main(tmp_path, monkeypatch, capsys, sample_data):
    file_path = tmp_path / "sample.csv"
    sample_data.to_csv(file_path, index=False)

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["explore", str(file_path)])

    main()

    output = capsys.readouterr().out

    assert "Row count:\n3" in output
    assert "Three charts saved" in output
    assert len(list((tmp_path / "outputs").glob("*.png"))) == 3

    # Test 7: Verify support for non-NASA datasets.
def test_generic_dataset(tmp_path):
    df = pd.DataFrame(
        {
            "age": [23, 28, 35],
            "salary": [15000, 22000, 35000],
            "experience": [1, 3, 8],
            "department": ["IT", "HR", "IT"],
        }
    )

    output_dir = tmp_path / "outputs"

    save_charts(df, output_dir)

    expected_files = {
        "distribution.png",
        "correlation.png",
        "missing_values.png",
    }

    assert {file.name for file in output_dir.iterdir()} == expected_files


# Test 8: Verify datasets without numerical columns.
def test_no_numeric_columns(tmp_path):
    df = pd.DataFrame(
        {
            "name": ["Sara", "Omar", "Mariam"],
            "department": ["IT", "HR", "IT"],
        }
    )

    output_dir = tmp_path / "outputs"

    save_charts(df, output_dir)

    assert len(list(output_dir.glob("*.png"))) == 3