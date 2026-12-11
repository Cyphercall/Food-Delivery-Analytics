import sqlite3
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
csv_path = root / "data" / "food_delivery_orders.csv"
db_path = root / "data" / "food_delivery.db"
schema_path = root / "sql" / "schema.sql"

df = pd.read_csv(csv_path)
con = sqlite3.connect(db_path)
con.executescript(schema_path.read_text(encoding="utf-8").split("-- Example business questions:")[0])
df.to_sql("food_delivery_orders", con, if_exists="replace", index=False)
con.close()
print(f"Loaded {len(df):,} records into {db_path}")
