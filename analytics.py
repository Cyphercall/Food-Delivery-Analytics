import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "food_delivery_orders.csv"

def load_data():
    df = pd.read_csv(DATA_PATH)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce").dt.strftime("%Y-%m-%d")
    for col in ["subtotal","discount","delivery_fee","tax","order_value","delivery_minutes","distance_km","prep_minutes","rating"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna(subset=["order_id","order_date"])

def build_kpis(df):
    delivered = df[df.order_status == "Delivered"]
    revenue = delivered.order_value.sum()
    orders = len(df)
    delivered_count = len(delivered)
    customers = df.customer_id.nunique()
    avg_order = delivered.order_value.mean() if delivered_count else 0
    avg_delivery = delivered.delivery_minutes.mean() if delivered_count else 0
    avg_rating = delivered.rating.mean() if delivered_count else 0
    return {
        "orders": int(orders), "revenue": round(float(revenue),2),
        "customers": int(customers), "avg_order_value": round(float(avg_order),2),
        "delivery_time": round(float(avg_delivery),1), "rating": round(float(avg_rating),2),
        "completion_rate": round(delivered_count / orders * 100,1) if orders else 0
    }

def build_charts(df):
    delivered = df[df.order_status == "Delivered"]
    daily = delivered.groupby("order_date").agg(revenue=("order_value","sum"), orders=("order_id","count")).reset_index().sort_values("order_date")
    # Aggregate daily values into month labels for a readable trend chart.
    delivered = delivered.copy()
    delivered["month"] = pd.to_datetime(delivered.order_date).dt.strftime("%b %Y")
    monthly = delivered.groupby("month").agg(revenue=("order_value","sum"), orders=("order_id","count")).reset_index()
    cuisine = delivered.groupby("cuisine").order_value.sum().sort_values(ascending=False)
    city = delivered.groupby("city").order_value.sum().sort_values(ascending=False)
    status = df.order_status.value_counts()
    payment = df.payment_method.value_counts()
    return {
        "monthly_labels": monthly.month.tolist(), "monthly_revenue": [round(float(x),2) for x in monthly.revenue],
        "monthly_orders": [int(x) for x in monthly.orders],
        "cuisine_labels": cuisine.index.tolist(), "cuisine_values": [round(float(x),2) for x in cuisine.values],
        "city_labels": city.index.tolist(), "city_values": [round(float(x),2) for x in city.values],
        "status_labels": status.index.tolist(), "status_values": [int(x) for x in status.values],
        "payment_labels": payment.index.tolist(), "payment_values": [int(x) for x in payment.values]
    }

def build_table(df):
    cols = ["order_id","order_date","city","restaurant","cuisine","order_status","order_value","delivery_minutes","rating"]
    out = df.sort_values("order_date", ascending=False)[cols].head(12).copy()
    out["order_value"] = out.order_value.round(2)
    out["delivery_minutes"] = out.delivery_minutes.round(0).astype(int)
    out["rating"] = out.rating.astype(int)
    return out.fillna("").to_dict(orient="records")
