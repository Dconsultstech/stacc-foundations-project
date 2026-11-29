-- ============================================================
-- Stacc Foundations Capstone
-- Electricity Access Analysis
-- Study period: 2010-2023
-- ============================================================


-- 1. Dataset coverage

SELECT
    country,
    COUNT(*) AS observations,
    MIN(year) AS first_year,
    MAX(year) AS last_year
FROM clean_electricity_access
GROUP BY country
ORDER BY country;


-- 2. Electricity access at beginning of study period

SELECT
    country,
    year,
    value AS electricity_access
FROM clean_electricity_access
WHERE year = 2010
ORDER BY value DESC;


-- 3. Electricity access at end of study period

SELECT
    country,
    year,
    value AS electricity_access
FROM clean_electricity_access
WHERE year = 2023
ORDER BY value DESC;


-- 4. Improvement between 2010 and 2023

SELECT
    country,

    MAX(
        CASE
            WHEN year = 2010 THEN value
        END
    ) AS access_2010,

    MAX(
        CASE
            WHEN year = 2023 THEN value
        END
    ) AS access_2023,

    MAX(
        CASE
            WHEN year = 2023 THEN value
        END
    )
    -
    MAX(
        CASE
            WHEN year = 2010 THEN value
        END
    ) AS improvement_percentage_points

FROM clean_electricity_access

GROUP BY country

ORDER BY improvement_percentage_points DESC;


-- 5. Average improvement across selected countries

SELECT
    AVG(
        access_2023 - access_2010
    ) AS average_improvement_percentage_points

FROM (
    SELECT
        country,

        MAX(
            CASE
                WHEN year = 2010 THEN value
            END
        ) AS access_2010,

        MAX(
            CASE
                WHEN year = 2023 THEN value
            END
        ) AS access_2023

    FROM clean_electricity_access

    GROUP BY country
) AS country_change;


-- 6. Countries consistently below annual group average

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
),

country_count AS  (
    SELECT 
	country,
    COUNT(*) as counts,
    SUM(
    CASE
		WHEN value < group_average THEN 1 ELSE 0 END) AS value_below_avg
    
    FROM comparison
    GROUP BY country)
SELECT 
    country 
FROM country_count 
WHERE counts = value_below_avg;