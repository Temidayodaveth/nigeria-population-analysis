-- Nigeria Population Analysis (1960-2025) — SQL queries
-- Assumes a table loaded from World Bank indicators:
--   nigeria_population(year, population, growth_rate_pct, working_age_share_pct)
-- Indicators: SP.POP.TOTL, SP.POP.GROW, SP.POP.1564.TO.ZS

-- 1. Full series, oldest to newest
SELECT year, population, growth_rate_pct, working_age_share_pct
FROM nigeria_population
ORDER BY year;

-- 2. Start vs end: growth multiple over the period
SELECT
    MIN(year) AS start_year,
    MAX(year) AS end_year,
    (SELECT population FROM nigeria_population ORDER BY year ASC  LIMIT 1) AS start_population,
    (SELECT population FROM nigeria_population ORDER BY year DESC LIMIT 1) AS end_population,
    (SELECT population FROM nigeria_population ORDER BY year DESC LIMIT 1) * 1.0
        / (SELECT population FROM nigeria_population ORDER BY year ASC LIMIT 1) AS growth_multiple
FROM nigeria_population;

-- 3. Growth rate in benchmark years (e.g. 1980 vs 2025)
SELECT year, growth_rate_pct
FROM nigeria_population
WHERE year IN (1980, 2025)
ORDER BY year;

-- 4. Peak growth year
SELECT year, growth_rate_pct
FROM nigeria_population
ORDER BY growth_rate_pct DESC
LIMIT 1;

-- 5. Decade averages
SELECT
    (year / 10) * 10 AS decade,
    ROUND(AVG(population)) AS avg_population,
    ROUND(AVG(growth_rate_pct), 2) AS avg_growth_rate_pct,
    ROUND(AVG(working_age_share_pct), 1) AS avg_working_age_share_pct
FROM nigeria_population
GROUP BY decade
ORDER BY decade;

-- 6. Year-on-year population change
SELECT
    year,
    population,
    population - LAG(population) OVER (ORDER BY year) AS change_vs_previous_year
FROM nigeria_population
ORDER BY year;

-- 7. Latest working-age share
SELECT year, working_age_share_pct
FROM nigeria_population
ORDER BY year DESC
LIMIT 1;
