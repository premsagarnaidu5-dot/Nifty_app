import streamlit as st
import pandas as pd
import seaborn as sb
import matplotlib.pyplot as plt

# Set Streamlit page config
st.set_page_config(page_title="Nifty Stock Viewer", layout="wide")

# Load data
df = pd.read_csv("Nifty_Stocks.csv")
df.Date = pd.to_datetime(df.Date)

# Title
st.title("📈 Nifty Stock Trend Viewer")

# Category selection
categories = df.Category.unique()
selected_category = st.selectbox("Select a Category:", categories)

# Filter by selected category
filtered_by_category = df[df.Category == selected_category]

# Symbol selection
symbols = filtered_by_category.Symbol.unique()
selected_symbol = st.selectbox("Select a Symbol:", symbols)

# Filter by selected symbol
filtered_data = filtered_by_category[filtered_by_category.Symbol == selected_symbol]

# Plot
st.subheader(f"Closing Price Trend for {selected_symbol}")
fig, ax = plt.subplots(figsize=(12, 6))
sb.lineplot(x=filtered_data.Date, y=filtered_data.Close, ax=ax)
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)
