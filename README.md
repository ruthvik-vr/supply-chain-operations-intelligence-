# SUPPLY CHAIN & OPERATIONS INTELLIGENCE PLATFORM
### An End-to-End Data Analytics and Predictive Intelligence Project

**Project Category:** Supply Chain Analytics | Operations Analytics | Business Intelligence | Predictive Analytics

**Technology Stack:** Python, Pandas, NumPy, SQL (DuckDB), Statistics, Scikit-learn, Logistic Regression, Random Forest, Plotly, Streamlit, Google Colab, GitHub.

**Dataset:** DataCo Smart Supply Chain Dataset  
**Dataset Size:** 180,519 order-item records and 53 original columns.

**Live Dashboard:** https://supply-chain-operations-intelligence.streamlit.app/

---

## ⭐ 1. PROJECT OVERVIEW

The Supply Chain & Operations Intelligence Platform is an end-to-end analytics solution developed to investigate delivery delays, shipping inefficiencies, regional operational performance and profitability across a global supply chain.

The project transforms a large, messy supply chain dataset into actionable business intelligence through data cleaning, exploratory data analysis, SQL querying, statistical hypothesis testing and machine-learning classification.

The ultimate objective is to help business stakeholders understand where delivery problems occur, which operational segments require attention, how shipping performance relates to profitability, and how predictive analytics can support better operational decisions.

Rather than simply reporting historical performance, this project combines descriptive, diagnostic and predictive analytics to create a comprehensive operational intelligence platform.

## ⭐ 2. BUSINESS PROBLEM

Supply chain businesses operate across multiple regions, shipping modes, product categories and customer segments.

However, operational decision-makers often face several challenges:

- High delivery delay rates and inconsistent shipping performance.
- Difficulty identifying high-volume operational bottlenecks.
- Regional variations in delivery reliability.
- Profitability differences across products and departments.
- Limited visibility into the relationship between shipping commitments and actual delivery performance.
- Lack of predictive insights to help prioritize potentially late deliveries.

**Central business question:**

How can supply chain data be transformed into meaningful operational insights that help identify delivery risks, improve shipping performance and support profitability-focused decisions?

## ⭐ 3. DATASET AND DATA PREPARATION

The project uses the DataCo Smart Supply Chain dataset.

Initial dataset:
- 180,519 records.
- 53 columns.
- 20,652 unique customers.
- 65,752 unique orders.
- Order dates spanning January 2015 to January 2018.

### Data quality investigation

Conducted a systematic data-quality audit to identify:
- Missing values.
- Duplicate records.
- Invalid or inconsistent dates.
- Negative financial values.
- Unnecessary customer information.
- Potential target leakage in machine-learning features.

### Cleaning and validation

- Removed eight unnecessary or sensitive columns from the analytical dataset.
- Preserved the original business records for analysis.
- Converted order and shipping dates into appropriate datetime formats.
- Investigated negative profits rather than incorrectly deleting legitimate losses.
- Retained zero-day shipping records because they represented valid Same Day shipping.
- Verified 180,519 records with zero missing values after cleaning.
- Confirmed zero duplicate records and zero duplicate order-item IDs.

The final cleaned analytical dataset retained 45 original analytical columns before feature engineering.

## ⭐ 4. FEATURE ENGINEERING

Created additional analytical variables to improve business interpretation and predictive modelling.

| Feature | Business purpose |
|---|---|
| Delivery Performance | Categorizes deliveries as Late, Early, On Time or Cancelled |
| Delivery Delay Days | Measures actual shipping days against scheduled days |
| Profit Margin % | Measures profitability relative to sales |
| Is Loss Making | Identifies transactions with negative profit |
| Order Year | Supports annual analysis |
| Order Month | Supports monthly trend analysis |
| Order Quarter | Enables quarterly comparisons |
| Order Day of Week | Supports weekday-based analysis |

These features helped transform raw transaction-level data into business-oriented analytical information.

## ⭐ 5. EXPLORATORY DATA ANALYSIS — BUSINESS DISCOVERIES

### A. Overall business performance

| Business KPI | Result |
|---|---:|
| Total order-item records | 180,519 |
| Unique orders | 65,752 |
| Unique customers | 20,652 |
| Total sales | $36.78 million |
| Total profit | $3.97 million |
| Average profit per record | $21.97 |
| Overall profit margin | 10.78% |
| Average sales per record | $203.77 |
| Late delivery rate | 54.83% |
| Loss-making records | 33,784 |
| Loss-making transaction rate | 18.71% |

*Note: These are order-item-level records and financial totals, not counts of completed whole orders.*

### B. Regional performance

