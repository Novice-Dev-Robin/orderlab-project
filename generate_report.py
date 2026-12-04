from pathlib import Path

from orderlab.csv_report import revenue_from_csv

revenue = revenue_from_csv("data/sample_orders.csv")
site = Path("site")
site.mkdir(exist_ok=True)

(site / "index.html").write_text(
    '<!doctype html><html lang="ko"><meta charset="utf-8">'
    "<title>OrderLab Report</title>"
    f"<h1>OrderLab Report</h1><p>Revenue: {revenue:,} KRW</p></html>",
    encoding="utf-8",
)
