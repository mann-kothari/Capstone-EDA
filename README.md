# Indian E-Commerce Data Analysis | EDA Capstone Project

An end-to-end Exploratory Data Analysis (EDA) project on an Indian e-commerce transactions dataset containing approximately **2 million records**. This project focuses on understanding customer purchasing behaviour, product performance, returns, payment preferences, delivery operations, regional sales patterns, and business opportunities through data analysis and visualization.

## Project Overview

E-commerce businesses generate large volumes of transactional data. Analysing this information helps organisations understand customer behaviour, identify operational inefficiencies, improve customer experience, and make data-driven business decisions.

The objective of this project is to clean and analyse a large-scale e-commerce dataset and extract meaningful business insights using Python.

The project follows a modular structure, separating data cleaning logic, analysis notebooks, datasets, visualizations, and reports.

## Business Objectives

- Analyse overall sales and transaction performance.
- Identify product categories with higher return rates.
- Understand the major reasons behind product returns.
- Evaluate delivery duration and identify delivery-related data issues.
- Analyse customer payment preferences and COD transactions.
- Compare revenue performance across Indian states.
- Evaluate product category performance.
- Understand customer segments, repeat purchases, and loyalty membership.
- Identify monthly, yearly, and weekly sales trends.
- Detect data quality issues and unusual transaction records.
- Provide actionable recommendations to improve business performance.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Interactive analysis |
| Git & GitHub | Version control and project hosting |

## Repository Structure

```text
Capstone-EDA/
│
├── data/
│   ├── ecommerce-transactions-raw-sample.csv
│   ├── ecommerce-transactions-cleaned.csv
│   └── cleaning_log.csv
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   └── 02_eda.ipynb
│
├── src/
│   ├── __init__.py
│   └── data_cleaning.py
│
├── visualizations/
│   ├── 01_return_rate_by_category.png
│   ├── 02_return_reasons.png
│   ├── 03_return_timing.png
│   ├── 04_delivery_days_vs_rating.png
│   ├── 05_payment_mode_distribution.png
│   ├── 06_revenue_by_buyer_state.png
│   ├── 07_revenue_by_category.png
│   ├── 08_shipping_cost_by_category.png
│   ├── 09_monthly_revenue.png
│   └── 10_data_quality_anomalies.png
│
├── reports/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Dataset Description

The project uses an Indian e-commerce transaction dataset containing approximately 2 million unique transaction records after cleaning.

The original dataset contains information about:

- Transaction and order details
- Customer and product information
- Product prices and discounts
- Payment methods and GST
- Delivery dates and shipping costs
- Product returns and refund information
- Customer and seller ratings
- Customer segments and loyalty membership
- Device and browser information

## Project Workflow

### 1. Data Cleaning and Preprocessing

Notebook: `notebooks/01_data_cleaning.ipynb`

The cleaning logic is maintained separately in `src/data_cleaning.py` and imported into the notebook.

Major operations include:

- Initial data inspection and quality assessment
- Missing-value analysis
- Duplicate transaction ID removal
- Standardisation of categorical columns
- Date and numeric data type conversion
- Validation of discount percentages
- Final-price consistency checks
- Identification of negative shipping costs
- Delivery-date validation
- Creation of derived columns and data quality flags

**Output files:**

- `data/ecommerce-transactions-cleaned.csv`
- `data/cleaning_log.csv`

### 2. Exploratory Data Analysis

Notebook: `notebooks/02_eda.ipynb`

The EDA notebook uses the cleaned dataset to perform business-oriented analysis.

The major analysis areas are:

| Analysis | Description |
|---|---|
| Return Analysis | Overall returns, category-wise returns, return reasons, and return timing |
| Delivery Analysis | Delivery duration, regional comparisons, route analysis, and customer ratings |
| Payment Analysis | Payment mode distribution and COD usage |
| Regional Analysis | Revenue contribution by buyer state |
| Category Analysis | Category-wise revenue, order value, and shipping cost |
| Customer Analysis | Customer segments, repeat purchases, and loyalty membership |
| Time Series Analysis | Monthly, yearly, and weekday transaction trends |
| Anomaly Analysis | Invalid discounts, price mismatches, and delivery-date anomalies |

### 3. Data Visualization

The EDA notebook generates and saves visualizations automatically in the `visualizations/` directory.

The saved charts include:

1. Return Rate by Product Category
2. Return Reasons
3. Return Timing
4. Delivery Days vs Customer Rating
5. Payment Mode Distribution
6. Revenue by Buyer State
7. Revenue by Product Category
8. Shipping Cost by Product Category
9. Monthly Revenue Trend
10. Data Quality and Anomaly Counts

## Getting Started

### Prerequisites

Make sure the following are installed:

- Python 3.9 or later
- Git
- Jupyter Notebook or JupyterLab

### 1. Clone the Repository

```bash
git clone https://github.com/mann-kothari/Capstone-EDA.git
```

### 2. Navigate to the Project Directory

```bash
cd Capstone-EDA
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch Jupyter Notebook

