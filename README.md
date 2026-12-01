# Electricity Access in Selected African Countries (2010–2023)

## Question

How has access to electricity changed across selected African countries between 2010 and 2023, and which countries recorded the greatest and least improvements??

This project investigates electricity-access trends in seven African countries using publicly available World Bank data.

## Data

**Source:** [World Bank Indicators API](https://api.worldbank.org/)

**Indicator:** Access to electricity (% of population)

**Indicator code:** `EG.ELC.ACCS.ZS`

**Countries covered:**
- Nigeria
- Ghana
- Kenya
- Rwanda
- Ethiopia
- Senegal
- South Africa

**Study period:** 2010 – 2023

The dataset contains 98 observations, representing seven countries across 14 years.

The project retrieves the data through the World Bank API, saves the raw response, cleans and validates the records, and prepares the resulting dataset for SQL analysis.

## Findings

The analysis identified the following changes in electricity access:

| Country | 2010 (%) | 2023 (%) | Improvement (percentage points) |
|---|---:|---:|---:|
| Kenya | 19.2 | 76.2 | 57.0 |
| Rwanda | 9.7 | 63.9 | 54.2 |
| Ethiopia | 25.5 | 55.4 | 29.9 |
| Ghana | 64.2 | 89.5 | 25.3 |
| Senegal | 56.5 | 74.2 | 17.7 |
| Nigeria | 48.0 | 61.2 | 13.2 |
| South Africa | 82.8 | 87.7 | 4.9 |

Key observations:

- Kenya recorded the greatest improvement at 57.0 percentage points.
- Rwanda recorded the second-largest improvement at 54.2 percentage points.
- South Africa recorded the smallest improvement at 4.9 percentage points.
- The average improvement across the seven countries was approximately 28.89 percentage points.
- Ethiopia and Rwanda remained below the annual group average throughout the study period.

Detailed findings are available in [`analysis/findings.md`](analysis/findings.md).

## Reproduce

### Requirements

- Python 3.12 or later
- Git
- Bash-compatible terminal
- Internet connection for retrieving data from the World Bank API

### Installation

Clone the repository:

```bash
git clone https://github.com/DavidBalogun1010/stacc-foundations-project.git
cd stacc-foundations-project
```

Create and activate a virtual environment:

```bash
python -m venv .stacc_env
```

On Windows Git Bash:

```bash
source .stacc_env/Scripts/activate
```

On Linux or macOS:

```bash
source .stacc_env/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Run the project

Execute the complete pipeline:

```bash
bash run.sh
```

The script runs the following stages:

1. Retrieves electricity-access data from the World Bank API.
2. Cleans and validates the retrieved dataset.
3. Executes the SQL analysis using DuckDB.
4. Runs the automated tests using Pytest.

The pipeline is designed to execute the project from data retrieval through analysis and testing.

## Limitations

This investigation describes changes in electricity access but does not establish the causes of those changes.

The analysis covers only seven selected African countries and should not be interpreted as representative of the entire continent.

The indicator measures the percentage of the population with access to electricity. It does not measure electricity affordability, reliability, quality, or the duration of supply.

The findings are descriptive and do not establish causal relationships.

Further details are documented in [`analysis/findings.md`](analysis/findings.md).

## Live

The project uses the World Bank Indicators API as its live data source.

[View the World Bank API response for the selected countries and study period](https://api.worldbank.org/v2/country/NGA%3BGHA%3BKEN%3BRWA%3BETH%3BSEN%3BZAF/indicator/EG.ELC.ACCS.ZS?date=2010%3A2023&format=json&per_page=1000)

## Walkthrough

**Project demonstration:** https://api.worldbank.org/v2/country/NGA%3BGHA%3BKEN%3BRWA%3BETH%3BSEN%3BZAF/indicator/EG.ELC.ACCS.ZS?date=2010%3A2023&format=json&per_page=1000
Not available at the moment..

The demonstration should explain the research question, data source, project structure, execution of the pipeline, SQL analysis, test results, and key findings.

## Project Documentation

- [`analysis/findings.md`](analysis/findings.md) – Research findings and limitations.
- [`analysis/reproduction_checks.md`](analysis/reproduction_checks.md) – Guided and independent reproduction checks.
- [`AI_USE.md`](AI_USE.md) – Documentation of AI assistance and verification.
- [`sql/analysis.sql`](sql/analysis.sql) – SQL analysis queries.
- [`run.sh`](run.sh) – Complete project execution script.