Key findings:
- Western Europe generated the highest regional sales, approximately $5.89 million.
- Central Africa recorded the highest regional late-delivery rate at 57.96%, based on 1,677 records.
- Canada recorded the lowest regional late-delivery rate at 48.80%.
- Southern Africa demonstrated a relatively strong profit margin of 13.51%.

### C. Shipping mode analysis

| Shipping Mode | Records | Late Delivery Rate |
|---|---:|---:|
| First Class | 27,814 | 95.32% |
| Second Class | 35,216 | 76.63% |
| Same Day | 9,737 | 45.74% |
| Standard Class | 107,752 | 38.07% |

**Business discovery:** First Class and Second Class recorded substantially higher late-delivery rates than Standard Class. Their tighter scheduled delivery commitments may be an operational factor worth investigating.

### D. Operational bottleneck identification

The project investigated delivery performance across combinations of regions and shipping modes.

Important findings:

- Central America + Standard Class: 6,571 late records.
- Western Europe + Standard Class: 6,089 late records.
- Western Europe + Second Class: 4,236 late records.
- Central America + First Class: 4,185 late records.
- Central America + Second Class: 4,111 late records.

**Key insight:** Central America Standard Class represents the largest late-delivery volume among these combinations, while First Class in several regions demonstrates much higher late-delivery severity.

This distinction helps prioritize operational investigations using both volume and rate rather than relying on a single metric.

### E. Product and department profitability

- Fishing was the highest-profit product category, generating approximately $756,220.77.
- Cleats generated approximately $494,636.92 in profit.
- Strength Training recorded a particularly low profit margin of approximately 0.61%.
- Fan Shop contributed approximately $17.11 million in sales.
- Fitness recorded the highest departmental profit margin at approximately 11.72%.

These findings highlight opportunities for pricing, discounting and product-level profitability investigations.

## ⭐ 6. SQL BUSINESS ANALYSIS

Used DuckDB to perform structured business analysis directly on the cleaned analytical dataset.

Implemented nine major SQL analysis and validation queries covering:

1. Overall business KPIs.
2. Regional performance.
3. Shipping-mode performance.
4. Product-category profitability.
5. Monthly business trends.
6. Department-level performance.
7. Regional and shipping-mode bottlenecks.
8. Delivery-status analysis.
9. Final data and target-label validation.

**SQL validation:** The SQL results were cross-checked against Python/Pandas calculations for key business metrics.

The final validation confirmed:
- 180,519 total records.
- 180,519 unique order-item IDs.
- 98,977 correctly labelled late records.
- Zero incorrect late labels.
- Zero missed late labels.
- Zero duplicate order-item IDs.

## ⭐ 7. STATISTICAL HYPOTHESIS TESTING

Applied statistical methods to investigate relationships between operational variables and delivery outcomes.

### Test 1: Shipping Mode vs Late Delivery

Method: Chi-square test of independence.

- Chi-square statistic: 37,716.04.
- Degrees of freedom: 3.
- p-value: below 0.001.
- Cramér's V: 0.4571.

**Interpretation:** The analysis found a moderate association between shipping mode and late-delivery status.

### Test 2: Region vs Late Delivery

Method: Chi-square test of independence.

- Chi-square statistic: 74.93.
- Degrees of freedom: 22.
- p-value: below 0.001.
- Cramér's V: 0.0204.

**Interpretation:** The association was statistically significant but very weak in magnitude.

### Test 3: Actual vs Scheduled Shipping Time

Method: Paired t-test.

- Mean actual shipping time: 3.50 days.
- Mean scheduled shipping time: 2.93 days.
- Average difference: 0.57 days.
- t-statistic: 161.24.
- Cohen's d: 0.3795.

**Interpretation:** Actual shipping time exceeded scheduled shipping time by approximately 0.57 days on average across the recorded observations.

**Statistical limitation:** Multiple order-item records can belong to the same order. Therefore, the independence assumptions of standard chi-square testing and the paired-test interpretation require caution. These results identify associations, not causation.

## ⭐ 8. MACHINE LEARNING — LATE DELIVERY RISK PREDICTION

Developed a binary classification workflow to predict the dataset's late-delivery-risk label.

### Target variable

Late_delivery_risk:
- Class 1: 98,977 records.
- Class 0: 81,542 records.

### Feature engineering and selection

Selected 15 predictive input features across numerical and categorical variables, including:
- Shipping mode.
- Market and order region.
- Order country.
- Product category.
- Department.
- Customer segment.
- Order quantity.
- Product price.
- Discount.
- Order month and year.
- Day of week.
- Scheduled shipping days.

