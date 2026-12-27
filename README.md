# Zippto Night Owl

## About the Project

Zippto Night Owl is a data analysis project based on quick-commerce orders. The main aim is to understand how night orders perform compared to day orders and whether night-time operations are profitable.

I worked on cleaning the order data, analyzing business metrics, comparing four cities, and studying a free-delivery experiment.

## Tools Used

- Python
- Pandas
- NumPy
- SciPy
- SQL
- Jupyter Notebook
- Streamlit

## Project Structure

```text
Zippto_Night_Owl/
│
├── dashboard/       # Streamlit dashboard
├── data/            # Raw and processed data
├── notebooks/       # Jupyter analysis
├── reports/         # Project reports
├── sql/             # SQL files
├── src/             # Python analysis scripts
├── requirements.txt
└── README.md
```

## Work Done

1. Checked missing values, duplicate records, and data quality issues.
2. Cleaned the order data and prepared it for analysis.
3. Compared day and night orders.
4. Calculated revenue and contribution after costs.
5. Compared night performance across four cities.
6. Analyzed repeat night customers.
7. Evaluated the free-delivery experiment using statistical tests.

## Key Results

| Metric | Result |
|---|---:|
| Raw orders | 340,249 |
| Cleaned orders | 335,647 |
| Night order share | 16.89% |
| Day contribution per order | ₹97.17 |
| Night contribution per order | -₹22.78 |
| Repeat night customers | 85.72% |

The free-delivery experiment increased night-order frequency by 14.79%, but contribution per assigned user decreased by approximately ₹12.30.

Based on this analysis, I would not recommend offering free delivery to all customers. Targeted offers and better cost control should be tested first.

## Dashboard

[Open the Live Streamlit Dashboard](https://zippto-night-owl-01.streamlit.app/)

## Jupyter Notebook

`notebooks/zippto_night_owl_analysis.ipynb`

The notebook contains the main analysis, including city-level profitability, repeat customers, and experiment results.

## Reports

The `reports/` folder contains the detailed analysis, experiment results, CFO memo, and AI judgment report.

**Combined report:** `reports/Zippto_Night_Owl_Final_Report.pdf`

## Data

The complete original raw dataset is not included in this repository. Some processed data files and the experiment assignment file are available.

## How to Run

Install the required packages:

```powershell
python -m pip install -r requirements.txt
```

Start the dashboard:

```powershell
streamlit run dashboard/app.py
```

## Author

**Khushboo Yadav**

India AI Open – Data Analyst (Gen AI) Build
