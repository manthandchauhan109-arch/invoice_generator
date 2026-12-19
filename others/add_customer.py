import os
import streamlit as st
import pandas as pd

CSV_FILE = "customer.csv"
COLUMNS = ["Name", "Address", "Phone", "Email"]


def load_customers():
    """Read existing customer data; return an empty DataFrame if missing or empty."""
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        return pd.read_csv(CSV_FILE, dtype=str)
    return pd.DataFrame(columns=COLUMNS)


# Read existing customer data
customers_df = load_customers()

# Display a title and description
st.title("Add New Customer")
st.write("Please fill out the form below to add a new customer.")

# Create input fields for customer data
customer_name = st.text_input("Customer name")
customer_address = st.text_area("Customer address")
customer_email = st.text_input("Customer email")
customer_phone = st.text_input("Customer phone number")

# Check if the user has submitted the form
if st.button("Add customer"):
    # Check that required fields are not empty
    if customer_name.strip() and customer_email.strip() and customer_phone.strip():
        # Create a new customer row
        new_customer = pd.DataFrame({
            "Name": [customer_name.strip()],
            "Address": [customer_address.strip()],
            "Phone": [customer_phone.strip()],
            "Email": [customer_email.strip()],
        })

        # Concatenate the new customer data with the existing DataFrame
        customers_df = pd.concat([customers_df, new_customer], ignore_index=True)

        # Save the updated DataFrame back to the CSV file
        customers_df.to_csv(CSV_FILE, index=False)

        # Show success message
        st.success("Customer added successfully!")

        # Show the updated customer list
        st.dataframe(customers_df)
    else:
        st.error("Please fill in name, email, and phone before submitting.")
