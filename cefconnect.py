import argparse
import csv
from datetime import datetime, date

import requests

BASE_URL = "https://www.cefconnect.com/api/v3/PriceHistory"


def parse_date(s):
    return datetime.strptime(s, "%Y-%m-%d").date()


def fetch_month(ticker, month, year):
    """Fetch 1-month price history starting from the given month."""
    date_param = f"{month:02d}-01-{year}"
    url = f"{BASE_URL}/{ticker}/1M/{date_param}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept": "application/json",
        "Referer": f"https://www.cefconnect.com/fund/{ticker}",
    }
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.json().get("Data", [])


def main():
    parser = argparse.ArgumentParser(description="Scrape CEFConnect price history data.")
    parser.add_argument("-t", "--ticker", required=True, help="Fund ticker symbol (e.g. ACV)")
    parser.add_argument("-s", "--start-date", required=True, type=parse_date,
                        help="Start date in YYYY-MM-DD format")
    parser.add_argument("-e", "--end-date", type=parse_date, default=date.today(),
                        help="End date in YYYY-MM-DD format (default: today)")
    parser.add_argument("-o", "--output", default=None,
                        help="Output CSV file path (default: {TICKER}_price_history.csv)")
    args = parser.parse_args()

    ticker = args.ticker.upper()
    start = args.start_date
    end = args.end_date
    output_file = args.output or f"{ticker}_price_history.csv"

    all_rows = []
    seen_dates = set()

    year, month = start.year, start.month
    while (year, month) <= (end.year, end.month):
        print(f"Fetching {ticker} data for {month:02d}/{year}...")
        try:
            data = fetch_month(ticker, month, year)
            for entry in data:
                dt_str = entry["DataDateDisplay"]
                dt = datetime.strptime(dt_str, "%m/%d/%Y").date()
                if dt_str not in seen_dates and start <= dt <= end:
                    seen_dates.add(dt_str)
                    all_rows.append({
                        "Date": dt_str,
                        "NAV": entry["NAVData"],
                        "Price": entry["Data"],
                        "Discount": entry["DiscountData"],
                    })
        except requests.RequestException as e:
            print(f"  Error fetching {month:02d}/{year}: {e}")

        if month == 12:
            year += 1
            month = 1
        else:
            month += 1

    all_rows.sort(key=lambda r: datetime.strptime(r["Date"], "%m/%d/%Y"))

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Date", "NAV", "Price", "Discount"])
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"\nDone! {len(all_rows)} rows written to {output_file}")


if __name__ == "__main__":
    main()
