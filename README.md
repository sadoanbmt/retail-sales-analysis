# Retail Sales Analysis

A small, reproducible example of retail sales analysis with SQL, Python, and Excel. The included CSV is **synthetic sample data** for demonstrating the workflow; it does not represent actual business results.

## What it includes

- `data/retail_sales.csv` — sample transactions, including product, category, quantity, price, discount, payment method, and region.
- `sql/` — SQLite schema and queries for summary KPIs, monthly sales, and product/category performance. Sales are calculated after discounts.
- `analyze_sales.py` — validates and loads the CSV into an in-memory SQLite database, runs the SQL reports, and exports an Excel workbook.
- `reports/retail_sales_analysis.xlsx` — generated workbook with summary, monthly, product, category, and transaction worksheets.

## Run it

Python 3.9 or later is required.

```bash
python -m pip install -r requirements.txt
python analyze_sales.py
python -m unittest discover -s tests
```

The report is written to `reports/retail_sales_analysis.xlsx`. Provide different CSV and output paths with `--input` and `--output`:

```bash
python analyze_sales.py --input path/to/sales.csv --output path/to/report.xlsx
```

Input CSV files must contain the columns in `data/retail_sales.csv`. Dates must use `YYYY-MM-DD`; quantities must be positive, prices non-negative, and discounts between `0` and `1` (for example, `0.15` for 15%).