import os

import requests
from flask import Flask, jsonify

app = Flask(__name__)

ORDERS_URL = os.environ.get("ORDERS_URL", "http://orders-api:8081")
FALLBACK_ITEMS = ["Headlamp", "Camp Stove", "Insulated Bottle"]


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/recommendations")
def recommendations():
    """Suggest the items with the most units sold, using the Orders API."""
    try:
        orders = requests.get(ORDERS_URL + "/orders", timeout=3).json()
        counts = {}
        for order in orders:
            counts[order["item"]] = counts.get(order["item"], 0) + order["quantity"]
        items = [name for name, _ in sorted(counts.items(), key=lambda kv: kv[1], reverse=True)]
    except Exception:
        items = FALLBACK_ITEMS
    return jsonify([{"item": item, "reason": "Customers also bought"} for item in items[:3]])


if __name__ == "__main__":
    # Demo server only. Debug mode stays off on purpose.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8082")))
