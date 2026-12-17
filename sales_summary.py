"""Small data-analysis script used for the GitHub assignment."""
import csv
from collections import defaultdict


def load_sales(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def total_by_category(rows):
    totals = defaultdict(float)
    for row in rows:
        totals[row["category"]] += float(row["amount"])
    return dict(totals)


def grand_total(rows):
    return sum(float(r["amount"]) for r in rows)


if __name__ == "__main__":
    rows = load_sales("sales.csv")
    for category, total in sorted(total_by_category(rows).items()):
        print(f"{category}: {total:.2f}")
