# M1 – Data Quality Report
## Zippto Night Owl Analysis

### Dataset overview
The raw orders dataset contained 340,249 rows across 16 weeks.

### Data quality issues and fixes

| Issue | Rows affected | Cleaning action |
|---|---:|---|
| Exact duplicate rows | 1,133 | Removed exact duplicate records. |
| Duplicate order IDs | 2,569 additional rows after exact duplicate removal, before test filtering | Kept one record per order ID, preferring app when available. |
| Test orders | 917 in raw data; 911 removed during cleaning | Removed test orders; six were already removed as exact duplicates. |
| Inconsistent city names | Multiple spellings | Standardized to Bengaluru, Mumbai, Gurugram and Hyderabad. |
| UTC timestamps | 102,224 | Converted UTC timestamps to IST. |
| Negative GMV refund records | 10,128 initially | Retained for refund and net-GMV calculations. |

Cleaning sequence:
- Original rows: 340,249
- After exact duplicate removal: 339,116
- After test-order removal: 338,205
- After duplicate order-ID removal: 335,647
- Total rows removed: 4,602

### City standardization
- Bengaluru, Bangalore, BLR → Bengaluru
- Mumbai, mumbai, Bombay → Mumbai
- Gurugram, gurugram, Gurgaon → Gurugram
- Hyderabad, hyderabad, Hyd → Hyderabad

### Timestamp cleaning
The app source timestamps were already IST. The legacy_pos source timestamps were UTC and were converted to IST before assigning hour bands and launch periods.

### Refund handling
Refund records have negative GMV and order IDs ending in `-R`. They were retained for GMV/refund calculations and excluded from delivered-order operational metrics.

### Final cleaned dataset
Total rows: 335,647

| Status | Rows |
|---|---:|
| Delivered | 316,981 |
| Refunded | 10,005 |
| Cancelled | 8,661 |
| Total | 335,647 |

| City | Rows |
|---|---:|
| Bengaluru | 113,433 |
| Mumbai | 102,716 |
| Gurugram | 60,086 |
| Hyderabad | 59,412 |

Final checks: zero duplicate order IDs, zero test orders, zero UTC timestamps, and zero missing city values.
