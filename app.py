import streamlit as st
import pandas as pd
import plotly.express as px
import openai
import os


st.set_page_config(page_title="Netflix Sales Dashboard", layout="wide")
st.title("Sales Dashboard with AI Insights")

st.sidebar.header("Configuration")

api_key = st.sidebar.text_input("Enter OpenAI API Key", type="password")
uploaded_file = st.sidebar.file_uploader("Upload Sales CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file,encoding="latin1")
    st.success("Data loaded successfully!")

    st.subheader("Raw Data")
    st.dataframe(df)

    st.subheader("Key Metrics")
    print(df.columns)
    total_revenue = df["Revenue"].sum()
    total_subscribers = df["Subscribers"].sum()
    avg_revenue = df["Revenue"].mean()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"${total_revenue:,.2f}")
    col2.metric("Total Subscribers", f"{total_subscribers:,}")
    col3.metric("Avg Revenue per Entry", f"${avg_revenue:,.2f}")

    st.subheader("Revenue by Region")

    if "Region" in df.columns:
        region_chart = px.bar(
            df,
            x="Region",
            y="Revenue",
            color="Region",
            title="Revenue by Region"
        )
        st.plotly_chart(region_chart, use_container_width=True)

    st.subheader("Revenue Over Time")

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
        time_chart = px.line(
            df,
            x="Date",
            y="Revenue",
            title="Revenue Trend"
        )
        st.plotly_chart(time_chart, use_container_width=True)

    st.subheader("AI Business Insights")

    if api_key:
        openai.api_key = api_key

        if st.button("Generate AI Insights"):
            with st.spinner("Analyzing data with AI..."):

                summary = f"""
                Total Revenue: {total_revenue}
                Total Subscribers: {total_subscribers}
                Average Revenue: {avg_revenue}

                Dataset Columns: {list(df.columns)}
                """

                prompt = f"""
                You are a business analyst.
                Based on the following Netflix sales data summary,
                provide strategic insights and recommendations.

                {summary}
                """

                try:
                    response = openai.ChatCompletion.create(
                        model="gpt-4",
                        messages=[
                            {"role": "system", "content": "You are a senior business analyst."},
                            {"role": "user", "content": prompt}
                        ],
                        temperature=0.7,
                    )

                    ai_output = response["choices"][0]["message"]["content"]
                    st.success("AI Insights Generated!")
                    st.write(ai_output)

                except Exception as e:
                    st.error(f"Error: {e}")
    else:
        st.warning("Enter OpenAI API Key to enable AI insights.")

else:
    st.info("Please upload a Netflix sales CSV file to begin.")