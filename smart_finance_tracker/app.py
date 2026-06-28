import streamlit as st 
import pandas as pd
from databse.db import DatabaseManager

db = DatabaseManager()

st.title("💰 Smart Personal Finance Tracker")

amount = st.number_input("Enter amount",min_value = 0.0)

category = st.selectbox("Select Category", ["Food", "Travel", "Shopping", "Bills", "Salary", "Other"])

transaction_type = st.selectbox("Select Transaction type",["Income","Expense"])

date = st.date_input("Select Date")


if st.button("Add transaction"):
    db.add_transactions(amount , category , transaction_type , str(date))
    st.success("Transaction added successfully")


    
if st.button("Show transactions"):  
     transaction = db.get_all_transactions()
     
     df = pd.DataFrame(transaction , columns=[
        "ID",
        "Amount",
        "Category",
        "Type",
        "Date"
    ])
     
     st.subheader("📋 Transaction history")

     
     display_df = df.drop(columns = ["ID"])

     st.dataframe(display_df)






