# M3 – Query and Analysis Evidence

The project uses Python and pandas for analysis. The following documents the logic used to answer the 12 business questions. These are Python data-analysis operations, not SQL queries.

## Q1. Total delivered orders across 16 weeks
**Script:** src/06_business_answers.py  
Filter: all cleaned analysis records with status DELIVERED. Count order IDs across the full analysis period.

**Result:** 316,981 delivered orders.

## Q2. Net GMV by city since launch
**Script:** src/06_business_answers.py  
Filter since_launch = True and status in DELIVERED or REFUNDED. Standardize city names, group by city and sum GMV. Net GMV is gross delivered GMV less refunded GMV.

**Result:** Bengaluru Rs 32,119,888.75; Mumbai Rs 29,161,024.59; Gurugram Rs 17,013,914.02; Hyderabad Rs 16,812,980.89. Total net GMV Rs 95,107,808.25.

## Q3. Night share of orders
**Script:** src/06_business_answers.py  
Filter since launch and DELIVERED. Count Night and Day orders using the hour-band classification. Divide Night orders by all delivered orders.

**Result:** 29,343 Night orders out of 173,726 delivered orders; 16.89%.

## Q4. Night versus Day AOV
**Script:** src/06_business_answers.py  
Filter since launch and DELIVERED. Group by hour_band and calculate average GMV.

**Result:** Night Rs 475.08; Day Rs 575.30.

## Q5. Night versus Day on-time delivery
**Script:** src/06_business_answers.py  
Filter since launch and DELIVERED. Calculate the percentage where delivered_minutes is less than or equal to promised_minutes, grouped by hour_band.

**Result:** Night 80.31%; Day 66.58%.

## Q6. Night versus Day contribution margin
**Scripts:** src/22_hourly_unit_economics.py, src/23_night_store_cost_allocation.py, src/24_final_hourly_economics.py  
Calculate net revenue using goods margin and delivery fee. Subtract rider and packaging costs. Calculate fixed store costs for each night-enabled store and calendar night, including zero-order store-nights. Deduct night store costs from Night contribution.

**Result:** Day Rs 97.17 per order; Night -Rs 22.78 per order. Fixed night store cost Rs 20,97,600, including Rs 36,800 from zero-order store-nights.

## Q7. City with the lowest Night contribution per order
**Script:** src/25_city_unit_economics.py  
Group delivered orders since launch by city and hour_band. Calculate variable contribution, allocate fixed night store costs by city and calculate final contribution per order.

**Result:** Hyderabad, -Rs 53.96 per order.

## Q8. Night repeat customer rate
**Script:** src/06_business_answers.py  
Filter Night delivered orders since launch. Group by customer_id, count night orders and calculate the percentage of customers with at least two night orders.

**Result:** 7,687 repeat customers out of 8,968; 85.72%.

## Q9. Night versus Day refund rate
**Script:** src/06_business_answers.py  
Use delivered and refunded orders since launch. Group by hour_band. Divide absolute refunded GMV by positive delivered GMV plus absolute refunded GMV.

**Result:** Night 3.58%; Day 1.63%.

## Q10. Duplicate rows removed
**Scripts:** src/02_quality_diagnostics.py, src/26_cleaning_reconciliation.py  
Use duplicated() to identify exact duplicate rows and duplicate order IDs. The diagnostic duplicate-row calculation and sequential cleaning calculation are reported separately.

**Result:** 3,702 rows in the duplicate diagnostic calculation. Sequential cleaning removed 4,602 rows in total, including test orders.

## Q11. Raw UTC timestamp rows
**Script:** src/02_quality_diagnostics.py  
Read raw orders and count created_at values ending in Z. Also group the UTC indicator by source_system.

**Result:** 102,224 UTC timestamp rows.

## Q12. Free delivery experiment night orders per assigned user
**Scripts:** src/17_randomization_check.py through src/21_experiment_financial_impact.py  
Join experiment assignments to orders by customer_id. Retain eligible delivered Night orders placed on or after assignment. Count Night orders by assigned user, including users with zero orders, and compare group averages. Use statistical tests and confidence intervals for experiment outcomes.

**Result:** Control 0.6375; Free delivery 0.7317 Night orders per assigned user. Lift 14.79%. Contribution per assigned user decreased by Rs 12.30 in the free-delivery group.

---
All results are based on the project's cleaned data and documented business definitions.
