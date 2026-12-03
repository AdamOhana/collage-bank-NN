from banking_data.bank import Bank
from banking_data.account import Account
from bank_simulations.automatic_simulation import simulate
import streamlit as st
import pandas as pd

left_column, right_column = st.columns(2)
# You can use a column just like st.sidebar:
left_column.button('Press me!')
btn = st.button("hey")

if btn:
    print("press")
# Or even better, call Streamlit functions inside a "with" block:
with right_column:
    chosen = st.radio(
        'Sorting hat',
        ("Gryffindor", "Ravenclaw", "Hufflepuff", "Slytherin"))
    st.write(f"You are in {chosen} house!")