# Zippto Night Owl – Project Recovery Pack

This is a reconstructed working copy of the Zippto Night Owl analysis project based on the work and verified results discussed in ChatGPT.

## Important recovery note
The original raw CSV/JSON dataset files are **not included**. They cannot be recreated from analysis results. Put the original files into `data/raw/` before running the scripts.

Required raw files:
- `orders.csv`
- `customers.csv`
- `stores.csv`
- `riders.csv`
- `experiment_assignment.csv`
- `cost_rider_by_hour.csv`
- `cost_sheet.json`

Optional brief/reference files:
- `README.md` (dataset notes)
- `questions.md`

## Setup (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run order
```powershell
python src/01_data_exploration.py
python src/02_quality_diagnostics.py
python src/03_duplicate_check.py
python src/04_clean_data.py
python src/05_prepare_analysis.py
python src/17_randomization_check.py
python src/18_experiment_metrics.py
python src/19_experiment_confidence.py
python src/20_experiment_weekly_trend.py
python src/21_experiment_financial_impact.py
python src/22_hourly_unit_economics.py
python src/23_night_store_cost_allocation.py
python src/24_final_hourly_economics.py
python src/25_city_unit_economics.py
python src/26_cleaning_reconciliation.py
```

The scripts are simple, student-friendly reconstructions. Some earlier exploratory script details may differ from the original versions, but the analysis logic follows the verified methodology documented in the project notes.

## Business definitions
- Time zone: Asia/Kolkata (IST).
- Launch date: 28 September 2026, 00:00 IST.
- Night band: 00:00–03:59 IST (hours 0, 1, 2, 3).
- Analysis for operational performance and contribution uses delivered orders.
- Refund rows are retained for GMV/refund calculations.
- Net revenue = 22% × (GMV − discount) + delivery fee.
- Variable contribution = net revenue − rider cost − packaging cost.
- Packaging cost = ₹7/order.
- Night store fixed cost = ₹2,300 per night-enabled store per calendar night since launch, including store-nights with no orders.

## Project status captured at recovery
M1 data quality report and M3 business answers are drafted in `reports/`.
M2 hourly and city unit-economics scripts are included.
M4 experiment scripts are included.
The dashboard and CFO memo still need to be completed.
