from ingest.fetch import fetch_a_report
from pathlib import Path
import json

RAW_DIR = Path("data") / "raw"

def store_a_report(path):
    raw = fetch_a_report(path)
    slug=path.rsplit("/",1)[-1]
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    file_path = RAW_DIR / f"{slug}.json"
    with open(file_path,"w") as f:
        json.dump(raw,f,indent=2)
    return file_path






if __name__ == "__main__":
    saved = store_a_report(
        "/product-safety-alerts-reports-recalls/product-safety-report-tesla-powerwall-2-2609-0219"
    )
    print(saved)