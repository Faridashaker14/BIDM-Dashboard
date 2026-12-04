import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_csv("data.csv")

st.title("Executive Sales Dashboard")

st.sidebar.header("Filter Options")
selected_branch = st.sidebar.selectbox("Select Branch", df["Branch"].unique())

df_filtered = df[df["Branch"] == selected_branch]

st.write(f"Currently viewing data for: **{selected_branch}**")

total_revenue= df_filtered["Revenue_EGP"].sum()
total_profit = df_filtered["Profit_EGP"].sum()

k1, k2 =st.columns(2)
k1.metric("Total Revenues", f"EGP {total_revenue:,.0f}")
k2.metric("Total Profit", f"EGP {total_profit:,.0f}")

st.divider()
tab1, tab2, tab3 = st.tabs(["Category Revenue", "Monthly Trend", "Marketing ROI"])
# Bar chart
with tab1: 
    cat = df_filtered.groupby("Category", as_index=False).agg(
        Revenue=("Revenue_EGP", "sum"),
        Profit=("Profit_EGP", "sum"),

    ).sort_values("Revenue")
    cat["Margin"] = cat["Profit"] / cat["Revenue"] *100

    fig1 = px.bar(
        cat, x="Revenue", y="Category",
        orientation="h", color="Margin",
        color_continuous_scale="Tealgrn",
        text_auto=".3s",
        title="Revenue by category (Colored by Margin %)",
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True)
# Dual Axis
with tab2:
    monthly = df_filtered.groupby("Category").agg(
        Revenue=("Revenue_EGP", "sum"),
        Profit=("Profit_EGP", "sum")
    ).reset_index()
    monthly["Margin_Pct"] = (monthly["Profit"] / monthly["Revenue"]) *100

    fig2 = make_subplots(specs = [[{"secondary_y": True}]])
    fig2.add_trace(go.Bar(
        x=monthly["Category"], y=monthly["Revenue"],
        name='Revenue (EGP)', marker_color="#3B82F6"
    ), secondary_y=False)
    fig2.add_trace(go.Scatter(
        x=monthly["Category"], y=monthly["Margin_Pct"],
        name="Margin %", mode='lines+markers',
        line=dict(color="#10B981", width=3)
    ), secondary_y=True)
    fig2.update_layout(title="Revenue & Profit Margin by catgory", template="plotly_dark")

    st.plotly_chart(fig2, use_container_width=True)

#Bubble scatter
with tab3:
    fig3 = px.scatter(
        df_filtered,
        x="Marketing_Spend_EGP",
        y="Revenue_EGP",
        size="Profit_EGP",
        color="Category",
        hover_name="Branch",
        title="Marketing Spend vs Revenue (Bubble size = profit)",
        template="plotly_dark"
    )
    st.plotly_chart(fig3, use_container_width=True)