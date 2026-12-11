import requests

SEARCH = "https://www.gov.uk/api/search.json"
CONTENT = "https://www.gov.uk/api/content"


def fetch_a_report(path):
    response = requests.get(CONTENT+path, timeout=10)
    response.raise_for_status()
    return response.json()


def fetch_all_links():
    links = []
    start = 0

    while True:
        params = {
            "filter_format": "product_safety_alert_report_recall",
            "fields": "link",
            "count": 1000,
            "start": start
        }

        resp = requests.get(SEARCH, params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        results = data["results"]
        for r in results:
            links.append(r["link"])
        start += len(results)
        if start >= data["total"] or len(results) == 0:
            break
    return links


if __name__ == "__main__":
    links = fetch_all_links()
    print(len(links))
    print(links[:3])
