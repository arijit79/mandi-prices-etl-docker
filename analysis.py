import pandas as pd
df = pd.read_csv("data/mandi_prices_etl_docker_cleaned.csv", parse_dates=["date"])
print(df.groupby("crop").agg(records=("record_id","count"), total=("price_per_quintal_inr","sum"), flag_rate=("price_above_msp","mean")).sort_values("total",ascending=False))
print(df.set_index("date").resample("M")["price_per_quintal_inr"].sum())
print("Correlation:", df[["price_per_quintal_inr","arrivals_quintal"]].corr().iloc[0,1])
