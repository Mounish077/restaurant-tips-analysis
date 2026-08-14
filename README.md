# Restaurant Tips Data Analysis

A Python-based data analysis project that explores restaurant billing and tipping patterns using the Seaborn `tips` dataset.

## Project Overview

This project demonstrates a basic data analysis workflow using Python. It loads restaurant transaction data, explores the dataset, checks data quality, removes duplicate and missing records, analyzes tipping patterns, and creates visualizations to communicate the results.

## Objectives

- Explore the restaurant tips dataset.
- Understand the structure and statistical properties of the data.
- Identify missing values and duplicate records.
- Clean the dataset before analysis.
- Analyze tipping patterns across different days and meal times.
- Study the relationship between total bills and tips.
- Generate visualizations to present the findings.

## Dataset

The project uses the built-in Seaborn `tips` dataset.

The original dataset contains 244 records and 7 columns:

| Column | Description |
|---|---|
| `total_bill` | Total restaurant bill |
| `tip` | Tip amount |
| `sex` | Customer gender |
| `smoker` | Smoking status |
| `day` | Day of the week |
| `time` | Lunch or Dinner |
| `size` | Number of people at the table |

## Data Cleaning

- Original records: 244
- Duplicate records: 1
- Missing values: 0
- Final clean records: 243

## Technologies Used

- Python
- Pandas
- Seaborn
- Matplotlib

## Analysis Performed

1. Dataset exploration
2. Summary statistics
3. Missing-value analysis
4. Duplicate detection
5. Data cleaning
6. Average tip percentage analysis
7. Average tip analysis by day
8. Lunch vs Dinner comparison
9. Total bill vs tip relationship

## Visualizations

### Total Bill Distribution

![Total Bill Distribution](visualizations/total_bill_distribution.png)

### Average Tip by Day

![Average Tip by Day](visualizations/average_tip_by_day.png)

### Total Bill vs Tip

![Total Bill vs Tip](visualizations/total_bill_vs_tip.png)

### Tip by Meal Time

![Tip by Meal Time](visualizations/tip_by_meal_time.png)

## Key Insights

- The average tip is approximately **16.1%** of the total bill.
- Dinner has a higher average tip than lunch.
- Sunday has the highest average tip among the days.
- Total bill and tip have a strong positive relationship.

## Project Structure

```text
restaurant-tips-analysis/
│
├── visualizations/
│   ├── average_tip_by_day.png
│   ├── tip_by_meal_time.png
│   ├── total_bill_distribution.png
│   └── total_bill_vs_tip.png
│
├── .gitignore
├── README.md
├── requirements.txt
└── tips_analysis.py