# AI Usage Documentation

## Prompts

AI tools were used as development and learning assistants during the implementation of this project.

The assistance focused on understanding technical concepts, troubleshooting errors, reviewing code structure, improving SQL queries, and developing automated tests.

The main areas where AI assistance was used include:

1. **Project planning:** Assistance in breaking down the research question into manageable stages, including data ingestion, cleaning, SQL analysis, testing, and documentation.

2. **Data ingestion:** Guidance on working with the World Bank Indicators API, retrieving electricity-access data, handling API responses, and saving raw data in JSON format.

3. **Data cleaning:** Assistance in understanding data validation, handling missing values, removing duplicates, checking data types, and preparing the cleaned CSV dataset.

4. **SQL analysis:** Guidance on developing and reviewing SQL queries for comparing electricity access in 2010 and 2023, calculating percentage-point improvements, determining average improvement, and identifying countries consistently below the annual group average.

5. **Python debugging:** Assistance in troubleshooting Python import errors, DuckDB execution errors, and floating-point precision issues encountered during testing.

6. **Automated testing:** Guidance on writing and improving Pytest tests for ingestion, cleaning, and SQL analysis.

7. **Project reproducibility:** Assistance in configuring the `run.sh` execution script, managing Python dependencies, and troubleshooting GitHub Actions workflow failures.

8. **Documentation:** Assistance in structuring the README, presenting research findings, and documenting project limitations.

## Verification

AI-generated suggestions and code were not accepted without review. They were evaluated against the actual project implementation and tested results.

The following verification steps were performed:

1. **Data source verification:** The World Bank Indicators API was used as the primary data source. The selected indicator, `EG.ELC.ACCS.ZS`, and the study period of 2010–2023 were checked against the retrieved dataset. I personally inspected the World Bank API response and verified the selected indicator, country codes, and study period against the retrieved data.

2. **Dataset validation:** The cleaned dataset was checked for country coverage, year coverage, duplicate country-year records, missing values, invalid electricity-access percentages, and unexpected countries.

3. **SQL verification:** SQL queries were executed using DuckDB, and their outputs were inspected to confirm the 2010 and 2023 access values, country-level improvements, average improvement, annual group averages, and countries below the annual group average.

4. **Independent calculation checks:** The reported improvements were checked by subtracting the 2010 electricity-access values from the corresponding 2023 values. The average improvement was also checked against the country-level results.

5. **Automated testing:** Pytest was used to test the ingestion, cleaning, and SQL analysis components. The final local test run passed all 28 tests.

6. **Pipeline verification:** The complete project was executed using `run.sh` to confirm that data ingestion, cleaning, SQL analysis, and automated testing could run in sequence.

7. **Continuous integration verification:** GitHub Actions successfully executed the complete project pipeline in an Ubuntu environment after dependency installation issues were resolved.

The final research findings were based on the retrieved World Bank data and verified SQL outputs. AI assistance supported development and troubleshooting, while the implementation, review, testing, and interpretation of the results were carried out as part of the project workflow.