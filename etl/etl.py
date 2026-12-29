import os, pandas as pd
from sqlalchemy import create_engine
df = pd.read_csv("data/mandi_prices_etl_docker_cleaned.csv", parse_dates=["date"])
df["price_per_arrival"] = df["price_per_quintal_inr"] / df["arrivals_quintal"]
engine = create_engine(os.environ["DATABASE_URL"])
df.to_sql("mandi_prices", engine, if_exists="replace", index=False)
print(f"Loaded {len(df)} rows")
