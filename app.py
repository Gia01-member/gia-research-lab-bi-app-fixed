
import os
import pandas as pd
from flask import Flask, jsonify

app = Flask(__name__)

DATA_DIR = "data"

FILES = {
"first":"First-seo_research_lab_dashboard_v2.xlsx",
"second":"Second-seo_research_lab_architecture.xlsx",
"third":"Third-seo_research_lab_input_with_weekly_report.xlsx"
}

def status():
    s = {}
    for k,v in FILES.items():
        s[v] = os.path.exists(os.path.join(DATA_DIR,v))
    return s

@app.route("/health")
def health():
    return jsonify({"status":"ok","files":status()})

@app.route("/")
def dashboard():
    return f"Gia Research Lab BI App running. File status: {status()}"
