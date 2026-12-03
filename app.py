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

if "active_action" not in st.session_state:
    st.session_state["active_action"] = None

ACTIONS = {
    "Add Account": render_add_account,
    "Simulate": render_simulate,
    "Delete Account": render_delete_account,
cols = st.columns(len(ACTIONS))
for col, label in zip(cols, ACTIONS):
    if col.button(label, use_container_width=True):
        st.session_state["active_action"] = label
active = st.session_state["active_action"]
if active in ACTIONS:
    st.divider()
    ACTIONS[active]()