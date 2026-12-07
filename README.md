# Student Performance Data Visualization

## Overview
This project transforms raw student exam records (`StudentsPerformance.csv`) into clear visual charts and a multi-panel dashboard to uncover factors influencing academic achievement. Built as part of the CodeAlpha Data Science Internship (Task 3).

## Tools & Libraries
* **Python**
* **Pandas** (Data loading, cleaning, and feature aggregation)
* **Matplotlib & Seaborn** (Statistical plotting and dashboard layout)

## Generated Visualizations
All visual outputs are saved in the `visualizations/` directory:
1. `1_average_scores_by_subject.png` – Compares mean scores across Math, Reading, and Writing.
2. `2_test_prep_impact.png` – Evaluates score distributions between students who completed a test preparation course and those who did not.
3. `3_gender_performance.png` – Breaks down subject performance by gender.
4. `4_math_vs_reading.png` – Illustrates the linear correlation between Math and Reading scores.
5. `5_full_dashboard.png` – A combined 2x2 summary dashboard presenting all key findings in a single view.

## Key Insights
* **Test Preparation Matters:** Students who completed the test preparation course achieved noticeably higher median and overall average scores than those who did not.
* **Subject Trends:** Reading and Writing show slightly higher overall averages compared to Math, with female students scoring higher in Reading and Writing while male students lead slightly in Math.
* **Strong Subject Correlation:** Math and Reading scores exhibit a strong positive linear relationship—students performing well in one subject consistently perform well in the other.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt