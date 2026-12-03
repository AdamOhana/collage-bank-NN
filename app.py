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

@st.dialog("error dialog")
def error_dialog(e):
    st.text(e)
    if st.button("okay..."):
        st.session_state["active_action"] = None
        st.rerun()


def render_add_account():
    owner = st.text_input("Owner name")
    if st.button("Confirm Add"):
        if owner:
            bank.create_account(owner)
            st.session_state["active_action"] = None
            st.rerun()


def render_simulate():
    months = st.number_input("Months", min_value=1, value=10, step=1)
    if st.button("Confirm Simulate"):
        simulate(bank, int(months))
        st.session_state["active_action"] = None
        st.rerun()


def render_delete_account():
    index = st.number_input("account id (index)", min_value=0, step=1)
    if st.button("Confirm delete"):
        if index is not None:
            try:
                bank.delete_account(index)
                st.session_state["active_action"] = None
                st.rerun()
            except (IndexError, ValueError) as e:
                error_dialog(e)

ACTIONS = {
    "Add Account": render_add_account,
    "Simulate": render_simulate,
    "Delete Account": render_delete_account,
    # "Deposit": render_deposit,
}

# 4. Render the row of buttons
cols = st.columns(len(ACTIONS))
for col, label in zip(cols, ACTIONS):
    if col.button(label, use_container_width=True):
        st.session_state["active_action"] = label

# 5. Render the active form below the buttons
active = st.session_state["active_action"]
if active in ACTIONS:
    st.divider()
    ACTIONS[active]()
