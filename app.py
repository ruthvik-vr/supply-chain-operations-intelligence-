
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Supply Chain Intelligence",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Supply Chain & Operations Intelligence")
st.caption(
    "An end-to-end analytics platform for delivery performance, "
    "operational efficiency and supply chain risk."
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    data = {
        "kpis": pd.read_csv("dashboard_kpis.csv"),
        "region": pd.read_csv("dashboard_region.csv"),
        "shipping": pd.read_csv("dashboard_shipping.csv"),
        "category": pd.read_csv("dashboard_category.csv"),
        "department": pd.read_csv("dashboard_department.csv"),
        "monthly": pd.read_csv("dashboard_monthly.csv"),
        "bottleneck": pd.read_csv("dashboard_bottleneck.csv"),
        "models": pd.read_csv("supply_chain_model_comparison.csv"),
        "importance": pd.read_csv("supply_chain_feature_importance.csv")
    }
    return data

try:
    data = load_data()
except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")
    st.info(
        "Make sure all nine CSV files are uploaded "
        "to the same GitHub repository as app.py."
    )
    st.stop()

kpis = data["kpis"].iloc[0]
region = data["region"]
shipping = data["shipping"]
category = data["category"]
department = data["department"]
monthly = data["monthly"]
bottleneck = data["bottleneck"]
models = data["models"]
importance = data["importance"]

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Dashboard Navigation")
st.sidebar.markdown(
    "Explore business performance, delivery risk "
    "and machine-learning insights."
)

st.sidebar.success("Data loaded successfully")

# --------------------------------------------------
# FORMATTING FUNCTIONS
# --------------------------------------------------

def money(value):
    return f"${value:,.2f}"

def number(value):
    return f"{value:,.0f}"

# --------------------------------------------------
# EXECUTIVE OVERVIEW
# --------------------------------------------------

st.header("1. Executive Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", money(kpis["total_sales"]))
c2.metric("Total Profit", money(kpis["total_profit"]))
c3.metric("Order Records", number(kpis["total_records"]))
c4.metric(
    "Late Delivery Rate",
    f'{kpis["late_delivery_rate_pct"]:.2f}%'
)

c5, c6, c7, c8 = st.columns(4)

c5.metric("Unique Orders", number(kpis["unique_orders"]))
c6.metric("Customers", number(kpis["unique_customers"]))
c7.metric("Profit Margin", f'{kpis["profit_margin_pct"]:.2f}%')
c8.metric(
    "Loss-Making Records",
    number(kpis["loss_making_records"])
)

st.divider()

st.subheader("Monthly Sales Trend")

monthly_chart = px.line(
    monthly,
    x="year_month",
    y="total_sales",
    markers=True,
    title="Monthly Sales Performance",
    labels={
        "year_month": "Month",
        "total_sales": "Sales ($)"
    }
)

monthly_chart.update_layout(xaxis_tickangle=-45)
st.plotly_chart(monthly_chart, use_container_width=True)

# --------------------------------------------------
# REGIONAL INTELLIGENCE
# --------------------------------------------------

st.header("2. Regional Intelligence")

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        region.sort_values("total_sales", ascending=False),
        x="Order Region",
        y="total_sales",
        title="Sales by Region",
        labels={"total_sales": "Sales ($)"}
    )
    fig.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        region.sort_values(
            "late_delivery_rate_pct",
            ascending=False
        ),
        x="Order Region",
        y="late_delivery_rate_pct",
        title="Late Delivery Rate by Region",
        labels={"late_delivery_rate_pct": "Late Delivery (%)"}
    )
    fig.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Regional Performance Details")

