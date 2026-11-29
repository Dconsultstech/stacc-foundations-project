
import duckdb
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "clean_electricity_access.csv"
)



def get_connection():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    connection = duckdb.connect()

    csv_path = DATA_PATH.as_posix().replace("'", "''")

    connection.execute(
        f"""
        CREATE VIEW clean_electricity_access AS
        SELECT *
        FROM read_csv_auto('{csv_path}')
        """
    )

    return connection



def validate_2010(connection):

    return connection.execute(
        """
        SELECT country, ROUND(value, 1) AS access_2010
        FROM clean_electricity_access
        WHERE year = 2010
        ORDER BY country
        """
    ).fetchall()


def validate_2023(connection):

    return connection.execute(
        """
        SELECT country, ROUND(value, 1) AS access_2023
        FROM clean_electricity_access
        WHERE year = 2023
        ORDER BY country
        """
    ).fetchall()


def validate_improvement(connection):

    return connection.execute(
        """
        SELECT
            country,
            ROUND(
                MAX(CASE WHEN year = 2010 THEN value END),
                1
            ) AS access_2010,

            ROUND(
                MAX(CASE WHEN year = 2023 THEN value END),
                1
            ) AS access_2023,

            ROUND(
                MAX(CASE WHEN year = 2023 THEN value END)
                -
                MAX(CASE WHEN year = 2010 THEN value END),
                1
            ) AS improvement

        FROM clean_electricity_access
        GROUP BY country
        ORDER BY improvement DESC
        """
    ).fetchall()


def validate_average_improvement(connection):

    return connection.execute(
        """
        SELECT ROUND(
            AVG(access_2023 - access_2010),
            2
        )
        FROM (
            SELECT
                country,
                MAX(CASE WHEN year = 2010 THEN value END)
                    AS access_2010,
                MAX(CASE WHEN year = 2023 THEN value END)
                    AS access_2023
            FROM clean_electricity_access
            GROUP BY country
        )
        """
    ).fetchone()


def validate_annual_average(connection):

    return connection.execute(
        """
        SELECT
            year,
            ROUND(AVG(value), 2) AS group_average
        FROM clean_electricity_access
        GROUP BY year
        ORDER BY year
        """
    ).fetchall()


def validate_below_average(connection):

    return connection.execute(
        """
        WITH annual_average AS (
            SELECT
                year,
                AVG(value) AS group_average
            FROM clean_electricity_access
            GROUP BY year
        ),

        comparison AS (
            SELECT
                d.country,
                d.year,
                d.value,
                a.group_average
            FROM clean_electricity_access AS d
            JOIN annual_average AS a
                ON d.year = a.year
        )

        SELECT country
        FROM comparison
        GROUP BY country
        HAVING COUNT(*) = SUM(
            CASE
                WHEN value < group_average THEN 1
                ELSE 0
            END
        )
        ORDER BY country
        """
    ).fetchall()


def main():

    connection = get_connection()

    try:

        print("\n========== QUESTION 1: ACCESS IN 2010 ==========")
        for row in validate_2010(connection):
            print(row)

        print("\n========== QUESTION 2: ACCESS IN 2023 ==========")
        for row in validate_2023(connection):
            print(row)

        print("\n========== QUESTION 3: IMPROVEMENT ==========")
        for row in validate_improvement(connection):
            print(row)

        print("\n========== QUESTION 4: AVERAGE IMPROVEMENT ==========")
        print(validate_average_improvement(connection))

        print("\n========== ANNUAL GROUP AVERAGE ==========")
        for row in validate_annual_average(connection):
            print(row)

        print("\n========== BELOW ANNUAL GROUP AVERAGE ==========")
        for row in validate_below_average(connection):
            print(row)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
