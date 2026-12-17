# Methodology and validation

- Read Latin-1 CSV; parse invoice timestamps; preserve unknown customer IDs as missing; replace missing descriptions with Unknown.
- Remove 5,268 exact duplicate rows. Classify remaining lines into positive sales (524,878), negative adjustments (9,251), and other exclusions (2,512). These reconcile to the input count after deduplication.
- Gross sales = sum(quantity × unit price) over eligible positive lines. Net recorded value = gross sales plus eligible negative adjustments. No currency is assumed.
- Average invoice value uses invoice-level sums, not average line value. Market share uses gross sales. Product identity uses stock code; first observed description is illustrative only.
- RFM uses known purchasing customers, recency relative to the day after the final sale, distinct positive-sale invoices, and gross spend. Percentile ranks are rounded upward to scores 1–4, with recency reversed. Sum scores 3–5 low, 6–8 mid, 9–12 high. Ties can produce uneven segments.
- Cohorts use first observed positive purchase month. Count distinct active customers by elapsed calendar month and divide by cohort size. Observed zero cells are zero; future cells are missing. The last month is partial.
- Tests cover duplicate removal, anonymous customer exclusion, invoice counting, and sales/adjustment reconciliation. Results are descriptive, not causal.
