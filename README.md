# Retail Sales Data Analysis Using Python

## Project Overview
This project focuses on cleaning and analyzing retail sales data using Python. It helps understand sales performance, customer orders, product sales, and revenue.

## Objectives
- Inspect the retail sales dataset.
- Identify missing values and duplicate records.
- Clean and standardize the data.
- Calculate total orders and revenue.
- Identify the highest-selling products.
- Analyze category-wise revenue and city-wise orders.

## Technologies Used
- Python
- Pandas
- CSV Dataset

## Project Files
- `retail_sales.csv` – Original retail sales dataset.
- `retail_cleaning.py` – Data cleaning and analysis script.
- `cleaned_retail_sales.csv` – Cleaned dataset with revenue.
- `sales_analysis.py` – Additional sales analysis using a sample dataset.

## Data Cleaning
The project performs:
- Duplicate removal.
- Missing customer name handling.
- Missing price handling using product-wise median.
- Removal of extra spaces.
- City name standardization.
- Date conversion.

## Sales Analysis
The project analyzes:
- Total number of orders.
- City with the highest number of orders.
- Highest-selling product by quantity.
- Total revenue.
- Category-wise revenue.

## How to Run

1. Install Python.
2. Install Pandas:

   `pip install pandas`

3. Keep the original CSV and Python cleaning script in the same folder.
4. Run:

   `python retail_cleaning.py`

5. To run the separate sample analysis:

   `python sales_analysis.py`

## Author
Your Name

## Project Purpose
This project was developed to practice Python programming, data cleaning, and data analysis.
