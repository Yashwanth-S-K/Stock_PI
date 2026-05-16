import csv
import io
import zipfile
from bisect import bisect_right
from datetime import datetime
from functools import lru_cache
from pathlib import Path

import requests

from dbpass import getapi


SESSION = requests.Session()
SESSION.trust_env = False
BASE_URL = "https://prod.simfin.com/api/bulk-download/s3"
CACHE_DIR = Path(__file__).resolve().parents[2] / ".simfin-cache"


DATASETS = {
    "companies": {"filename": "us-companies.csv", "params": {"dataset": "companies", "market": "us"}},
    "shareprices": {"filename": "us-shareprices-daily.csv", "params": {"dataset": "shareprices", "variant": "daily", "market": "us"}},
    "income": {"filename": "us-income-annual.csv", "params": {"dataset": "income", "variant": "annual", "market": "us"}},
}


def _download_dataset(name):
    api_key = getapi()
    if not api_key:
        raise RuntimeError("SimFin API key is not configured")

    spec = DATASETS[name]
    response = SESSION.get(
        BASE_URL,
        params=spec["params"],
        headers={"Authorization": "api-key " + api_key},
        timeout=120,
    )
    response.raise_for_status()

    CACHE_DIR.mkdir(exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
        archive.extractall(CACHE_DIR)


def ensure_dataset(name):
    CACHE_DIR.mkdir(exist_ok=True)
    path = CACHE_DIR / DATASETS[name]["filename"]
    if not path.exists():
        _download_dataset(name)
    return path


@lru_cache(maxsize=1)
def load_companies():
    path = ensure_dataset("companies")
    companies = {}
    with path.open("r", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        for row in reader:
            ticker = row["Ticker"].strip()
            industry = row["IndustryId"].strip()
            if not ticker or not industry:
                continue
            companies[ticker] = row
    return companies


@lru_cache(maxsize=1)
def load_income():
    path = ensure_dataset("income")
    income_rows = {}
    with path.open("r", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        for row in reader:
            ticker = row["Ticker"].strip()
            fiscal_year = row["Fiscal Year"].strip()
            if not ticker or not fiscal_year:
                continue
            income_rows.setdefault(ticker, []).append(row)

    for ticker in income_rows:
        income_rows[ticker].sort(key=lambda item: item["Fiscal Year"])
    return income_rows


@lru_cache(maxsize=1)
def load_shareprices():
    path = ensure_dataset("shareprices")
    prices = {}
    with path.open("r", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        for row in reader:
            ticker = row["Ticker"].strip()
            if not ticker:
                continue
            prices.setdefault(ticker, []).append(row)

    for ticker in prices:
        prices[ticker].sort(key=lambda item: item["Date"])
    return prices


def get_all_tickers():
    return list(load_companies().keys())


def get_company(ticker):
    return load_companies().get(ticker)


def get_companies_by_industry_prefix(prefix):
    prefix = str(prefix)
    return [ticker for ticker, row in load_companies().items() if row["IndustryId"].startswith(prefix)]


def _parse_float(value):
    if value in (None, ""):
        return None
    return float(value)


def _price_from_row(row):
    adjusted_close = _parse_float(row.get("Adj. Close"))
    if adjusted_close is not None:
        return adjusted_close
    return _parse_float(row.get("Close"))


@lru_cache(maxsize=1)
def load_shareprice_dates():
    return {
        ticker: [row["Date"] for row in rows]
        for ticker, rows in load_shareprices().items()
    }


@lru_cache(maxsize=1)
def load_income_by_year():
    annual = {}
    for ticker, rows in load_income().items():
        by_year = {}
        for row in rows:
            by_year[row["Fiscal Year"]] = row
        annual[ticker] = by_year
    return annual


def _price_row_for_date(ticker, date):
    rows = load_shareprices().get(ticker, [])
    if not rows:
        return None
    dates = load_shareprice_dates().get(ticker, [])
    if not dates:
        return None
    index = bisect_right(dates, date) - 1
    if index < 0:
        return None
    return rows[index]


def get_price_history(tickers, start_date, end_date):
    result = {}
    for ticker in tickers:
        rows = load_shareprices().get(ticker, [])
        history = {}
        for row in rows:
            date = row["Date"]
            if start_date <= date <= end_date:
                price = _price_from_row(row)
                if price is not None:
                    history[date] = price
        if history:
            result[ticker] = history
    return result


def get_share_market_earn(tickers, date):
    income_rows = load_income_by_year()
    result = {}
    year = str(datetime.strptime(date, "%Y-%m-%d").year)

    for ticker in tickers:
        price_row = _price_row_for_date(ticker, date)
        if price_row is None:
            continue

        close_price = _price_from_row(price_row)
        shares_outstanding = _parse_float(price_row["Shares Outstanding"])
        raw_close = _parse_float(price_row["Close"])
        market_cap = raw_close * shares_outstanding if raw_close is not None and shares_outstanding is not None else None

        earnings = None
        annual_rows = income_rows.get(ticker, {})
        for fiscal_year in sorted(annual_rows.keys()):
            if fiscal_year <= year:
                row = annual_rows[fiscal_year]
                earnings = _parse_float(row["Operating Income (Loss)"])
                if earnings is None:
                    earnings = _parse_float(row["Revenue"])

        result[ticker] = [close_price, market_cap, earnings]

    return result


@lru_cache(maxsize=1)
def get_latest_price_date():
    latest = None
    for rows in load_shareprices().values():
        if rows:
            date = rows[-1]["Date"]
            if latest is None or date > latest:
                latest = date
    return latest


def get_companies_by_revenue(year):
    result = {}
    for ticker, rows in load_income().items():
        for row in rows:
            if row["Fiscal Year"] == str(year):
                revenue = _parse_float(row["Revenue"])
                if revenue is not None:
                    result[ticker] = revenue
                break
    return dict(sorted(result.items(), key=lambda item: item[1], reverse=True))
