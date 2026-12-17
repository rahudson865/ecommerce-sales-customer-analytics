# E-Commerce Sales & Customer Analytics
**Reese (Reezy) Hudson** | Python · Pandas · Streamlit · Matplotlib

## Business problem
Retail decision-makers need reliable sales measures, product and market rankings, and customer retention insights. This project extends a DATA 202 Module 12 project completed April 27, 2026, from exploratory visualizations and dashboard mockups into a reproducible analytics pipeline and interactive dashboard.

## Results
The supplied 541,909 line items yield 524,878 positive sales lines after deduplication and eligibility filtering. Gross sales total 10,642,110.80 in unspecified currency units; negative adjustments total −893,979.73, giving a net recorded value of 9,748,131.07 under the stated scope. There are 19,960 positive-sale invoices and 4,338 known purchasing customers. The United Kingdom accounts for 84.59% of gross sales. Anonymous transactions contribute 16.49% of gross sales and remain included in sales metrics but not customer segmentation.

![Monthly sales](visualizations/monthly_sales.png)
![Market concentration](visualizations/markets.png)
![Cohort retention](visualizations/retention.png)
![RFM segments](visualizations/segments.png)

## Run locally
Use Python 3.10+ and place the original course-provided `EcommerceData.csv` in `data/`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
python -m pytest -q
streamlit run app.py
```

## Architecture
CSV → validation and deduplication → positive sales / negative adjustments → invoice, product, market and customer aggregates → charts, JSON metrics and Streamlit dashboard.

## Methodology
Gross sales are positive-quantity, positive-price, non-cancelled lines. Negative adjustments are negative-quantity, positive-price lines regardless of cancellation flag. Net recorded value is their sum, not audited accounting revenue. Other records are excluded. Exact duplicate rows are removed as in the original assignment; identical legitimate lines could be lost. Invoice totals are grouped by invoice ID. Product aggregation uses stock codes rather than descriptions; administrative codes may remain. RFM scores use relative percentile ranks with four score levels and equal weighting. Cohorts are based on first observed purchase month, not necessarily acquisition. Retention is the fraction of each cohort purchasing in a subsequent calendar month; unobserved future months remain blank. See [methodology](docs/methodology.md) and [data dictionary](docs/data_dictionary.md).

## Repository contents
`analysis.py` implements reusable transformations and chart generation; `app.py` provides interactive market filtering; `docs/results.json` records measured results; `tests/` contains regression checks; `notebooks/` provides a walkthrough; `visualizations/` contains seven aggregate charts.

## Limitations and attribution
Original coursework: DATA 202, Module 12 Project 4, April 2026. The course-provided dataset has unverified provenance, currency, and redistribution rights; raw data and original report are not distributed. December 2011 ends on the ninth day and is incomplete. Missing customer IDs limit customer-level inference. Negative adjustments are not matched to original invoices. No profit, causality, or future retention claims are made. The batch pipeline and three tests were executed; the Streamlit interface and notebook were not independently executed in a browser/kernel.
