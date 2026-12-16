#!/usr/bin/env python3
"""Analyze the sample retail sales CSV and export an Excel report."""

import argparse
import csv
import math
import sqlite3
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "retail_sales.csv"
SQL_DIR = ROOT / "sql"
REQUIRED_COLUMNS = (
    "sale_id",
    "sale_date",
    "product",
    "category",
    "quantity",
    "unit_price",
    "discount_pct",
    "payment_method",
    "region",
)
REPORTS = (
    ("Monthly Sales", "monthly_sales.sql"),
    ("Product Performance", "product_performance.sql"),
    ("Category Performance", "category_performance.sql"),
)


def load_sales(connection, csv_path):
    with Path(csv_path).open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None or not set(REQUIRED_COLUMNS).issubset(reader.fieldnames):
            raise ValueError(f"CSV must include these columns: {', '.join(REQUIRED_COLUMNS)}")

        rows = list(reader)

    if not rows:
        raise ValueError("CSV contains no sales records")

    insert_sql = f"""
        INSERT INTO sales ({", ".join(REQUIRED_COLUMNS)})
        VALUES ({", ".join("?" for _ in REQUIRED_COLUMNS)})
    """
    records = []
    for line_number, row in enumerate(rows, start=2):
        try:
            date_text = row["sale_date"]
            sale_date = date.fromisoformat(date_text)
            if sale_date.isoformat() != date_text:
                raise ValueError("date must use YYYY-MM-DD")
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            discount_pct = float(row["discount_pct"])
            if (
                quantity <= 0
                or not math.isfinite(unit_price)
                or unit_price < 0
                or not math.isfinite(discount_pct)
                or not 0 <= discount_pct <= 1
            ):
                raise ValueError("quantity, unit price, or discount is outside the allowed range")
            if any(not row[column].strip() for column in REQUIRED_COLUMNS if column not in (
                "quantity",
                "unit_price",
                "discount_pct",
            )):
                raise ValueError("required text field is empty")
            records.append(
                (
                    row["sale_id"],
                    sale_date.isoformat(),
                    row["product"],
                    row["category"],
                    quantity,
                    unit_price,
                    discount_pct,
                    row["payment_method"],
                    row["region"],
                )
            )
        except (AttributeError, TypeError, ValueError) as error:
            raise ValueError(f"Invalid sales data on CSV line {line_number}: {error}") from error

    try:
        connection.executemany(insert_sql, records)
    except sqlite3.IntegrityError as error:
        raise ValueError(f"Sales data violates a database constraint: {error}") from error
    return [dict(zip(REQUIRED_COLUMNS, record)) for record in records]


def query_rows(connection, sql_file):
    cursor = connection.execute((SQL_DIR / sql_file).read_text(encoding="utf-8"))
    return [tuple(row) for row in cursor.fetchall()], [column[0] for column in cursor.description]


def add_sheet(workbook, title, headers, rows):
    sheet = workbook.create_sheet(title)
    sheet.append(headers)
    for row in rows:
        sheet.append(row)
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    for cell in sheet[1]:
        cell.font = Font(color="FFFFFF", bold=True)
        cell.fill = PatternFill("solid", fgColor="1F4E78")
    for column in sheet.columns:
        width = min(max(len(str(cell.value or "")) for cell in column) + 2, 32)
        sheet.column_dimensions[column[0].column_letter].width = width
    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            header = str(sheet.cell(1, cell.column).value).lower()
            if header == "discount_pct":
                cell.number_format = "0.0%"
            elif cell.column > 1 and any(keyword in header for keyword in ("sales", "value", "price")):
                cell.number_format = '"$"#,##0.00'
    return sheet


def create_report(csv_path=DATA_FILE, output_path=ROOT / "reports" / "retail_sales_analysis.xlsx"):
    connection = sqlite3.connect(":memory:")
    try:
        connection.executescript((SQL_DIR / "schema.sql").read_text(encoding="utf-8"))
        raw_rows = load_sales(connection, csv_path)
        summary, summary_headers = query_rows(connection, "summary.sql")
        workbook = Workbook()
        workbook.remove(workbook.active)
        add_sheet(workbook, "Summary", ["Metric", "Value"], zip(summary_headers, summary[0]))
        for title, sql_file in REPORTS:
            rows, headers = query_rows(connection, sql_file)
            add_sheet(workbook, title, headers, rows)

        raw_data = [[row[column] for column in REQUIRED_COLUMNS] for row in raw_rows]
        add_sheet(workbook, "Sales Data", REQUIRED_COLUMNS, raw_data)
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        workbook.save(output_path)
        return output_path
    finally:
        connection.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DATA_FILE, help="Path to a retail sales CSV")
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "reports" / "retail_sales_analysis.xlsx",
        help="Path for the generated Excel workbook",
    )
    args = parser.parse_args()
    report_path = create_report(args.input, args.output)
    print(f"Excel report written to {report_path}")


if __name__ == "__main__":
    main()
