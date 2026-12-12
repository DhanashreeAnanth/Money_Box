
import streamlit as st
import math

st.title("💰 MoneyBox - Smart Savings")

st.write("Save small amounts automatically!")

amount = st.number_input(
    "Enter your purchase amount (₹)",
    min_value=1.0,
    value=180.0
)

round_to = st.selectbox(
    "Choose round-up amount",
    [10, 50, 100, 500]
)

rounded_amount = math.ceil(amount / round_to) * round_to

savings = rounded_amount - amount

st.divider()

st.metric("Purchase Amount", f"₹{amount:,.2f}")
st.metric("Rounded Amount", f"₹{rounded_amount:,.2f}")
st.metric("Your Savings", f"₹{savings:,.2f}")

st.success(
    f"You saved ₹{savings:,.2f}!"
)
