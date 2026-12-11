from flask import Flask, render_template, request, jsonify
from analytics import load_data, build_kpis, build_charts, build_table
from datetime import date

app = Flask(__name__)

@app.route("/")
def index():
    df = load_data()
    cities = sorted(df["city"].dropna().unique().tolist())
    cuisines = sorted(df["cuisine"].dropna().unique().tolist())
    return render_template("index.html", cities=cities, cuisines=cuisines, today=date.today().isoformat())

@app.route("/api/dashboard")
def dashboard_api():
    df = load_data()
    city = request.args.get("city", "All")
    cuisine = request.args.get("cuisine", "All")
    status = request.args.get("status", "All")
    start = request.args.get("start", "")
    end = request.args.get("end", "")
    if city != "All": df = df[df.city == city]
    if cuisine != "All": df = df[df.cuisine == cuisine]
    if status != "All": df = df[df.order_status == status]
    if start: df = df[df.order_date >= start]
    if end: df = df[df.order_date <= end]
    return jsonify({
        "kpis": build_kpis(df),
        "charts": build_charts(df),
        "table": build_table(df)
    })

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
