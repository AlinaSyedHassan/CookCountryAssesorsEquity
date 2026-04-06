
Readme · MD
Copy
<img width="604" height="609" alt="Screenshot 2026-04-06 at 2 16 33 PM" src="https://github.com/user-attachments/assets/015e0c35-d2ac-42db-9ef6-785fa0445c1b" />


# Cook County Property Tax Appeals Dashboard

An interactive visualization exploring whether the commercial appeals process is offsetting equity gains from the Cook County Assessor's Office reformed assessment model.

## Background

Since 2018, the Cook County Assessor's Office under Fritz Kaegi has overhauled its residential assessment model to correct longstanding racial and socioeconomic disparities in property valuation. But the assessment is only the first step — property owners can appeal their assessed values to the Board of Review, and the outcomes of that process tell a different story.

This project asks: **who files appeals, who wins, and how much do they gain?**

## Key Findings

- Commercial property owners win appeals at nearly **double the rate** of residential filers (~40% vs ~20%)
- When commercial appeals succeed, the average reduction is **$150,000+** compared to ~$6,500 for residential
- A small number of specialist tax attorneys account for **billions** in total assessed-value reductions
- These patterns persist even after the Kaegi administration's 2021 reforms

## Data Source

[Cook County Assessor – Appeals dataset](https://datacatalog.cookcountyil.gov) — 2.5M rows covering tax years 1999–2025, published by the Cook County Assessor's Office.

## Usage

The dashboard is a single self-contained HTML file. No server, no dependencies, no setup.

```
open dashboard.html
```

Or just double-click it. Opens in any modern browser.

## Files

```
dashboard.html   # Interactive visualization (open this)
explore.py       # Exploratory analysis script used to generate findings
```

## Running the Analysis

If you want to reproduce the findings from the raw data:

1. Download the Appeals dataset from the Cook County Open Data Portal as a CSV
2. Rename it `Assessor_-_Appeals_20260221.csv` (or update the filename in the script)
3. Run:

```bash
pip install pandas
python explore.py
```

## Related Work

- [CCAO Data Department](https://github.com/ccao-data) — the open source team whose work inspired this project
- [ptaxsim](https://github.com/ccao-data/ptaxsim) — R package for counterfactual Cook County property tax analysis
- [ProPublica: The Tax Divide](https://www.propublica.org/series/the-tax-divide) — investigative reporting on Cook County assessment inequity

## Author

Alina Hassan
