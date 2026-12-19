import os
import streamlit as st
import pandas as pd

CSV_FILE = "products.csv"
COLUMNS = ["id", "product", "name", "description", "price"]


def load_invoices():
    """Read existing invoice/product records; return an empty DataFrame if missing or empty."""
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        return pd.read_csv(CSV_FILE)
    return pd.DataFrame(columns=COLUMNS)


product_df = load_invoices()

st.title("Invoice")
st.caption("Fill the details below!")

invoice_id = st.number_input("Invoice ID", min_value=101, step=1)
product = st.text_input("Product name")
name = st.text_input("Customer name")
description = st.text_area("Product description")
price = st.number_input("Price", min_value=1, step=1)

if st.button("Add invoice"):
    if invoice_id and product.strip() and price:
        new_product = pd.DataFrame({
            "id": [int(invoice_id)],
            "product": [product.strip()],
            "name": [name.strip()],
            "description": [description.strip()],
            "price": [int(price)],
        })

        product_df = pd.concat([new_product, product_df], ignore_index=True)
        product_df.to_csv(CSV_FILE, index=False)

        st.success("Invoice details added!")
        st.dataframe(product_df)
    else:
        st.error("Please fill all the details.")