Excluded direct outcome information such as actual shipping days, Delivery Status, shipping date and engineered delivery-delay variables to reduce target leakage.

### Model development

Developed and compared two classification algorithms:

**1. Logistic Regression**
- Used as an interpretable classification baseline.
- Applied balanced class weights.
- Used standardized numerical features and one-hot encoded categorical features.

**2. Random Forest Classifier**
- Trained using 200 decision trees.
- Maximum tree depth: 15.
- Applied minimum split and leaf-size controls.
- Used balanced class weights.

### Model evaluation

Evaluated both models using:
- Accuracy.
- Precision.
- Recall.
- F1-score.
- ROC-AUC.
- Confusion matrices.
- Classification reports.

Also generated Random Forest feature-importance analysis to investigate which encoded features contributed most to model predictions.

The model comparison and feature-importance outputs were exported as CSV files for dashboard integration.

**Important modelling limitation:** The model predicts the supplied dataset label, not a guaranteed real-world future outcome. Cancelled shipments are labelled as non-late in the supplied target. The model should therefore be treated as an analytical risk-assessment prototype, not a production deployment.

## ⭐ 9. INTERACTIVE STREAMLIT DASHBOARD

Developed an interactive business intelligence application using Streamlit and Plotly.

### Dashboard modules

**1. Executive Overview**
- Total sales.
- Total profit.
- Unique orders.
- Customer count.
- Profit margin.
- Late-delivery rate.
- Loss-making records.
- Monthly sales trend.

**2. Regional Intelligence**
- Sales by region.
- Late-delivery rates by region.
- Regional performance tables.

**3. Shipping Analytics**
- Shipping-mode comparisons.
- Profitability by shipping mode.
- Region-versus-shipping-mode delivery heatmap.
- Operational bottleneck analysis.

**4. Product and Department Intelligence**
- Top product categories by profit.
- Department-level sales.
- Category profitability.
- Department performance.

**5. Statistical Insights**
- Hypothesis-testing results.
- Effect sizes.
- Operational interpretation.
- Statistical limitations.

**6. Machine Learning Intelligence**
- Logistic Regression and Random Forest comparison.
- Classification metrics.
- Feature-importance visualization.

### Live application

https://supply-chain-operations-intelligence.streamlit.app/

## ⭐ 10. BUSINESS RECOMMENDATIONS

Based on the analysis, the following actions are recommended for further operational investigation:

**1. Improve First Class Delivery Reliability**

Investigate the high late-delivery rate in First Class through carrier performance, route feasibility and delivery-promise reviews.

**2. Prioritize High-Volume Bottlenecks**

Investigate Central America Standard Class first because it contributes the largest number of late records among the identified regional shipping combinations.

**3. Review Second Class Delivery Commitments**

Examine whether two-day shipping commitments are operationally achievable across the affected regions.

**4. Improve Product Profitability**

Investigate low-margin categories such as Strength Training through pricing, discount and fulfillment-cost analysis.

**5. Introduce Predictive Risk Monitoring**

Use the trained classification models as decision-support prototypes to prioritize potentially delayed shipments, subject to further validation.

## ⭐ 11. TECHNICAL SKILLS DEMONSTRATED

| Skill | Practical application |
|---|---|
| Python | End-to-end data analysis |
| Pandas & NumPy | Data cleaning and transformation |
| SQL / DuckDB | Business querying and validation |
| Exploratory Data Analysis | Operational pattern discovery |
| Statistics | Hypothesis testing and effect-size analysis |
| Scikit-learn | Predictive classification |
| Logistic Regression | Baseline risk prediction |
| Random Forest | Nonlinear classification and feature importance |
| Plotly | Interactive data visualizations |
| Streamlit | Dashboard development |
| GitHub | Version control and project presentation |
| Business Analysis | Translating findings into recommendations |

## ⭐ 12. PROJECT OUTCOME

Successfully developed a complete supply chain analytics workflow that transforms 180,519 order-item records into business performance insights, statistically investigated operational relationships, trained and evaluated two machine-learning classifiers, and delivered a live interactive dashboard.

The project demonstrates the ability to work across the complete analytical lifecycle:

**Raw Data → Data Cleaning → Feature Engineering → Exploratory Analysis → SQL → Statistics → Machine Learning → Visualization → Business Recommendations**

### FINAL PROJECT STATEMENT

This project demonstrates how data analytics and predictive modelling can support supply chain decision-making by identifying operational bottlenecks, evaluating delivery performance, investigating profitability and prioritizing areas for business improvement.

It combines technical implementation with business interpretation, making it a practical example of end-to-end Data Analyst capabilities.
