import pandas as pd
import json
import numpy as np
from pathlib import Path 
#from src.ingest import setup_logger


# -----------------------------------------------
# Paremeter Configuration
# ----------------------------------------------

#logger = setup_logger()

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DATA_PATH = (
    PROJECT_ROOT / "data" / "raw" / "electricity_access.json"
)

CLEAN_DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" / "clean_electricity_access.csv"
)

START_YEAR = 2010
END_YEAR = 2023

"""
The data_ingestion returns the file path in a list. To access: data_ingestion[0]
"""



# -----------------------------------------------
# Loading Raw Data
# ----------------------------------------------

def load_raw_data(input_path=RAW_DATA_PATH):
    """Load raw records from the JSON file."""

    with input_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        records = json.load(file)

    return records


# ---------------------------------------------
# Convert to Dataframe
# --------------------------------------------

def create_dataframe(records):
    """Convert raw records into a pandas DataFrame."""
    #logger.info("Create record DataFrame Successfully!")

    return pd.DataFrame(records)


# ---------------------------------------------
# Clean the Dataframe
# --------------------------------------------
def clean_data_types(df):
    """Convert columns to appropriate data types."""

    df = df.copy()

    df["country_code"] = df["country_code"].astype("string")
    df["country"] = df["country"].astype("string")

    df["year"] = pd.to_numeric(
        df["year"],
        errors="coerce",
    )

    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce",
    )
    #logger.info("Clean Data Types Successfully!")
    return df

# ---------------------------------------------
# Filter the year between  2010 2013
# --------------------------------------------


def filter_valid_years(
    df,
    start_year=START_YEAR,
    end_year=END_YEAR,
):
    """Keep observations within the study period."""

    df = df.copy()

    df = df[
        df["year"].between(
            start_year,
            end_year,
            inclusive="both",
        )
    ]
    #logger.info("Valid year filtered Successfully!")
    return df


# ---------------------------------------------
# Filter the ELECTRICITY VALUE BETWEEN 0 - 100
# --------------------------------------------

def filter_valid_values(df):
    """Keep electricity-access values between 0 and 100."""

    df = df.copy()

    df = df[
        df["value"].between(
            0,
            100,
            inclusive="both",
        )
    ]
    #logger.info("Electicity access value filtered Successfully!")
    return df


# ---------------------------------------------
#   Handle Missing value
# --------------------------------------------
def remove_missing_values(df):
    """Remove observations without electricity-access values."""

    df = df.copy()

    df = df.dropna(
        subset=["country_code", "country", "year", "value"]
    )
    #logger.info("Remove missing Values Successfully!")
    return df

# ---------------------------------------------
#   Handle Duplicate values
# --------------------------------------------

def remove_duplicates(df):
    """Remove duplicate observations."""

    df = df.copy()
    #logger.info("Drop duplicate Successfully!")

    return df.drop_duplicates(
        subset=[
            "country_code",
            "year",
        ]
    )


# ---------------------------------------------
#   Sort_data
# --------------------------------------------


def sort_data(df):
    """Sort observations by country and year."""

    df = df.copy()
    #logger.info("Sorted date Successfully!")
    return df.sort_values(
        by=[
            "country_code",
            "year",
        ]
    ).reset_index(drop=True)

# ---------------------------------------------
#   Clean the dataset
# --------------------------------------------


def clean_data(df):
    """Run the complete data-cleaning pipeline."""

    df = clean_data_types(df)

    df = filter_valid_years(df)

    df = filter_valid_values(df)

    df = remove_missing_values(df)

    df = remove_duplicates(df)

    df = sort_data(df)

    #logger.info("Clean Data Successfully!")

    return df


# ---------------------------------------------
#   save the data
# --------------------------------------------

def save_clean_data(
    df,
    output_path=CLEAN_DATA_PATH,
):
    """Save cleaned data as a CSV file."""

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.to_csv(
        output_path,
        index=False,
    )
    #logger.info("Saved cleaned data Successfully!")
    return output_path

if __name__ == "__main__":
    RAW_DATA_PATH
    records = load_raw_data(RAW_DATA_PATH)
    df = create_dataframe(records)

    output = save_clean_data(df)

    print(
        f"Data successfully ingested to: {output}"
    )