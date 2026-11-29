import json

import pandas as pd

from src.clean import (
    clean_data,
    clean_data_types,
    create_dataframe,
    filter_valid_values,
    filter_valid_years,
    load_raw_data,
    remove_duplicates,
    remove_missing_values,
    save_clean_data,
    sort_data,
)


def test_load_raw_data(tmp_path):

    records = [
        {
            "country_code": "NGA",
            "country": "Nigeria",
            "year": 2023,
            "value": 60.5,
        }
    ]

    input_path = tmp_path / "raw_data.json"

    with input_path.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(records, file)

    result = load_raw_data(input_path)

    assert result == records


def test_create_dataframe():

    records = [
        {
            "country_code": "NGA",
            "country": "Nigeria",
            "year": 2023,
            "value": 60.5,
        }
    ]

    df = create_dataframe(records)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 1
    assert list(df.columns) == [
        "country_code",
        "country",
        "year",
        "value",
    ]


def test_clean_data_types():

    df = pd.DataFrame(
        [
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": "2023",
                "value": "60.5",
            }
        ]
    )

    result = clean_data_types(df)

    assert pd.api.types.is_numeric_dtype(
        result["year"]
    )

    assert pd.api.types.is_numeric_dtype(
        result["value"]
    )

    assert result["year"].iloc[0] == 2023
    assert result["value"].iloc[0] == 60.5


def test_filter_valid_years():

    df = pd.DataFrame(
        [
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2009,
                "value": 50,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2010,
                "value": 51,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2023,
                "value": 60,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2024,
                "value": 61,
            },
        ]
    )

    result = filter_valid_years(df)

    assert list(result["year"]) == [
        2010,
        2023,
    ]


def test_filter_valid_values():

    df = pd.DataFrame(
        [
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2020,
                "value": -5,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2021,
                "value": 50,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2022,
                "value": 100,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2023,
                "value": 150,
            },
        ]
    )

    result = filter_valid_values(df)

    assert list(result["value"]) == [
        50,
        100,
    ]


def test_remove_missing_values():

    df = pd.DataFrame(
        [
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2022,
                "value": 55,
            },
            {
                "country_code": "GHA",
                "country": "Ghana",
                "year": 2022,
                "value": None,
            },
        ]
    )

    result = remove_missing_values(df)

    assert len(result) == 1
    assert result.iloc[0]["country_code"] == "NGA"


def test_remove_duplicates():

    df = pd.DataFrame(
        [
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2023,
                "value": 60.5,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2023,
                "value": 60.5,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2022,
                "value": 59.0,
            },
        ]
    )

    result = remove_duplicates(df)

    assert len(result) == 2


def test_sort_data():

    df = pd.DataFrame(
        [
            {
                "country_code": "GHA",
                "country": "Ghana",
                "year": 2023,
                "value": 88,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2023,
                "value": 60,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2010,
                "value": 45,
            },
            {
                "country_code": "GHA",
                "country": "Ghana",
                "year": 2010,
                "value": 72,
            },
        ]
    )

    result = sort_data(df)

    assert list(
        zip(
            result["country_code"],
            result["year"],
        )
    ) == [
        ("GHA", 2010),
        ("GHA", 2023),
        ("NGA", 2010),
        ("NGA", 2023),
    ]


def test_clean_data():

    df = pd.DataFrame(
        [
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2009,
                "value": 50,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2020,
                "value": 60,
            },
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2020,
                "value": 60,
            },
            {
                "country_code": "GHA",
                "country": "Ghana",
                "year": 2020,
                "value": None,
            },
            {
                "country_code": "GHA",
                "country": "Ghana",
                "year": 2021,
                "value": 90,
            },
            {
                "country_code": "GHA",
                "country": "Ghana",
                "year": 2022,
                "value": 120,
            },
        ]
    )

    result = clean_data(df)

    assert len(result) == 2

    assert list(result["country_code"]) == [
        "GHA",
        "NGA",
    ]

    assert list(result["year"]) == [
        2021,
        2020,
    ]

    assert list(result["value"]) == [
        90,
        60,
    ]


def test_save_clean_data(tmp_path):

    df = pd.DataFrame(
        [
            {
                "country_code": "NGA",
                "country": "Nigeria",
                "year": 2023,
                "value": 60.5,
            }
        ]
    )

    output_path = (
        tmp_path / "electricity_access_clean.csv"
    )

    result = save_clean_data(
        df,
        output_path,
    )

    assert result == output_path
    assert output_path.exists()

    saved_data = pd.read_csv(
        output_path
    )

    assert len(saved_data) == 1
    assert saved_data.iloc[0]["country_code"] == "NGA"
    assert saved_data.iloc[0]["year"] == 2023
    assert saved_data.iloc[0]["value"] == 60.5