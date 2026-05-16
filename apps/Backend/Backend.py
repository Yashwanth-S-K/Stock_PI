import json
from datetime import datetime, timedelta
from functools import lru_cache
from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS

import AiFactor
import ETF
import apiCalls
import info
from local_db import init_db, load_data, save_data


BASE_DIR = Path(__file__).resolve().parent
INDUSTRIES_FILE = str(BASE_DIR / "databases" / "industries.csv")

app = Flask(__name__)
CORS(app)
init_db()


def string_response(payload):
    return jsonify(json.dumps(payload))


def next_id(rows, key):
    if not rows:
        return 0
    return max(int(row[key]) for row in rows) + 1


def parse_rules(raw_rules):
    if not raw_rules:
        return []

    if isinstance(raw_rules, list):
        return raw_rules

    try:
        return json.loads(f"[{raw_rules}]")
    except json.JSONDecodeError:
        return []


def serialize_rules(rules):
    if not rules:
        return ""
    return json.dumps(rules)[1:-1]


def canonical_rules(rules):
    return json.dumps(rules or [], sort_keys=True)


def parse_amount(value):
    if isinstance(value, (int, float)):
        return int(value)
    cleaned = str(value).strip().replace("$", "").replace(",", "")
    if cleaned == "":
        return 0
    return int(float(cleaned))


def build_etf_payload(row):
    return {
        "ETFID": str(row["ETFID"]),
        "UserID": str(row["UserID"]),
        "ETFName": row["ETFName"],
        "Amount": str(row["Amount"]),
        "Rules": parse_rules(row["Rules"]),
        "Date": row["CreationDate"],
    }


@lru_cache(maxsize=128)
def build_etf_result(user_id, etf_id, rules_json, date, amount):
    rules = json.loads(rules_json)
    etf_new = ETF.ETF(user_id, etf_id, rules, date, parse_amount(amount))
    etf_new.createETF()
    return etf_new.getPriceOverTime()


@app.route("/createName", methods=["POST"])
def create_name_and_amount():
    data = request.get_json()
    user_id, etf_name, amount = data["Data"]
    store = load_data()
    existing = next((row for row in store["etfs"] if str(row["UserID"]) == str(user_id) and row["ETFName"] == etf_name), None)

    if existing:
        return string_response({"status": "failure", "error": "Name already used by user"})

    etf_id = next_id(store["etfs"], "ETFID")
    store["etfs"].append(
        {
            "ETFID": etf_id,
            "UserID": user_id,
            "ETFName": etf_name,
            "Amount": amount,
            "Rules": "",
            "CreationDate": "2022-01-01",
        }
    )
    save_data(store)

    return string_response({"status": "success", "error": "successfully added ETF"})


@app.route("/createRules", methods=["POST"])
def create_rules():
    data = request.get_json()
    try:
        payload = build_etf_result(
            str(data["UserID"]),
            str(data["ETFid"]),
            canonical_rules(data["Rules"]),
            data["date"],
            str(data["amount"]),
        )
    except Exception:
        payload = {"Error": "Please try changing your rules as there is a contradiction causing problems"}

    return jsonify(payload)


@app.route("/compare", methods=["POST"])
def compare():
    data = request.get_json()
    date = data["date"]
    amount = parse_amount(data["amount"])
    etf1 = data["ETF 1"]
    etf2 = data["ETF 2"]

    try:
        first_payload = build_etf_result(
            str(etf1["UserID"]),
            str(etf1["ETFid"]),
            canonical_rules(etf1["Rules"]),
            date,
            amount,
        )
        second_payload = build_etf_result(
            str(etf2["UserID"]),
            str(etf2["ETFid"]),
            canonical_rules(etf2["Rules"]),
            date,
            amount,
        )
    except Exception:
        first_payload = {"Error": "Please try changing your rules as there is a contradiction causing problems"}
        second_payload = {}

    return jsonify({"ETF 1": first_payload, "ETF 2": second_payload})


@app.route("/tickerInfo", methods=["POST"])
def ticker_info():
    data = request.get_json()
    return jsonify(info.stockInformation(data["ticker"], INDUSTRIES_FILE))


@app.route("/news", methods=["POST"])
def news():
    data = request.get_json()
    return jsonify(info.newsInformation(data["category"]))


@app.route("/AI", methods=["POST"])
def ai():
    data = request.get_json()
    date = data["date"]
    seed_value = data["seedValue"]

    store = load_data()
    existing = next((row for row in store["ai_etfs"] if row["year"] == date), None)

    if existing:
        rules = parse_rules(existing["Rules"])
        return jsonify(aigraph(rules, date))

    ai_generator = AiFactor.AiFactor(date, seed_value, INDUSTRIES_FILE)
    payload = ai_generator.generateRandomETF()
    store["ai_etfs"].append({"year": date, "Rules": serialize_rules(payload["Rules"])})
    save_data(store)

    return jsonify(payload)


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    name, password = data["Data"]
    store = load_data()
    row = next(
        (
            account
            for account in store["accounts"]
            if account["Username"] == name and str(account["Password"]) == str(password)
        ),
        None,
    )

    if row is None:
        return string_response({"status": "failure", "error": "Username or Password incorrect"})

    return string_response({"status": "success", "id": str(row["UserID"])})


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username, email, password = data["Data"]
    store = load_data()

    if any(account["Email"] == email for account in store["accounts"]):
        return string_response({"status": "failure", "error": "email taken"})

    if any(account["Username"] == username for account in store["accounts"]):
        return string_response({"status": "failure", "error": "username taken"})

    user_id = next_id(store["accounts"], "UserID")
    store["accounts"].append(
        {"UserID": user_id, "Email": email, "Username": username, "Password": password}
    )
    save_data(store)

    return string_response({"status": "success", "error": "successfully signed up"})