st.dataframe(
    region.sort_values(
        "late_delivery_rate_pct",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# SHIPPING ANALYTICS
# --------------------------------------------------

st.header("3. Shipping & Delivery Analytics")

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        shipping,
        x="Shipping Mode",
        y="late_delivery_rate_pct",
        color="Shipping Mode",
        title="Late Delivery Rate by Shipping Mode",
        labels={"late_delivery_rate_pct": "Late Delivery (%)"}
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        shipping,
        x="Shipping Mode",
        y="total_profit",
        color="Shipping Mode",
        title="Profit by Shipping Mode",
        labels={"total_profit": "Profit ($)"}
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Regional Shipping Bottlenecks")

pivot = bottleneck.pivot(
    index="Order Region",
    columns="Shipping Mode",
    values="late_delivery_rate_pct"
)

fig = px.imshow(
    pivot,
    text_auto=".1f",
    aspect="auto",
    color_continuous_scale="RdYlGn_r",
    title="Late Delivery Rate Heatmap (%)"
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    bottleneck.sort_values(
        "late_delivery_rate_pct",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# PRODUCT AND DEPARTMENT INTELLIGENCE
# --------------------------------------------------

st.header("4. Product & Department Intelligence")

col1, col2 = st.columns(2)

with col1:
    top_categories = category.nlargest(10, "total_profit")

    fig = px.bar(
        top_categories.sort_values("total_profit"),
        x="total_profit",
        y="Category Name",
        orientation="h",
        title="Top 10 Categories by Profit",
        labels={"total_profit": "Profit ($)"}
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        department.sort_values("total_sales", ascending=False),
        x="Department Name",
        y="total_sales",
        title="Department Sales Performance",
        labels={"total_sales": "Sales ($)"}
    )
    fig.update_layout(xaxis_tickangle=-30)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Category Profitability")

st.dataframe(
    category.sort_values("total_profit", ascending=False),
    use_container_width=True,
    hide_index=True
)

st.subheader("Department Performance")

st.dataframe(
    department.sort_values("total_sales", ascending=False),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# STATISTICAL INSIGHTS
# --------------------------------------------------

st.header("5. Statistical Insights")

st.markdown(
    "Statistical tests were conducted to investigate "
    "relationships between shipping operations and delivery outcomes."
)

stat1, stat2, stat3 = st.columns(3)

stat1.metric("Shipping Mode Cramér's V", "0.4571")
stat2.metric("Regional Cramér's V", "0.0204")
stat3.metric("Mean Delivery Delay", "0.57 days")

st.subheader("Hypothesis Testing Results")

st.markdown("""
**1. Shipping Mode vs Late Delivery**
- Chi-square statistic: 37,716.04
- p-value: below 0.001
- Cramér's V: 0.4571
- Interpretation: A moderate association was observed.

**2. Region vs Late Delivery**
- Chi-square statistic: 74.93
- p-value: below 0.001
- Cramér's V: 0.0204
- Interpretation: Statistically significant, but very weak association.

**3. Actual vs Scheduled Shipping Days**
- Paired t-statistic: 161.24
- Mean difference: 0.57 days
- Cohen's d: 0.3795
- Interpretation: Actual shipping time was higher on average.
""")

st.warning(
    "Statistical caution: The dataset contains multiple order-item "
    "records per order. Standard chi-square and paired-test assumptions "
    "of independent observations may therefore be violated. These "
    "results show associations, not proof of causation."
)

# --------------------------------------------------
# MACHINE LEARNING INTELLIGENCE
# --------------------------------------------------

st.header("6. Machine Learning Intelligence")

st.subheader("Model Comparison")

st.dataframe(
    models.round(4),
    use_container_width=True,
    hide_index=True
)

metric_columns = [
    col for col in ["Accuracy", "Precision", "Recall", "F1 Score", "ROC-AUC"]
    if col in models.columns
]

if metric_columns:
    model_plot = models.melt(
        id_vars="Model",
        value_vars=metric_columns,
        var_name="Metric",
        value_name="Score"
    )

    fig = px.bar(
        model_plot,
        x="Metric",
        y="Score",
        color="Model",
        barmode="group",
        title="Machine Learning Model Performance",
        range_y=[0, 1]
    )

    st.plotly_chart(fig, use_container_width=True)

st.subheader("Important Predictive Features")

top_features = importance.nlargest(15, "Importance").sort_values(
    "Importance"
)

fig = px.bar(
    top_features,
    x="Importance",
    y="Feature",
    orientation="h",
    title="Top 15 Random Forest Features",
    labels={"Importance": "Feature Importance"}
)

st.plotly_chart(fig, use_container_width=True)

st.info(
    "Feature importance indicates predictive contribution within "
    "the fitted model. It does not establish causal relationships."
)

# --------------------------------------------------
# BUSINESS RECOMMENDATIONS
# --------------------------------------------------

st.header("7. Business Recommendations")

st.markdown("""
### Priority 1 — Improve First Class Delivery Reliability
First Class recorded a 95.32% late-delivery rate. Review delivery
promises, carrier performance and route feasibility.

### Priority 2 — Address High-Volume Bottlenecks
Central America Standard Class had the largest late-delivery
count among the regional shipping combinations examined.
Prioritize investigation here because of its operational volume.

### Priority 3 — Investigate Second Class Delays
Second Class recorded a 76.63% late-delivery rate. Review the
two-day delivery commitment and operational capacity.

### Priority 4 — Protect Product Profitability
Strength Training had a particularly low observed profit margin.
Review pricing, discounting and fulfillment costs.

### Priority 5 — Introduce Predictive Monitoring
Use the classification model to help prioritize orders with
higher predicted late-delivery risk. Validate predictions
before using them in live operational decisions.
""")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Supply Chain & Operations Intelligence | "
    "Portfolio Analytics Project | Python · SQL · Statistics · "
    "Machine Learning · Plotly · Streamlit"
)
