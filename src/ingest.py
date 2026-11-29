import json
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

import requests


# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------

BASE_URL = "https://api.worldbank.org/v2/country"
INDICATOR = "EG.ELC.ACCS.ZS"

COUNTRIES = {
    "nga": "Nigeria",
    "gha": "Ghana",
    "ken": "Kenya",
    "rwa": "Rwanda",
    "eth": "Ethiopia",
    "sen": "Senegal",
    "zaf": "South Africa",
}

START_YEAR = 2010
END_YEAR = 2023

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DATA_PATH = (
    PROJECT_ROOT / "data" / "raw" / "electricity_access.json"
)

LOG_PATH = PROJECT_ROOT / "status.log"


# ---------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------

def setup_logger():
    """Configure and return the project logger."""

    logger = logging.getLogger(__name__)

    if not logger.handlers:
        logger.setLevel(logging.DEBUG)

        handler = RotatingFileHandler(
            LOG_PATH,
            maxBytes=1024 * 1024,
            backupCount=1,
            encoding="utf-8",
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - "
            "%(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger()


# ---------------------------------------------------------------------
# API
# ---------------------------------------------------------------------

def build_url():
    """Build the World Bank API URL."""

    country_codes = ";".join(COUNTRIES.keys())

    return (
        f"{BASE_URL}/{country_codes}/indicator/{INDICATOR}"
    )


def fetch_data():
    """
    Fetch electricity-access data from the World Bank API.

    Returns:
        list: Raw World Bank API response.
    """

    url = build_url()

    params = {
        "date": f"{START_YEAR}:{END_YEAR}",
        "format": "json",
        "per_page": 1000,
    }

    logger.info("Starting World Bank API request.")

    try:
        response = requests.get(
            url,
            params=params,
            timeout=30,
        )

        response.raise_for_status()

        logger.info(
            "World Bank API request successful. "
            "Status code: %s",
            response.status_code,
        )

        return response.json()

    except requests.exceptions.Timeout:
        logger.error("World Bank API request timed out.")
        raise

    except requests.exceptions.HTTPError:
        logger.exception(
            "World Bank API returned an HTTP error."
        )
        raise

    except requests.exceptions.RequestException:
        logger.exception(
            "World Bank API request failed."
        )
        raise

    except ValueError:
        logger.exception(
            "World Bank API returned invalid JSON."
        )
        raise


# ---------------------------------------------------------------------
# Data extraction
# ---------------------------------------------------------------------

def extract_records(data):
    """
    Extract country-year observations from the World Bank response.

    Returns:
        list[dict]: Structured raw observations.
    """

    if not isinstance(data, list) or len(data) < 2:
        raise ValueError(
            "Unexpected World Bank API response structure."
        )

    observations = data[1]

    if not isinstance(observations, list):
        raise ValueError(
            "World Bank observations are not a list."
        )

    records = []

    for observation in observations:

        record = {
            "country_code": observation.get(
                "countryiso3code"
            ),
            "country": observation.get(
                "country", {}
            ).get("value"),
            "year": int(observation.get("date")),
            "value": observation.get("value"),
        }

        records.append(record)

    logger.info(
        "Extracted %s observations from API response.",
        len(records),
    )

    return records


# ---------------------------------------------------------------------
# Save data
# ---------------------------------------------------------------------

def save_raw_data(
    records,
    output_path=RAW_DATA_PATH,
):
    """Save raw extracted records as JSON."""

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )  ## create new folder if not exist

    with output_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            records,
            file,
            indent=2,
            ensure_ascii=False,
        )

    logger.info(
        "Saved %s records to %s.",
        len(records),
        output_path,
    )

    return output_path


# ---------------------------------------------------------------------
# Main ingestion pipeline
# ---------------------------------------------------------------------

def data_ingestion(output_path=RAW_DATA_PATH):
    """
    Run the complete data-ingestion process.

    Returns:
        Path: Location of the saved raw data.
    """

    logger.info("Starting data ingestion.")

    data = fetch_data()

    records = extract_records(data)

    output_path = save_raw_data(records,output_path)

    logger.info("Data ingestion completed successfully.")

    return output_path


if __name__ == "__main__":
    output = data_ingestion()

    print(
        f"Data successfully ingested to: {output}"
    )