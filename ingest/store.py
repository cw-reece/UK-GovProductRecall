from ingest.fetch import fetch_a_report, fetch_all_links
from pathlib import Path
import json
import time
import requests

RAW_DIR = Path("data") / "raw"


def store_a_report(path):
    slug = path.rsplit("/", 1)[-1]
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    file_path = RAW_DIR / f"{slug}.json"
    if file_path.exists():
        print(f"skipped {slug}")
        return None
    raw = fetch_a_report(path)
    with open(file_path, "w") as f:
        json.dump(raw, f, indent=2)
    return file_path


def store_all_reports(links):
    for i, link in enumerate(links, start=1):  # changed: adds a counter
        if i % 100 == 0:  # new: progress every 100
            print(f"{i} of {len(links)}")
        try:
            result = store_a_report(link)
        except requests.RequestException as e:
            continue
        if result is not None:
            time.sleep(0.3)

    return len(links)


if __name__ == "__main__":
    t0 = time.perf_counter()
    links = fetch_all_links()
    t1 = time.perf_counter()
    store_all_reports(links)
    t2 = time.perf_counter()
    print(f"links: {t1 - t0:.1f}s   store: {t2 - t1:.1f}s")
