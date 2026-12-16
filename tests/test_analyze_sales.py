import csv
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook

from analyze_sales import DATA_FILE, create_report


class RetailSalesReportTests(unittest.TestCase):
    def test_report_contains_expected_analysis_and_source_data(self):
        with tempfile.TemporaryDirectory() as directory:
            report_path = create_report(DATA_FILE, Path(directory) / "report.xlsx")
            workbook = load_workbook(report_path, data_only=True)

        self.assertEqual(
            workbook.sheetnames,
            ["Summary", "Monthly Sales", "Product Performance", "Category Performance", "Sales Data"],
        )
        summary = dict(workbook["Summary"].iter_rows(min_row=2, values_only=True))
        self.assertEqual(summary["transactions"], 15)
        self.assertEqual(summary["units_sold"], 42)
        self.assertAlmostEqual(summary["net_sales"], 574.70)
        self.assertAlmostEqual(summary["average_transaction_value"], 38.31)
        self.assertEqual(workbook["Monthly Sales"].max_row, 5)
        self.assertEqual(workbook["Sales Data"].max_row, 16)
        self.assertEqual(workbook["Sales Data"]["E2"].value, 2)
        self.assertEqual(workbook["Sales Data"]["F2"].value, 24.99)

    def test_invalid_csv_data_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            bad_csv = Path(directory) / "bad.csv"
            with bad_csv.open("w", newline="", encoding="utf-8") as output:
                writer = csv.writer(output)
                writer.writerow(
                    ["sale_id", "sale_date", "product", "category", "quantity", "unit_price",
                     "discount_pct", "payment_method", "region"]
                )
                writer.writerow(["S001", "20250105", "Lamp", "Home", 1, 10, 0, "Card", "West"])
            with self.assertRaisesRegex(ValueError, "CSV line 2"):
                create_report(bad_csv, Path(directory) / "report.xlsx")

    def test_infinite_price_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            bad_csv = Path(directory) / "bad.csv"
            with bad_csv.open("w", newline="", encoding="utf-8") as output:
                writer = csv.writer(output)
                writer.writerow(
                    ["sale_id", "sale_date", "product", "category", "quantity", "unit_price",
                     "discount_pct", "payment_method", "region"]
                )
                writer.writerow(["S001", "2025-01-05", "Lamp", "Home", 1, "inf", 0, "Card", "West"])
            with self.assertRaisesRegex(ValueError, "CSV line 2"):
                create_report(bad_csv, Path(directory) / "report.xlsx")


if __name__ == "__main__":
    unittest.main()