```bash
jupyter notebook
```

### 6. Execute the Notebooks in Order

Run the notebooks in the following sequence:

1. `01_data_cleaning.ipynb`
2. `02_eda.ipynb`

The data cleaning notebook generates the cleaned dataset and cleaning log. The EDA notebook uses the cleaned dataset and saves the generated visualizations.

**Important:** Run the notebooks from the project root directory so that the relative file paths work correctly.

## Key Findings

The analysis produced the following observations:

- The overall product return rate was approximately **15.03%**.
- Electronics recorded the highest category-level return rate at approximately **15.15%**.
- Maharashtra was the highest revenue-contributing buyer state, accounting for approximately **15.02%** of gross order value.
- Cash on Delivery was the most frequently recorded payment mode.
- Approximately **92.98%** of customers had more than one recorded transaction.
- The median calculated delivery duration was approximately **14 days**.
- A significant number of delivery-date inconsistencies and invalid discount records were identified.
- Gross order value remained relatively stable across the three years analysed.

These findings are based on the available dataset and should be interpreted alongside the data quality limitations described below.

## Business Recommendations

Based on the analysis, three major recommendations were identified:

**1. Improve Return Management**

Strengthen product descriptions, size guides, product quality checks, and seller-level return monitoring to identify and reduce avoidable returns.

**2. Improve Delivery Operations and Data Quality**

Investigate invalid delivery timestamps, monitor unusually long delivery durations, and introduce promised delivery dates to measure on-time delivery performance.

**3. Encourage Prepaid Payments**

Evaluate incentives for customers to move from COD to prepaid payment methods. Based on an illustrative scenario of shifting 20% of COD transactions, the estimated savings range from ₹33.41 lakh to ₹66.82 lakh, assuming a COD handling cost of ₹50–₹100 per shifted transaction.

This financial estimate is illustrative and requires validation with the Finance and Operations teams.

## Data Limitations

The following limitations should be considered while interpreting the results:

- The dataset does not contain Cost of Goods Sold (COGS), so actual profit and profit margins cannot be calculated.
- Promised delivery dates are unavailable, so on-time delivery percentages cannot be calculated.
- Missing payment and loyalty information may affect certain customer behaviour analyses.
- Negative shipping costs require validation before being interpreted as logistics expenditure.
- Delivery-date inconsistencies may influence delivery performance calculations.
- COD savings are based on an assumed handling cost, not confirmed realised savings.
- Historical customer spending is used as a descriptive measure and not as a predictive Customer Lifetime Value model.

## Future Scope

The project can be extended through:

- Development of an interactive Power BI dashboard.
- Customer segmentation using RFM analysis and clustering.
- Predictive modelling for customer churn and product returns.
- Delivery delay prediction.
- Seller performance analysis.
- More detailed customer lifetime value modelling.
- Integration of real-time transaction data using Apache Kafka and Spark.

## Author

**Mann Kothari**

PG-DBDA | C-DAC Kharghar

GitHub: [mann-kothari](https://github.com/mann-kothari)

---

*This project was developed as part of the PG-DBDA Capstone Project at C-DAC Kharghar.*