import json

import pytest
import requests

from src.ingest import (
    build_url,
    data_ingestion,
    extract_records,
    fetch_data,
    save_raw_data,
)


def test_build_url():

    url = build_url()

    assert "EG.ELC.ACCS.ZS" in url
    assert "nga" in url
    assert "gha" in url
    assert "ken" in url
    assert "rwa" in url
    assert "eth" in url
    assert "sen" in url
    assert "zaf" in url


def test_fetch_data_success(monkeypatch):

    api_response = [
        {
            "page": 1,
            "pages": 1,
        },
        [
            {
                "countryiso3code": "NGA",
                "country": {
                    "value": "Nigeria"
                },
                "date": "2023",
                "value": 60.5,
            }
        ],
    ]

    class FakeResponse:

        status_code = 200

        def raise_for_status(self):
            pass

        def json(self):
            return api_response

    def mock_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(
        "src.ingest.requests.get",
        mock_get,
    )

    result = fetch_data()

    assert isinstance(result, list)
    assert len(result) == 2
    assert result[1][0]["countryiso3code"] == "NGA"


def test_fetch_data_http_error(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            raise requests.exceptions.HTTPError(
                "500 Server Error"
            )

    def mock_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(
        "src.ingest.requests.get",
        mock_get,
    )

    with pytest.raises(
        requests.exceptions.HTTPError
    ):
        fetch_data()


def test_fetch_data_timeout(monkeypatch):

    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout(
            "Request timed out"
        )

    monkeypatch.setattr(
        "src.ingest.requests.get",
        mock_get,
    )

    with pytest.raises(
        requests.exceptions.Timeout
    ):
        fetch_data()


def test_fetch_data_invalid_json(monkeypatch):

    class FakeResponse:
        status_code =200

        def raise_for_status(self):
            pass

        def json(self):
            raise ValueError(
                "Invalid JSON"
            )

    def mock_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(
        "src.ingest.requests.get",
        mock_get,
    )

    with pytest.raises(ValueError):
        fetch_data()


def test_extract_records():

    api_response = [
        {
            "page": 1,
            "pages": 1,
            "total": 2,
        },
        [
            {
                "countryiso3code": "NGA",
                "country": {
                    "value": "Nigeria"
                },
                "date": "2023",
                "value": 60.5,
            },
            {
                "countryiso3code": "GHA",
                "country": {
                    "value": "Ghana"
                },
                "date": "2023",
                "value": 87.5,
            },
        ],
    ]

    records = extract_records(
        api_response
    )

    assert len(records) == 2

    assert records[0] == {
        "country_code": "NGA",
        "country": "Nigeria",
        "year": 2023,
        "value": 60.5,
    }


def test_extract_records_preserves_missing_value():

    api_response = [
        {
            "page": 1,
            "pages": 1,
        },
        [
            {
                "countryiso3code": "NGA",
                "country": {
                    "value": "Nigeria"
                },
                "date": "2020",
                "value": None,
            }
        ],
    ]

    records = extract_records(
        api_response
    )

    assert records[0]["value"] is None


def test_extract_records_rejects_invalid_response():

    invalid_response = {
        "error": "Something went wrong"
    }

    with pytest.raises(ValueError):
        extract_records(
            invalid_response
        )


def test_extract_records_rejects_missing_observations():

    invalid_response = [
        {
            "page": 1,
            "pages": 1,
        },
        None,
    ]

    with pytest.raises(ValueError):
        extract_records(
            invalid_response
        )


def test_save_raw_data(tmp_path):

    records = [
        {
            "country_code": "NGA",
            "country": "Nigeria",
            "year": 2023,
            "value": 60.5,
        }
    ]

    output_path = (
        tmp_path / "electricity_access.json"
    )

    result = save_raw_data(
        records,
        output_path,
    )

    assert result == output_path
    assert output_path.exists()

    with output_path.open(
        "r",
        encoding="utf-8",
    ) as file:

        saved_data = json.load(file)

    assert saved_data == records


def test_data_ingestion(
    monkeypatch,
    tmp_path,
):

    api_response = [
        {
            "page": 1,
            "pages": 1,
        },
        [
            {
                "countryiso3code": "NGA",
                "country": {
                    "value": "Nigeria"
                },
                "date": "2023",
                "value": 60.5,
            }
        ],
    ]

    def mock_fetch_data():
        return api_response

    monkeypatch.setattr(
        "src.ingest.fetch_data",
        mock_fetch_data,
    )

    output_path = (
        tmp_path / "electricity_access.json"
    )

    result = data_ingestion(
        output_path=output_path
    )

    assert result == output_path
    assert output_path.exists()