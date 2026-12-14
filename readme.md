# Project Architecture

![Project Architecture](images/architecture.png)

The project follows an analytical workflow that transforms raw transaction data into customer insights and predictive outputs.

## Project Structure

```text
crm-analysis-web-app/
│
├── model/
│   ├── gg_model.joblib
│   └── bg_nbd_model.joblib
│
├── notebooks/
│   ├── raw data and RFM.ipynb
│   └── Expected CLV.ipynb
│
├── images/
│   ├── architecture.png
│   ├── calculation.png
│   ├── powerbi.png
│   └── project-architecture.png
│
├── Power BI Report/
│   ├── Final Power BI file.pbix
│   └── Final Power BI Report.pdf
│
├── app.py
├── requirements.txt
└── README.md
```


## CRM Analysis Web App

An interactive customer analytics application combining **RFM-based customer segmentation, Customer Lifetime Value (CLV) prediction, and Business Intelligence dashboards**.

The project leverages Python, probabilistic models (BG/NBD and Gamma-Gamma), and Power BI to analyze customer purchasing behavior, predict future customer value, and generate actionable business insights.

## Project Overview

This project aims to understand customer purchasing patterns, identify valuable customer segments, and estimate future customer value using data-driven analytical techniques.

Using the **UK Online Retail II dataset (2009–2011)**, the project implements an end-to-end customer analytics workflow, from data preprocessing and RFM analysis to predictive modeling and interactive visualization.

## Features

- **RFM Analysis:** Analyze customers based on Recency, Frequency, and Monetary metrics.
- **Customer Segmentation:** Identify customer groups according to purchasing behavior and RFM scores.
- **BG/NBD Model:** Predict the expected number of future transactions for individual customers.
- **Gamma-Gamma Model:** Estimate customers' expected average transaction value.
- **CLV Prediction:** Estimate Customer Lifetime Value by combining predicted purchase frequency and monetary value.
- **Business Intelligence:** Explore customer analytics, business KPIs, and insights through Power BI dashboards.
- **Interactive Web Application:** Access analytical results and customer-level predictions through a Streamlit interface.


## Methodology

The project consists of the following analytical stages:

1. **Data Preprocessing:** Clean and prepare transaction data by handling missing values, cancelled transactions, invalid records, and outliers.
2. **RFM Analysis:** Calculate Recency, Frequency, and Monetary metrics for each customer.
3. **Customer Segmentation:** Assign customers to segments based on their purchasing behavior and RFM scores.
4. **Predictive Modeling:** Apply BG/NBD and Gamma-Gamma probabilistic models.
5. **CLV Calculation:** Combine predicted purchase frequency and expected monetary value to estimate customer lifetime value.
6. **Business Intelligence:** Visualize analytical results and business insights using Power BI.
7. **Web Application:** Integrate customer analytics and predictive capabilities into an interactive Streamlit application.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and application development |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning utilities |
| Streamlit | Interactive web application |
| Power BI | Business intelligence and visualization |
| Jupyter Notebook | Exploratory data analysis and model development |
| Joblib | Model serialization and loading |

## Dataset

**UK Online Retail II Dataset (2009–2011)**

The dataset contains transaction-level information from an online retail business, including:

- Customer IDs
- Invoice numbers
- Product descriptions
- Quantities
- Unit prices
- Invoice dates

Data preprocessing includes handling missing values, cancelled transactions, invalid records, and outliers to ensure data quality before customer analysis.

**Dataset Source:** [UCI Machine Learning Repository – Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

## Predictive Models

### BG/NBD Model

The Beta-Geometric/Negative Binomial Distribution (BG/NBD) model estimates the expected number of future transactions for each customer over a specified time period.

It helps identify customers who are likely to make repeat purchases.

### Gamma-Gamma Model

The Gamma-Gamma model estimates the expected average monetary value of a customer's future transactions.

It provides the monetary component required for Customer Lifetime Value estimation.

### Customer Lifetime Value (CLV)

Customer Lifetime Value is estimated by combining the predicted purchase frequency from the BG/NBD model with the expected monetary value from the Gamma-Gamma model.

This enables businesses to identify high-value customers and support customer prioritization strategies.

## Application

The Streamlit web application provides access to:

- **Customer Analytics Dashboard:** Explore customer segments and business insights through Power BI.
- **Expected CLV Calculation:** Estimate customer lifetime value.
- **Interactive Prediction Interface:** Analyze customer-level predictive results.
- **Project Information:** Explore the project's methodology and analytical approach.

### Application Screenshots

![Power BI Dashboard](images/powerbi.png)

![CLV Calculation](images/calculation.png)

## Installation and Setup

### 1. Create a Virtual Environment

```powershell
python -m venv venv
```

### 2. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Run the Application

```powershell
python -m streamlit run app.py
```

The application will be available at:

`http://localhost:8501`

## Power BI Report

The Power BI report is included in the `Power BI Report/` directory.

You can explore the interactive report by opening the `.pbix` file in Power BI Desktop. A PDF version is also provided for convenient viewing.

---

**Developed as a customer analytics and predictive modeling project, combining data science and business intelligence to support data-driven decision-making.**
