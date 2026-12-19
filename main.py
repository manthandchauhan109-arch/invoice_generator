import streamlit as st

add_customer = st.Page(
    page="others/add_customer.py",
    title="Add customer",
    icon="🙍‍♂️",
    default=True,
)

generate_invoice = st.Page(
    page="others/generate_invoice.py",
    title="Generate invoice",
    icon="💵",
)

pg = st.navigation(
    {
        "Customer": [add_customer],
        "Invoice": [generate_invoice],
    }
)

pg.run()
