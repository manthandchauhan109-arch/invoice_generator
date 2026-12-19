# Invoice Generator App

A multi-page **Customer & Invoice Management** web app navigation starter built with Python, [Streamlit](https://streamlit.io/), [Pandas](https://pandas.pydata.org/), and [FPDF2](https://py-pdf.github.io/fpdf2/).

## Features

- **Multi-Page Navigation (`main.py`)** using `st.navigation` and `st.Page`:
  - **Add customer (`others/add_customer.py`)**: Placeholder page for registering customers (`customer.csv`).
  - **Generate invoice (`others/generate_invoice.py`)**: Placeholder page for generating PDF invoices (`products.csv`).

## Project Structure

```text
invoice_generator/
├── main.py                      # Streamlit multi-page navigation entrypoint
├── others/
│   ├── add_customer.py          # Add customer page (placeholder)
│   └── generate_invoice.py      # Generate invoice page (placeholder)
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

Compared to the initial draft snippet, the following issues were fixed so the navigation app launches cleanly:
- Fixed `st.page(...)` to `st.Page(...)` (capital `P`).
- Fixed `icone="💵"` typo to `icon="💵"`.
- Unified the page folder path from mixed `others/` and `other/` to `others/`.
- Removed unused top-level `pd.read_csv("customer.csv")` and `pd.read_csv("products.csv")` calls in `main.py` so the entrypoint does not crash when CSV files are absent.
- Added placeholder page files under `others/` so `streamlit run main.py` runs immediately until the full page implementations are added.
