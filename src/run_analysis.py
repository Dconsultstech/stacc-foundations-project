
import duckdb
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "clean_electricity_access.csv"
)

SQL_PATH = (
    PROJECT_ROOT
    / "sql"
    / "analysis.sql"
)


def run_analysis():
    """Run SQL analysis and return the results."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Cleaned data not found: {DATA_PATH}"
        )

    if not SQL_PATH.exists():
        raise FileNotFoundError(
            f"SQL file not found: {SQL_PATH}"
        )

    connection = duckdb.connect()

    results = []

    try:
        csv_path = DATA_PATH.as_posix().replace("'", "''")

        connection.execute(
            f"""
            CREATE OR REPLACE VIEW clean_electricity_access AS
            SELECT *
            FROM read_csv_auto('{csv_path}')
            """
        )

        sql_script = SQL_PATH.read_text(
            encoding="utf-8"
        )

        statements = [
            statement.strip()
            for statement in sql_script.split(";")
            if statement.strip()
        ]

        for index, statement in enumerate(
            statements,
            start=1,
        ):
            print(f"\n--- SQL Query {index} ---")

            result = connection.execute(statement)

            dataframe = result.fetchdf()

            results.append(dataframe)

            print(dataframe.to_string(index=False))

        return results

    finally:
        connection.close()


if __name__ == "__main__":
    run_analysis()
