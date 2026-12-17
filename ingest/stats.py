import json
from collections import Counter
from pathlib import Path

from ingest.reports import parse_metadata

RAW_DIR = Path("data") / "raw"


def count_report_stats(report_dir):
    category_counts = Counter()
    risk_level_counts = Counter()
    year_counts = Counter()
    for report in report_dir.glob("*.json"):
        with open(report) as json_file:
            report_data = json.load(json_file)
        parsed_data = parse_metadata(report_data)

        category = parsed_data.get("category")
        category_counts[category] += 1

        risk_level = parsed_data.get("risk_level")
        risk_level_counts[risk_level] += 1

        alert_date = parsed_data.get("alert_date")
        if alert_date is not None:
            year_counts[alert_date.year] += 1

    for label, counter in (
            ("Category", category_counts),
            ("Risk level", risk_level_counts),
    ):
        print(f"Top 10 {label}:")
        for value, count in counter.most_common(10):
            print(f"  {value}: {count}")
        print()

    print("Year:")
    for year, count in sorted(year_counts.items()):
        print(f"  {year}: {count}")
    print()
    
    return category_counts, risk_level_counts, year_counts


if __name__ == "__main__":
    count_report_stats(RAW_DIR)
