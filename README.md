# \# Zippto Night Owl – Night-Time Quick Commerce Analysis

# 

# \## Project Overview

# 

# Zippto Night Owl is a data analytics project focused on understanding night-time order demand, operational performance, and profitability in a quick-commerce business.

# 

# The project analyzes 340K+ order records across four cities to compare Day and Night performance, evaluate city-level unit economics, and measure the impact of a free-delivery experiment.

# 

# \## Business Questions

# 

# \- How does night-time order performance compare with daytime?

# \- Which cities have profitable or loss-making night operations?

# \- What is the contribution per order after variable and fixed costs?

# \- Does free delivery improve customer activity and profitability?

# \- Should the business expand night-time operations or offer free delivery broadly?

# 

# \## Tools and Technologies

# 

# \- Python

# \- Pandas and NumPy

# \- SciPy

# \- SQL

# \- Jupyter Notebook

# \- Streamlit

# \- Git and GitHub

# 

# \## Project Structure

# 

# ```text

# Zippto\_Night\_Owl/

# │

# ├── dashboard/

# │   └── app.py

# │

# ├── data/

# │   ├── raw/

# │   └── processed/

# │

# ├── notebooks/

# │   └── zippto\_night\_owl\_analysis.ipynb

# │

# ├── reports/

# │   ├── m1\_data\_quality.md

# │   ├── m3\_business\_answers.md

# │   ├── m3\_query\_evidence.md

# │   ├── m4\_experiment\_readout.md

# │   ├── m6\_cfo\_memo.md

# │   ├── m7\_ai\_judgment.md

# │   └── Zippto\_Night\_Owl\_Final\_Report.pdf

# │

# ├── sql/

# ├── src/

# ├── requirements.txt

# └── README.md

# ```

# 

# \## Key Findings

# 

# \- Analyzed 340,249 raw order records and prepared 335,647 cleaned records.

# \- Night orders represented 16.89% of delivered orders since launch.

# \- Day contribution was approximately ₹97.17 per order.

# \- Night contribution after fixed store costs was approximately -₹22.78 per order.

# \- Hyderabad had the weakest night contribution at approximately -₹53.96 per order.

# \- Night customers had an 85.72% repeat-customer rate.

# \- Free delivery increased night-order frequency by 14.79%.

# \- However, free delivery reduced contribution per assigned user by approximately ₹12.30.

# 

# \## Business Recommendation

# 

# A broad free-delivery rollout is not recommended because the increase in order frequency did not translate into better contribution.

# 

# The business should consider targeted promotions, improve night-time operating costs, and focus on weaker-performing cities.

# 

# \## Dashboard

# 

# Interactive Streamlit dashboard:

# 

# https://zippto-night-owl-01.streamlit.app/

# 

# \## Analysis Notebook

# 

# The Jupyter notebook contains the main analysis, business metrics, city-level profitability, repeat-customer analysis, and experiment evaluation.

# 

# Location: `notebooks/zippto\_night\_owl\_analysis.ipynb`

# 

# \## Reports

# 

# The `reports/` folder contains detailed data-quality findings, business answers, query evidence, experiment results, a CFO memo, and AI judgment documentation.

# 

# The combined final report is available as:

# 

# `reports/Zippto\_Night\_Owl\_Final\_Report.pdf`

# 

# \## Setup

# 

# Create and activate a virtual environment:

# 

# ```powershell

# python -m venv .venv

# .\\.venv\\Scripts\\Activate.ps1

# python -m pip install -r requirements.txt

# ```

# 

# \## Data Availability

# 

# The complete original source dataset is not included in the public repository. Some processed analysis files and the experiment assignment file are included.

# 

# To reproduce the full cleaning and analysis pipeline, place the required original source files in `data/raw/`:

# 

# \- orders.csv

# \- customers.csv

# \- stores.csv

# \- riders.csv

# \- experiment\_assignment.csv

# \- cost\_rider\_by\_hour.csv

# \- cost\_sheet.json

# 

# \## Author

# 

# \*\*Khushboo Yadav\*\*

# 

# India AI Open – Data Analyst (Gen AI) Build

# 



