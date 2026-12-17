"""Starter scraper for a directory website that explicitly permits automated access.

Set the CSS selectors to match the permitted directory's HTML. Do not use this against
Google Maps/Justdial or any site unless its terms/robots rules allow your intended access.
The scraper is intentionally configurable because directory HTML structures differ.
"""
import argparse, csv, time, requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

def allowed_by_robots(url, user_agent="BusinessListingsInternshipBot"):
    from urllib.parse import urlparse
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    parser = RobotFileParser()
    parser.set_url(robots_url)
    try:
        parser.read()
        return parser.can_fetch(user_agent, url)
    except Exception:
        return False

def text_of(node, selector):
    found = node.select_one(selector) if selector else None
    return found.get_text(" ", strip=True) if found else ""

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--url", required=True, help="First listing page URL")
    p.add_argument("--card", required=True, help="CSS selector for one business card")
    p.add_argument("--name", required=True, help="CSS selector inside card for business name")
    p.add_argument("--category", default="")
    p.add_argument("--city", default="")
    p.add_argument("--address", default="")
    p.add_argument("--phone", default="")
    p.add_argument("--next", default="", help="Optional CSS selector for next-page link")
    p.add_argument("--pages", type=int, default=1)
    p.add_argument("--source", default="Permitted directory")
    p.add_argument("--output", default="listings.csv")
    args = p.parse_args()

    session = requests.Session()
    session.headers.update({"User-Agent": "BusinessListingsInternshipBot/1.0 (educational project)"})
    current, records = args.url, []
    for page in range(args.pages):
        if not allowed_by_robots(current):
            raise SystemExit(f"Robots rules do not allow fetching: {current}")
        response = session.get(current, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        cards = soup.select(args.card)
        for card in cards:
            name = text_of(card, args.name)
            if not name: continue
            records.append({
                "business_name": name,
                "category": text_of(card, args.category) or "Uncategorized",
                "city": text_of(card, args.city) or "Unknown",
                "address": text_of(card, args.address) or "Not provided",
                "phone": text_of(card, args.phone),
                "source": args.source
            })
        if not args.next: break
        link = soup.select_one(args.next)
        if not link or not link.get("href"): break
        current = urljoin(current, link["href"])
        time.sleep(2)  # be polite; also follow the site's published rate limits

    if not records:
        raise SystemExit("No records found. Check selectors and permitted access.")
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)
    print(f"Saved {len(records)} records to {args.output}. Import with scripts/import_csv.py.")

if __name__ == "__main__":
    main()
