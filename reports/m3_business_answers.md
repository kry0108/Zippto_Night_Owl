# M3 – Business Questions and Answers
## Zippto Night Owl Analysis

### Analysis period
- Launch date: 28 September 2026
- Night hours: 00:00–03:59 IST
- Day/night operational analysis uses delivered orders unless otherwise stated.
- Refund records are included where GMV/refund calculations require them.

### Q1. How many delivered orders are there after cleaning?
**316,981 delivered orders** across the cleaned 16-week dataset.

### Q2. What is net GMV by city since launch?

| City | Net GMV |
|---|---:|
| Bengaluru | ₹3,21,19,888.75 |
| Mumbai | ₹2,91,61,024.59 |
| Gurugram | ₹1,70,13,914.02 |
| Hyderabad | ₹1,68,12,980.89 |

Gross GMV: ₹9,70,03,805.44  
Refunded GMV: ₹1,89,59,997.19  
Net GMV: ₹9,51,07,808.25

Bengaluru has the highest net GMV.

### Q3. What percentage of delivered orders are placed at night?
- Total delivered orders since launch: 173,726
- Night delivered orders: 29,343
- Day delivered orders: 144,383

**16.89%** of delivered orders are night orders.

### Q4. What is AOV at night versus day?

| Period | AOV |
|---|---:|
| Night | ₹475.08 |
| Day | ₹575.30 |

Day AOV is ₹100.22 higher.

### Q5. What is on-time delivery percentage at night versus day?

| Period | On-time delivery |
|---|---:|
| Night | 80.31% |
| Day | 66.58% |

Night is higher by 13.73 percentage points.

### Q6. What is contribution margin per order at night versus day?

| Period | Total contribution | Contribution/order |
|---|---:|---:|
| Day | ₹1,40,30,313.76 | ₹97.17 |
| Night | -₹6,68,313.43 | -₹22.78 |

Night contribution includes ₹2,097,600 fixed store cost, including 16 store-nights with zero orders.

### Q7. Which city has the most negative night contribution per order?

| City | Night contribution/order |
|---|---:|
| Hyderabad | -₹53.96 |
| Gurugram | -₹52.41 |
| Mumbai | -₹10.43 |
| Bengaluru | -₹2.68 |

Hyderabad has the most negative night contribution per order.

### Q8. What percentage of night customers place two or more night orders?
- Night customers: 8,968
- Repeat night customers: 7,687
- Repeat rate: **85.72%**

### Q9. What is refund rate at night versus day?

| Period | Refund rate |
|---|---:|
| Day | 1.63% |
| Night | 3.58% |

Night refund rate is higher.

### Q10. How many duplicate rows were removed?
- Exact duplicate rows: 1,133
- Additional duplicate order-ID rows: 2,569
- Total duplicate rows in the pre-test-filter duplicate diagnostic: 3,702

These diagnostic counts are not the same as the sequential row reductions in the cleaning process.

### Q11. How many raw rows contained UTC timestamps?
102,224 of 340,249 raw rows contained UTC timestamps. All belonged to `legacy_pos`.

### Q12. What was the impact of the free-delivery experiment?

| Metric | Control | Free delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Conversion rate | 21.13% | 21.45% |
| Night orders per assigned user | 0.6375 | 0.7317 |
| AOV | ₹474.72 | ₹475.33 |
| Variable contribution/order | ₹62.01 | ₹37.22 |
| Average contribution/assigned user | ₹39.53 | ₹27.23 |

- Night order frequency lift: 14.79%.
- Conversion difference: +0.32 percentage points; not statistically significant (p = 0.4227).
- Frequency increase: statistically significant (p = 2.23 × 10⁻¹⁰).
- Contribution/order difference: -₹24.80.
- Contribution/assigned-user difference: -₹12.30.
- Estimated total contribution impact for free-delivery group: -₹2,59,463.43.

Free delivery increased night order frequency but reduced contribution. A broad rollout is not recommended in its current form.

### Overall conclusion
Night orders account for 16.89% of delivered orders but lose ₹22.78 per order after fixed store costs. Night customers repeat frequently and night delivery performance is better, but lower AOV, higher refunds and fixed store costs hurt profitability. The free-delivery experiment increased frequency but reduced contribution per assigned user. Test targeted promotions rather than rolling out free delivery broadly.
