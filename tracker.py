import streamlit as st
import pandas as pd

st.set_page_config(page_title="Stock Portfolio Tracker", page_icon="📈")

st.title("📈 Stock Portfolio Tracker")

st.write("Enter your stock quantities to calculate your total investment.")

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 140,
    "MSFT": 420
}

portfolio = []

st.subheader("Available Stocks")

price_df = pd.DataFrame(
    {
        "Stock": stock_prices.keys(),
        "Price ($)": stock_prices.values()
    }
)

st.table(price_df)

st.subheader("Enter Quantity")

total = 0

for stock, price in stock_prices.items():
    qty = st.number_input(
        f"{stock} Quantity",
        min_value=0,
        step=1,
        key=stock
    )

    investment = qty * price

    portfolio.append(
        {
            "Stock": stock,
            "Price ($)": price,
            "Quantity": qty,
            "Investment ($)": investment
        }
    )

    total += investment

st.markdown("---")

st.subheader("Portfolio Summary")

portfolio_df = pd.DataFrame(portfolio)

st.dataframe(portfolio_df, use_container_width=True)

st.success(f"💰 Total Investment = ${total:.2f}")

if st.button("Save Portfolio"):
    portfolio_df.to_csv("portfolio.csv", index=False)
    st.success("Portfolio saved successfully as portfolio.csv")