@app.route("/getETFS", methods=["POST"])
def get_etfs():
    data = request.get_json()
    user_id = data["Data"][0]
    store = load_data()
    rows = sorted(
        [row for row in store["etfs"] if str(row["UserID"]) == str(user_id)],
        key=lambda row: int(row["ETFID"]),
    )

    if not rows:
        return string_response({"status": "failure", "error": "No ETFS made"})

    return string_response({"status": "success", "Data": [build_etf_payload(row) for row in rows]})


@app.route("/setRule", methods=["POST"])
def set_rule():
    data = request.get_json()
    etf_id, param1, param2, param3, rulecode = data["Data"]
    store = load_data()
    row = next((etf for etf in store["etfs"] if str(etf["ETFID"]) == str(etf_id)), None)
    existing_rules = parse_rules(row["Rules"] if row else "")

    params = [param1]
    if param2 != "":
        params.append(param2)
    if param3 != "":
        params.append(param3)
    existing_rules.append([str(rulecode), params])

    if row is not None:
        row["Rules"] = serialize_rules(existing_rules)
        save_data(store)

    return string_response({"status": "succesful"})


@app.route("/changename", methods=["POST"])
def changename():
    data = request.get_json()
    etf_id, new_name = data["Data"]
    store = load_data()
    row = next((etf for etf in store["etfs"] if str(etf["ETFID"]) == str(etf_id)), None)
    if row is not None:
        row["ETFName"] = new_name
        save_data(store)

    return string_response({"status": "succesful"})


@app.route("/changeamount", methods=["POST"])
def changeamount():
    data = request.get_json()
    etf_id, new_amount = data["Data"]
    store = load_data()
    row = next((etf for etf in store["etfs"] if str(etf["ETFID"]) == str(etf_id)), None)
    if row is not None:
        row["Amount"] = new_amount
        save_data(store)

    return string_response({"status": "succesful"})


@app.route("/clearrules", methods=["POST"])
def clearrules():
    data = request.get_json()
    etf_id = data["Data"][0]
    store = load_data()
    row = next((etf for etf in store["etfs"] if str(etf["ETFID"]) == str(etf_id)), None)
    if row is not None:
        row["Rules"] = ""
        save_data(store)

    return string_response({"status": "succesful"})


@app.route("/deleteetf", methods=["POST"])
def deleteetf():
    data = request.get_json()
    etf_id = data["Data"][0]
    store = load_data()
    store["etfs"] = [etf for etf in store["etfs"] if str(etf["ETFID"]) != str(etf_id)]
    save_data(store)

    return string_response({"status": "succesful"})


@app.route("/export", methods=["POST"])
def export():
    data = request.get_json()
    user_id, etf_name = data["Data"]
    store = load_data()
    rows = sorted(
        [
            row
            for row in store["etfs"]
            if str(row["UserID"]) == str(user_id) and row["ETFName"] == etf_name
        ],
        key=lambda row: int(row["ETFID"]),
    )

    if not rows:
        return string_response({"status": "failure", "error": "ETF not found"})

    return string_response({"status": "success", "Data": [build_etf_payload(row) for row in rows]})


@app.route("/import", methods=["POST"])
def import_etf():
    data = request.get_json()
    user_id, etf_name, amount_new, rules, creation_date = data["Data"]
    store = load_data()
    existing = next(
        (row for row in store["etfs"] if str(row["UserID"]) == str(user_id) and row["ETFName"] == etf_name),
        None,
    )

    if existing:
        return string_response({"status": "failure", "error": "Name already used by user"})

    etf_id = next_id(store["etfs"], "ETFID")
    store["etfs"].append(
        {
            "ETFID": etf_id,
            "UserID": user_id,
            "ETFName": etf_name,
            "Amount": amount_new,
            "Rules": serialize_rules(rules),
            "CreationDate": creation_date,
        }
    )
    save_data(store)

    return string_response({"status": "success", "error": " ETF added"})


def aigraph(rules, date):
    etf_new = ETF.ETF("0", "0", rules, date, 1000000)
    etf_new.createETF()
    begin_date = datetime.strptime(date, "%Y-%m-%d")
    projected_end_date = begin_date + timedelta(365)
    latest_price_date = apiCalls.getLatestPriceDate()
    if latest_price_date is not None:
        latest_dt = datetime.strptime(latest_price_date, "%Y-%m-%d")
        projected_end_date = min(projected_end_date, latest_dt)
    end_date = datetime.strftime(projected_end_date, "%Y-%m-%d")
    payload = etf_new.wowFactor(end_date)
    payload["Rules"] = rules
    return payload


if __name__ == "__main__":
    app.run("127.0.0.1", 6969, debug=True)
