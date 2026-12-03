from banking_data.bank import Bank
from banking_data.account import Account
from bank_simulations.automatic_simulation import simulate
import streamlit as st
import pandas as pd


if "bank" not in st.session_state:
    st.session_state["bank"] = Bank([
        Account("Dan", 120),
        Account("Maya", 45, 10),
        Account("Yoshi", 500, 200),
        Account("Noa", 56),
        Account("Avi", 20, 5),
    ])

bank = st.session_state["bank"]

df = pd.DataFrame([acc.to_dict() for acc in bank.account_list])
st.dataframe(df, hide_index=True)
