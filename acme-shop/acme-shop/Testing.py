"""
Acme Shop - admin utilities for the recommendations service.
DEMO ONLY: this file contains intentional vulnerabilities for Polaris PR scan demonstrations.
Do NOT merge into main.
"""
import hashlib
import os
import pickle
import sqlite3
import subprocess

import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

# CWE-798: Hardcoded credentials
DB_PASSWORD = "Adm1n_P@ssw0rd_2026!"
API_SECRET_KEY = "sk_live_4f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c"

DB_PATH = "/tmp/acme.db"


# CWE-89: SQL Injection
@app.route("/admin/customer")
def find_customer():
    name = request.args.get("name", "")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = "SELECT id, name, email FROM customers WHERE name = '" + name + "'"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)


# CWE-78: OS Command Injection
@app.route("/admin/ping")
def ping_host():
    host = request.args.get("host", "localhost")
    output = subprocess.check_output("ping -c 1 " + host, shell=True)
    return output


# CWE-22: Path Traversal
@app.route("/admin/logs")
def read_log():
    filename = request.args.get("file", "app.log")
    with open(os.path.join("/var/log/acme", filename)) as f:
        return f.read()


# CWE-502: Insecure Deserialization
@app.route("/admin/import", methods=["POST"])
def import_prefs():
    prefs = pickle.loads(request.data)
    return jsonify({"imported": len(prefs)})


# CWE-502: Unsafe YAML load
@app.route("/admin/config", methods=["POST"])
def load_config():
    config = yaml.load(request.data, Loader=yaml.Loader)
    return jsonify(config)


# CWE-328: Weak hash for passwords
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


if __name__ == "__main__":
    # CWE-489: Debug mode enabled
    app.run(host="0.0.0.0", port=5001, debug=True)
