# CEFConnect Price History

CLI tool to fetch historical price data (NAV, market price, and discount/premium) from [CEFConnect](https://www.cefconnect.com/) for closed-end funds.

## Requirements

- Python 3.8+
- [requests](https://pypi.org/project/requests/)

```sh
pip install requests
```

## Usage

```sh
python cefconnect.py -t TICKER -s START_DATE [-e END_DATE] [-o OUTPUT]
```

| Flag | Description | Required |
|------|-------------|----------|
| `-t, --ticker` | Fund ticker symbol (e.g. `ACV`) | Yes |
| `-s, --start-date` | Start date in `YYYY-MM-DD` format | Yes |
| `-e, --end-date` | End date in `YYYY-MM-DD` format (default: today) | No |
| `-o, --output` | Output CSV file path (default: `{TICKER}_price_history.csv`) | No |

## Examples

Fetch ACV data from Jan 2025 to today:

```sh
python cefconnect.py -t ACV -s 2025-01-01
```

Fetch a specific date range with custom output:

```sh
python cefconnect.py -t ACV -s 2025-01-01 -e 2025-06-30 -o acv_h1_2025.csv
```

## Output

The CSV contains the following columns:

| Column | Description |
|--------|-------------|
| Date | Trading date |
| NAV | Net asset value |
| Price | Market price |
| Discount | Discount (negative) or premium (positive) percentage |
