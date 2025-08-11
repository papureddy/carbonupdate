import streamlit as st
from PIL import Image
from pymongo import MongoClient
from datetime import datetime
import re

client = MongoClient("mongodb+srv://<username>:<password>@cluster0.mongodb.net/")
db = client["CarbonApp"]
donation_col = db["donations"]

def show_qr_and_form():
    st.title("Donate via UPI QR Code")
    qr = Image.open("media/GooglePay_QR.webp")
    st.image(qr, caption="Scan with UPI app", use_column_width=False)
    st.markdown("**UPI ID**: `yourupi@bank` (if QR isn’t visible)")

    with st.form("donation_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone Number")
        amount = st.number_input("Amount (₹)", min_value=1)
        txn_id = st.text_input("Transaction ID")
        submit = st.form_submit_button("Confirm Donation")

    if submit:
        if not all([name, email, phone, amount, txn_id]):
            st.warning("Fill all the fields.")
        elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            st.warning("Invalid email.")
        elif not (phone.isdigit() and len(phone) == 10):
            st.warning("Invalid phone number.")
        else:
            donation_col.insert_one({
                "name": name,
                "email": email,
                "phone": phone,
                "amount": amount,
                "txn_id": txn_id,
                "timestamp": datetime.now()
            })
            st.success(f"Thanks {name}! Donation of ₹{amount} recorded.")
            return name, email, amount
    return None, None, None

