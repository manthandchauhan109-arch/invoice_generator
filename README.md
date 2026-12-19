# Invoice Generator App

A multi-page **Customer & Invoice Management** web app built with Python, [Streamlit](https://streamlit.io/), and [Pandas](https://pandas.pydata.org/). It uses `st.navigation` and `st.Page` in `main.py` to switch between adding customers and recording invoices backed by local CSV files.

## Features

- **Multi-Page Navigation (`main.py`)**:
  - **Add customer (`others/add_customer.py`)**: Register new customers (`Name`, `Address`, `Phone`, `Email`) stored in `customer.csv`, preserving phone numbers as text (`dtype=str`).
  - **Generate invoice (`others/generate_invoice.py`)**: Add invoice/product records (`id`, `product`, `name`, `description`, `price`) stored in `products.csv`.
- **Safe CSV Handling**: Automatically creates `customer.csv` and `products.csv` on the first submission if missing or empty.
- **Validation & Live Table Preview**: Checks required fields before saving and displays updated records with `st.dataframe`.

## Project Structure

```text
invoice_generator/
├── main.py                      # Streamlit multi-page navigation entrypoint
├── others/
│   ├── add_customer.py          # Add customer page (writes customer.csv)
│   └── generate_invoice.py      # Generate invoice page (writes products.csv)
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
└── README.md                    # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/invoice_generator.git
   cd invoice_generator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run main.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Fixes Applied

- **`main.py`**:
  - Fixed `st.page(...)` to `st.Page(...)` and `icone="💵"` to `icon="💵"`.
  - Unified page folder path to `others/` and removed unused top-level CSV reads.
- **`others/add_customer.py`**:
  - Added missing comma after `"Phone": [customer_phone]` and wrapped `"Address"` in a list.
  - Fixed `customer_df` vs `customers_df` variable typo so new rows are actually saved and displayed.
  - Added `load_customers()` with missing/empty file handling and `dtype=str` for phone numbers.
- **`others/generate_invoice.py`**:
  - Fixed `st.text.input(...)` to `st.text_input(...)` and `pd.datafram(...)` to `pd.DataFrame(...)`.
  - Unified reading and writing to `products.csv` via `load_invoices()` and added `index=False`.
  - Renamed `id` to `invoice_id` to avoid shadowing Python's built-in `id()`.
  - Added `st.dataframe(product_df)` preview after saving.
