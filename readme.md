## Project Structure

```
crm-analysis-web-app/
├── model/
│   ├── gg_model.joblib
│   └── bg_nbd_model.joblib
├── notebooks/
│   ├── raw data and RFM.ipynb
│   └── Expected CLV.ipynb
├── images/
├── app.py
├── requirements.txt
└── README.md
```

## Setup Project

```powershell
python -m venv venv
```

```powershell
pip install -r requirements.txt
```

```powershell
python -m streamlit run app.py  
```

## Customer Segmentation and Analysis with Business Intelligence

An interactive customer analytics web application combining **RFM-based customer segmentation, Customer Lifetime Value (CLV) prediction, and Business Intelligence dashboards**.

## 📌 Project Overview

This project aims to analyze customer purchasing behavior, identify valuable customer segments, and predict future customer value using data-driven approaches.

The project combines **RFM analysis**, probabilistic models (**BG/NBD** and **Gamma-Gamma**), and **Power BI dashboards** within an interactive web application developed using Streamlit.

The analysis is based on the **UK Online Retail dataset**, covering transactions between 2009 and 2011.

## 🚀 Features

- **RFM Analysis:** Analyze customers based on Recency, Frequency, and Monetary metrics.
- **Customer Segmentation:** Identify customer groups based on purchasing behavior and RFM scores.
- **CLV Prediction:** Estimate future customer purchases and customer lifetime value.
- **BG/NBD Model:** Predict expected future transactions for individual customers.
- **Gamma-Gamma Model:** Estimate customers' expected average monetary value.
- **Business Intelligence:** Interactive dashboards for exploring customer analytics and business insights.
- **Interactive Web Application:** Access analytical reports and CLV predictions through a Streamlit interface.

## 🧠 Methodology

The project follows a customer analytics workflow:

1. **Data Preprocessing** – Clean and prepare transaction data for analysis.
2. **RFM Analysis** – Calculate Recency, Frequency, and Monetary metrics.
3. **Customer Segmentation** – Group customers according to their purchasing behavior.
4. **Predictive Modeling** – Apply BG/NBD and Gamma-Gamma models.
5. **CLV Calculation** – Estimate future customer value.
6. **Business Intelligence** – Visualize findings through Power BI dashboards.
7. **Web Application** – Integrate dashboards and predictive analytics into a Streamlit application.

## 🛠️ Tech Stack

- **Python**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **Streamlit**
- **Power BI**

## 📊 Dataset

**UK Online Retail Dataset (2009–2011)**

The dataset contains transaction-level information from an online retail business, including customer IDs, invoice information, product details, quantities, prices, and transaction dates.

Data preprocessing includes handling missing values, cancelled transactions, invalid records, and outliers to prepare the dataset for customer analytics.

Dataset Link: https://archive.ics.uci.edu/dataset/502/online+retail+ii

## 📈 Models

### BG/NBD

The BG/NBD model is used to estimate the expected number of future transactions for each customer over a specified period.

### Gamma-Gamma

The Gamma-Gamma model estimates the expected average monetary value of a customer's future transactions.

### Customer Lifetime Value (CLV)

The predicted purchase frequency and expected monetary value are combined to estimate customer lifetime value and support customer prioritization.

## 🖥️ Application

The Streamlit web application provides access to:

- Power BI customer analytics dashboard
- Expected Customer Lifetime Value calculations
- Interactive prediction interface
- Project information

