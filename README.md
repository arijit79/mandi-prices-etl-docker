# Mandi Crop Price ETL and Farmer Realisation Analysis

## Overview

This is a learning portfolio project by Arijit Majumder, MBA Data Analytics graduate and fresher Data Analyst.
Industry: Agriculture. Primary tool: Dockerised Python ETL. Dashboard font: Rockwell style slab serif.

Business question: Which crops and mandi regions realise prices above support levels most often?

## Data honesty note

The dataset is clearly labelled realistic synthetic data generated for learning.
It is not internal company data and it does not claim any real company performance.
Every insight below was computed from the included cleaned CSV with 4,020 records.

## Dashboard

![Dashboard](dashboard.png)

The dashboard uses a company inspired colour theme, KPI cards, a category bar chart,
a monthly trend, an outcome rate chart and a scatter view. It is not a plain white template.

## Key insights

| Metric | Value | Business meaning |
|---|---|---|
| Records analysed | 4,020 | Enough rows to compare categories and months with stable averages |
| Total price per quintal inr | 1.81 crore INR | Overall scale of the analysed activity |
| Average price per quintal inr | 4,499 INR | Typical value before skew is considered |
| Median price per quintal inr | 4,284 INR | Midpoint record, useful beside the mean |
| Average arrivals quintal | 914.7 | Operating level of the secondary driver |
| Price Above Msp rate | 43.1% | Share of records reaching the tracked outcome |
| Top category | Soybean | Largest contributor at 20.9% of total value |
| Top segment | Punjab | Largest segment at 20.8% of total value |
| Peak month | December 2025 | Highest monthly total at 17.65 lakh INR |
| Correlation, value with secondary metric | 0.41 | Direction and strength of association, not causation |
| Average rating | 4.00 out of 5 | Experience quality signal in the synthetic records |

## Category summary

| Crop | Records | Total value | Outcome rate |
|---|---|---|---|
| Soybean | 612 | 37.74 lakh INR | 50.7% |
| Potato | 622 | 35.03 lakh INR | 41.8% |
| Tomato | 655 | 32.57 lakh INR | 45.6% |
| Wheat | 967 | 29.12 lakh INR | 39.7% |
| Onion | 594 | 25.09 lakh INR | 41.1% |
| Paddy | 570 | 21.33 lakh INR | 41.1% |

## Segment summary

| Mandi Region | Records | Total value | Outcome rate |
|---|---|---|---|
| Punjab | 843 | 37.56 lakh INR | 44.7% |
| West Bengal | 802 | 36.47 lakh INR | 42.6% |
| Maharashtra | 805 | 36.31 lakh INR | 43.4% |
| Uttar Pradesh | 789 | 35.38 lakh INR | 42.8% |
| Madhya Pradesh | 781 | 35.15 lakh INR | 41.6% |

## Process, step by step

1. Framed the business question before touching the data, so every chart answers a decision.
2. Generated clearly labelled synthetic records with a fixed random seed for reproducibility.
3. Checked missing values, duplicates, date range and numeric ranges after generation.
4. Standardised category and segment labels so grouping does not split the same label twice.
5. Created the cleaned CSV with one row per record and typed columns for price_per_quintal_inr, arrivals_quintal and price_above_msp.
6. Aggregated by crop to compare volume, total value, average value and outcome rate together.
7. Aggregated by mandi_region to see whether segment mix explains category differences.
8. Built a monthly trend to separate steady movement from one month spikes.
9. Compared mean with median to spot skew from large records.
10. Measured correlation between price_per_quintal_inr and arrivals_quintal and treated it as association, not proof of cause.
11. Ranked categories and segments so recommendations start where impact is largest.
12. Designed the dashboard with KPI cards first, then category, trend, outcome and scatter views.
13. Used Rockwell style slab serif on the dashboard so this project has its own visual identity.
14. Wrote findings only from numbers computed in the included data file.
15. Added limitations and a short interview explanation so the work can be defended honestly.

## Findings and recommendations

### Finding 1: Soybean leads on total value

It contributes 37.74 lakh INR, which is 20.9% of the total across 4,020 records.

Recommendation: Protect the drivers behind this category first, because small percentage gains here move the overall number most.

