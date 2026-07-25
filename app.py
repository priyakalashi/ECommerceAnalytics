import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration
st.set_page_config(page_title="E-commerce Analytics", layout="wide")
st.title("🛍️ E-commerce Sales Performance Dashboard")

# 2. Optimized Data Loading
@st.cache_data
def load_ecommerce_data():
    df = pd.read_csv("ecommerce_data.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

df = load_ecommerce_data()

# 3. Sidebar Navigation Filters
st.sidebar.header("Global Filters")
selected_region = st.sidebar.selectbox(
    "Select Sales Region:",
    options=["All Regions"] + list(df["Region"].unique())
)

# Apply Filter Logic
if selected_region != "All Regions":
    filtered_df = df[df["Region"] == selected_region]
else:
    filtered_df = df

# 4. KPI Top Metrics Cards
total_revenue = filtered_df["Revenue"].sum()
total_items = filtered_df["Units_Sold"].sum()
avg_rating = filtered_df["Customer_Rating"].mean()

col1, col2, col3 = st.columns(3)
col1.metric(label="Total Revenue", value=f"${total_revenue:,.2f}")
col2.metric(label="Total Units Sold", value=f"{total_items:,}")
col3.metric(label="Average Customer Rating", value=f"{avg_rating:.2f} ⭐")

st.markdown("---")

# 5. Visualizations Layout
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Revenue Breakdown by Product Category")
    bar_fig = px.bar(
        filtered_df, x="Product_Category", y="Revenue", color="Product_Category",
        text_auto=".2s", labels={"Revenue": "Revenue ($)", "Product_Category": "Category"},
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    st.plotly_chart(bar_fig, use_container_width=True)

with chart_col2:
    st.subheader("Daily Sales Volume Patterns")
    line_fig = px.line(
        filtered_df, x="Date", y="Units_Sold", color="Product_Category",
        markers=True, labels={"Units_Sold": "Units"}
    )
    st.plotly_chart(line_fig, use_container_width=True)

