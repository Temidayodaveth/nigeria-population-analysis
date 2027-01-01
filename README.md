# Nigeria Population Analysis (1960–2025)

![Python](https://img.shields.io/badge/Python-Data%20Analysis-blue)
![SQL](https://img.shields.io/badge/SQL-Queries-green)
![Excel](https://img.shields.io/badge/Excel-Analysis-success)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-brightgreen)

A data analysis of **66 years of Nigeria population data (1960–2025)**, using World Bank data, to understand how fast the population is growing, how growth is slowing, and how the working-age share is changing.

## Key findings

- Nigeria's population grew **5.3×** over the period, reaching **237.5 million in 2025**.
- Annual population growth slowed from **3.12% in 1980** to **2.06% in 2025**.
- The working-age share rose to **56.4%**, pointing to a growing labour force and a demographic opportunity — if jobs and skills keep pace.

## Visuals

![Population growth rate decline](visuals/growth_rate_decline.png)

![Population scale](visuals/population_scale.png)

> Charts in this repo are built only from the headline figures stated above. They are illustrative summaries, not a full yearly series. See `data/README-data.md` for source and method.

## Tools used

| Tool | Use |
|---|---|
| Excel | Cleaning, checks, summary tables |
| SQL | Filtering, growth calculations, period comparisons |
| Python (pandas, matplotlib) | Analysis and charts — see `analysis/` |
| Power BI | Dashboard and presentation |

## Repository structure

```text
.
├── README.md
├── adeosun-kehinde-david-cv.pdf
├── analysis/
│   └── nigeria_population_analysis.py
├── sql/
│   └── population_queries.sql
├── data/
│   └── README-data.md
└── visuals/
    ├── growth_rate_decline.png
    └── population_scale.png
```

## How to run the Python analysis

```bash
pip install pandas matplotlib
python analysis/nigeria_population_analysis.py
```

The script expects a World Bank-style CSV (see `data/README-data.md`). If no CSV is present, it runs on the headline figures stated in this README and regenerates the summary charts.

## Data source

World Bank population indicators for Nigeria. Method, indicators and limitations are documented in [`data/README-data.md`](data/README-data.md). No raw dataset is redistributed in this repository.

## Author

**Adeosun Kehinde David** — Data Analyst  
Federal University of Technology and Environmental Sciences (FUTES), Iyin-Ekiti  
Excel · SQL · Python · Power BI

📄 [View my CV](adeosun-kehinde-david-cv.pdf)

## License

MIT — see [LICENSE](LICENSE).


## Connect

- **LinkedIn:** [David Adeosun](https://www.linkedin.com/in/david-adeosun-38557212a)
- **YouTube:** [AI With David](https://www.youtube.com/@AIWithDavidNG)
- **GitHub:** [Temidayodaveth](https://github.com/Temidayodaveth)
- **Email:** [adeosundavid09@gmail.com](mailto:adeosundavid09@gmail.com)
- **Instagram:** [@teemabcoza](https://www.instagram.com/teemabcoza/)
- **X:** [@DavidAdeos78786](https://x.com/DavidAdeos78786)
