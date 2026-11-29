
import pytest

from src.run_analysis import run_analysis


@pytest.fixture(scope="module")
def analysis_results():
    """Run the SQL analysis once for all tests."""
    return run_analysis()


def test_sql_returns_six_results(analysis_results):
    assert len(analysis_results) == 6


def test_dataset_coverage(analysis_results):
    coverage = analysis_results[0]

    assert len(coverage) == 7
    assert set(coverage["country"]) == {
        "Nigeria",
        "Ghana",
        "Kenya",
        "Rwanda",
        "Ethiopia",
        "Senegal",
        "South Africa",
    }

    assert all(coverage["observations"] == 14)
    assert all(coverage["first_year"] == 2010)
    assert all(coverage["last_year"] == 2023)


def test_electricity_access_2010(analysis_results):
    result = analysis_results[1]

    actual = dict(
        zip(result["country"], result["electricity_access"])
    )

    expected = {
        "Ethiopia": 25.5,
        "Ghana": 64.2,
        "Kenya": 19.2,
        "Nigeria": 48.0,
        "Rwanda": 9.7,
        "Senegal": 56.5,
        "South Africa": 82.8,
    }

    assert actual == expected


def test_electricity_access_2023(analysis_results):
    result = analysis_results[2]

    actual = dict(
        zip(result["country"], result["electricity_access"])
    )

    expected = {
        "Ethiopia": 55.4,
        "Ghana": 89.5,
        "Kenya": 76.2,
        "Nigeria": 61.2,
        "Rwanda": 63.9,
        "Senegal": 74.2,
        "South Africa": 87.7,
    }

    assert actual == expected



def test_country_improvement(analysis_results):
    result = analysis_results[3]

    actual = dict(
        zip(
            result["country"],
            result["improvement_percentage_points"],
        )
    )

    expected = {
        "Kenya": 57.0,
        "Rwanda": 54.2,
        "Ethiopia": 29.9,
        "Ghana": 25.3,
        "Senegal": 17.7,
        "Nigeria": 13.2,
        "South Africa": 4.9,
    }

    for country, expected_value in expected.items():
        assert actual[country] == pytest.approx(
            expected_value,
            abs=0.01,
        )



def test_average_improvement(analysis_results):
    result = analysis_results[4]

    actual = result.loc[
        0, "average_improvement_percentage_points"
    ]

    assert actual == pytest.approx(28.89, abs=0.01)


def test_countries_below_annual_average(analysis_results):
    result = analysis_results[5]

    actual = set(result["country"])

    expected = {
        "Ethiopia",
        "Rwanda",
    }

    assert actual == expected
