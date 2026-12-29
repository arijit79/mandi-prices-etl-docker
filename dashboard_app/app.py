import pandas as pd, streamlit as st
st.title("Mandi Crop Price ETL and Farmer Realisation Analysis")
df = pd.read_csv("data/mandi_prices_etl_docker_cleaned.csv")
st.metric("Total price per quintal INR", f"{df['price_per_quintal_inr'].sum():,.0f}")
st.bar_chart(df.groupby("crop")["price_per_quintal_inr"].sum())
st.dataframe(df.head(50))
