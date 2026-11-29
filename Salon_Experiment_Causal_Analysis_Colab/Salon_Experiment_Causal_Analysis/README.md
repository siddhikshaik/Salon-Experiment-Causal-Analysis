# Salon Experiment & Causal Analysis

A reproducible Python project for designing an A/B test and estimating causal impact for a fictional 22-outlet Coimbatore salon chain.

## Important data note
No experiment dataset was attached to the request. This project therefore includes a **synthetic demonstration dataset generator**. Synthetic results are not evidence about a real salon. Replace the generated data with the supplied business records before making a real decision.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python generate_data.py
jupyter notebook salon_experiment_analysis.ipynb
```

The generator creates:
- `data/experiment_appointments.csv` (randomised A/B experiment)
- `data/historical_region_month.csv` (treated/control region pre/post panel)

The notebook covers data quality, service-name mapping, cancellation/no-show handling, sample-size/power analysis, balance, SRM, t-tests, bootstrap CIs, DiD, pre-trend diagnostics, segmentation, regression adjustment and CUPED.

## Expected replacement data
For appointment-level records, map your columns to:
`appointment_id, client_id, outlet_id, region, appointment_date, service_name, stylist_id, status, revenue, treatment, pre_period_revenue, customer_segment`.
For walk-ins, use a stable `visit_id` even when `client_id` is missing. Do not discard walk-ins from revenue/visit metrics. Retention requires an identifiable client; report it separately for identifiable clients and disclose the coverage rate.

## Definitions and cautions
- A cancelled booking is not automatically a no-show. A no-show is a customer who failed to attend without a valid cancellation/reschedule according to the business rule.
- Primary metric in the example is 30-day repeat-visit rate among eligible, identifiable clients. Revenue per visit and no-show rate are secondary outcomes; select one primary metric before launch.
- Randomise at customer level where possible to prevent contamination across visits. If the initiative is outlet-wide, randomise outlets/regions and account for clustering in power calculations and inference.
- Avoid interpreting a non-significant result as proof of no effect. Use confidence intervals and a pre-specified minimum practically important effect.
- Difference-in-Differences depends on parallel trends, no differential concurrent shocks, stable composition, and no spillovers. A non-significant pre-trend test alone does not prove parallel trends.
- CUPED uses pre-treatment covariates only. Never adjust for post-treatment variables.