### Finding 2: Soybean has the strongest outcome rate

Its price above msp rate is 50.7%, against 39.7% for Wheat.

Recommendation: Study what differs in process, mix and timing before copying the playbook to weaker categories.

### Finding 3: Punjab is the largest segment

It accounts for 20.8% of total value.

Recommendation: Segment level targets should reflect this weight instead of treating every segment as equal.

### Finding 4: Peak month was December 2025

Monthly value reached 17.65 lakh INR in that month.

Recommendation: Check whether seasonality, campaigns or supply explain the peak before forecasting it forward.

### Finding 5: Average value sits above the median

Mean is 4,499 INR and median is 4,284 INR, so larger records pull the average up.

Recommendation: Report median beside mean in reviews so a few large records do not hide the typical experience.

### Finding 6: Secondary metric moves with value, correlation 0.41

Average arrivals quintal is 914.7 across the dataset.

Recommendation: Treat this as association only. Test changes on a small cohort before claiming cause and effect.

### Finding 7: Overall outcome rate is 43.1%

Average rating is 4.00 out of 5 in the synthetic records.

Recommendation: Set the next improvement target from the best category rate, then track weekly with the same definition.

## Files

| File | Purpose |
|---|---|
| README.md | Project file described in the run section |
| dashboard.png | Project file described in the run section |
| data/mandi_prices_etl_docker_cleaned.csv | Project file described in the run section |
| linkedin_draft.md | Project file described in the run section |
| analysis.py | Project file described in the run section |
| Dockerfile | Project file described in the run section |
| docker-compose.yml | Project file described in the run section |
| .dockerignore | Project file described in the run section |
| requirements.txt | Project file described in the run section |
| etl/etl.py | Project file described in the run section |
| dashboard_app/app.py | Project file described in the run section |

## How to run or recreate

1. Open the cleaned CSV in the data folder and confirm the column names.
2. Recreate the KPI cards from the key insights table definitions.
3. Build the category bar chart, monthly trend, outcome rate chart and scatter view in that order.
4. Apply the colour theme and the Rockwell style slab serif font family used on dashboard.png.
5. For SQL files, load the CSV into a table named records and run queries in order.
6. For Excel files, start on the Summary sheet, then inspect Data and Formulas Used.
7. For the Docker project, run docker compose up from the project folder, then open localhost port 8501.
8. Containers were not claimed as run during creation. The compose file is provided for local verification.

## Skills demonstrated

1. Business question framing for agriculture analytics.
2. Data cleaning and typed CSV preparation.
3. Aggregation by category, segment and month.
4. KPI definition with mean, median, share and outcome rate.
5. Correlation reading with honest causation limits.
6. Dashboard storytelling with colour, hierarchy and a distinct font.
7. Tool specific work in Dockerised Python ETL.
8. Recommendation writing tied to computed evidence.

## What I learned

1. Averages need medians beside them when large records skew the mean.
2. Category rank changes when volume, value and outcome rate are read together.
3. Monthly peaks need a seasonality check before they become forecasts.
4. A dashboard reads faster when KPI cards answer scale before charts explain mix.
5. Honest synthetic data labelling keeps a learning portfolio credible in interviews.

## Limitations

1. Synthetic data cannot prove real customer or company behaviour.
2. No cost, margin or competitor data is included, so profit conclusions are out of scope.
3. Correlation in this file does not establish cause and effect.
4. Category effects were built into generation, so real data may rank categories differently.
5. The next version should use a public dataset with a cited source and refresh the findings.

## Sixty second interview explanation

I built this agriculture project to answer one question: Which crops and mandi regions realise prices above support levels most often?
I prepared 4,020 clearly labelled synthetic records, cleaned them into one typed table,
then compared category, segment and monthly views. The headline result is that
Soybean contributes 20.9% of total value, while
Soybean reaches a 50.7% outcome rate.
I used Dockerised Python ETL for the analysis layer and designed the dashboard in Rockwell style slab serif
so the story is readable in under a minute. My recommendation is to protect the
leading category, learn from the best outcome rate, and test changes on a small
cohort before scaling, because correlation here is not proof of causation.

## Author

Arijit Majumder, fresher Data Analyst. Strongest tools: Power BI, Advanced Excel and SQL.
