# 💰 Sales Trend Analytics Dashboard

An interactive multi-page sales dashboard built with Python and Streamlit. Visualizes revenue trends, regional performance, product breakdown, and salesperson KPIs.

## 🚀 Features
- KPI summary cards (Revenue, Orders, Return Rate, Avg Order Value)
- Monthly revenue trend line chart
- Revenue breakdown by Region, Product, Salesperson
- Quarterly product comparison (grouped bar chart)
- Sidebar filters (Region, Product, Quarter)
- Download filtered data as CSV

## 🛠️ Tech Stack
`Python` `pandas` `NumPy` `Matplotlib` `Seaborn` `Streamlit`

## ▶️ How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Generate sample data
python generate_data.py

# 3. Launch the dashboard
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

## 📁 Project Structure
```
project2-sales-dashboard/
│
├── data/
│   └── sales.csv             ← 1,000 sample sales records
│
├── generate_data.py          ← creates sample CSV
├── app.py                    ← Streamlit dashboard
├── requirements.txt
└── README.md
```
