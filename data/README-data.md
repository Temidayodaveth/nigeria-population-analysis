# Data — source and method

## Source

World Bank population indicators for Nigeria, 1960–2025 (66 years):

| Indicator | Code | Meaning |
|---|---|---|
| Population, total | `SP.POP.TOTL` | Total population |
| Population growth (annual %) | `SP.POP.GROW` | Annual growth rate |
| Population ages 15–64 (% of total) | `SP.POP.1564.TO.ZS` | Working-age share |

Download from https://data.worldbank.org/country/nigeria and save as
`data/nigeria_population.csv` with columns:

```csv
year,population,growth_rate_pct,working_age_share_pct
```

## Method

1. Export the three indicators for Nigeria, 1960–2025.
2. Clean in Excel: check for missing years, align indicators by year.
3. Analyse in SQL (`sql/population_queries.sql`) and Python
   (`analysis/nigeria_population_analysis.py`).
4. Present in Power BI.

## Headline figures used in this repo

These are the figures stated in the project summary and are the only
numbers used for the charts in `visuals/`:

- Population grew **5.3×** to **237.5 million (2025)**
- Annual growth slowed from **3.12% (1980)** to **2.06% (2025)**
- Working-age share: **56.4%**

## Important note

No raw yearly dataset is included or claimed in this repository, and
no yearly values have been fabricated. The two charts are illustrative
summaries built only from the headline figures above; the 1960 bar in
`population_scale.png` is the arithmetic implication of 237.5M ÷ 5.3
and is labelled as such. Add the downloaded World Bank CSV to run the
full yearly analysis.
