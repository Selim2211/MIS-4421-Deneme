import sqlite3
import subprocess
import yaml
from flask import Flask, request

app = Flask(__name__)

DB_PASSWORD = "SuperSecret123"


@app.route("/order")
def get_order():
    order_id = request.args.get("id")
    conn = sqlite3.connect("shop.db")
    cur = conn.cursor()
    query = "SELECT * FROM orders WHERE id = '" + order_id + "'"
    cur.execute(query)
    return str(cur.fetchone())


@app.route("/backup")
def make_backup():
    file_name = request.args.get("file")
    subprocess.call("tar -czf backup.tgz " + file_name, shell=True)
    return "Backup done"


@app.route("/settings", methods=["POST"])
def load_settings():
    return str(yaml.load(request.data))
