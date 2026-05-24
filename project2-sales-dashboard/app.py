import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns

st.set_page_config(page_title="Sales Dashboard", page_icon="💰", layout="wide")
st.title("💰 Sales Trend Analytics Dashboard")
st.markdown("Interactive sales performance dashboard — filter by region, product, and time period.")

# ── Load data ─────────────────────────────────────────────────────
@st.cache_data
def load():
    df = pd.read_csv("data/sales.csv", parse_dates=["Date"])
    return df

df = load()

# ── Sidebar filters ───────────────────────────────────────────────
st.sidebar.header("🔍 Filters")
regions  = st.sidebar.multiselect("Region",  df["Region"].unique(),  default=df["Region"].unique())
products = st.sidebar.multiselect("Product", df["Product"].unique(), default=df["Product"].unique())
quarters = st.sidebar.multiselect("Quarter", sorted(df["Quarter"].unique()), default=sorted(df["Quarter"].unique()))

fdf = df[
    df["Region"].isin(regions) &
    df["Product"].isin(products) &
    df["Quarter"].isin(quarters)
]

# ── KPIs ──────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Revenue",   f"${fdf['Revenue'].sum():,.0f}")
k2.metric("Total Orders",    f"{len(fdf):,}")
k3.metric("Units Sold",      f"{fdf['UnitsSold'].sum():,}")
k4.metric("Avg Order Value", f"${fdf['Revenue'].mean():,.0f}")
k5.metric("Return Rate",     f"{fdf['ReturnFlag'].mean():.1%}")

st.markdown("---")

# ── Monthly Revenue Trend ─────────────────────────────────────────
monthly = fdf.groupby("Month")["Revenue"].sum().reset_index()
month_names = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",
               7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
monthly["MonthName"] = monthly["Month"].map(month_names)

c1, c2 = st.columns(2)

with c1:
    st.subheader("📈 Monthly Revenue Trend")
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(monthly["Month"], monthly["Revenue"], marker="o", color="steelblue", linewidth=2)
    ax.fill_between(monthly["Month"], monthly["Revenue"], alpha=0.15, color="steelblue")
    ax.set_xticks(monthly["Month"])
    ax.set_xticklabels(monthly["MonthName"], rotation=45)
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    ax.set_title("Revenue by Month")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    st.pyplot(fig)

with c2:
    st.subheader("🗺️ Revenue by Region")
    reg = fdf.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
    fig2, ax2 = plt.subplots(figsize=(6, 3.5))
    colors = ["#2196F3","#4CAF50","#FF9800","#E91E63"]
    ax2.bar(reg.index, reg.values, color=colors)
    ax2.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    ax2.set_title("Revenue by Region")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    st.pyplot(fig2)

c3, c4 = st.columns(2)

with c3:
    st.subheader("📦 Revenue by Product")
    prod = fdf.groupby("Product")["Revenue"].sum().sort_values()
    fig3, ax3 = plt.subplots(figsize=(6, 3.5))
    ax3.barh(prod.index, prod.values, color="teal")
    ax3.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    ax3.set_title("Product Revenue")
    st.pyplot(fig3)

with c4:
    st.subheader("🏆 Top Salesperson")
    sp = fdf.groupby("Salesperson")["Revenue"].sum().sort_values(ascending=False)
    fig4, ax4 = plt.subplots(figsize=(6, 3.5))
    bars = ax4.bar(sp.index, sp.values, color=["gold","silver","#cd7f32","steelblue","teal"])
    ax4.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    ax4.set_title("Revenue by Salesperson")
    st.pyplot(fig4)

# ── Quarterly comparison ──────────────────────────────────────────
st.markdown("---")
st.subheader("📊 Quarterly Revenue Breakdown by Product")
pivot = fdf.pivot_table(values="Revenue", index="Product", columns="Quarter", aggfunc="sum").fillna(0)
fig5, ax5 = plt.subplots(figsize=(10, 4))
pivot.plot(kind="bar", ax=ax5, colormap="Set2", edgecolor="white")
ax5.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax5.set_xlabel("Product")
ax5.set_title("Revenue by Product & Quarter")
ax5.legend(title="Quarter", labels=["Q1","Q2","Q3","Q4"])
plt.xticks(rotation=0)
st.pyplot(fig5)

# ── Raw data ──────────────────────────────────────────────────────
st.markdown("---")
with st.expander("📋 View Raw Data"):
    st.dataframe(fdf.reset_index(drop=True), use_container_width=True)
    csv = fdf.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download Filtered Data", csv, "filtered_sales.csv", "text/csv")
