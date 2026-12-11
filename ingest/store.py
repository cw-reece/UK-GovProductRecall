from ingest.fetch import fetch_a_report, fetch_all_links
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

def store_all_reports(links):

    for link in links:
        store_a_report(link)


    return len(links)

if __name__ == "__main__":
    links = fetch_all_links()
    saved = store_all_reports(links[:5])
    print(saved)  # 5