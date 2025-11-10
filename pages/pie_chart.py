import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Pie Chart Builder")

# Upload and load data
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Preview:", df.head())
    # Pick category/count columns
    columns = df.columns.tolist()
    if len(columns) >= 2:
        category_col = st.selectbox("Select Category column (labels)", columns, index=0)
        value_col = st.selectbox("Select Value column (sizes)", columns, index=1)
        if category_col and value_col and st.button("Plot Pie chart"):
            fig = px.pie(
                df,
                names=category_col,
                values=value_col,
                title=f"Pie Chart of {value_col} by {category_col}"
            )
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Please upload a file with at least two columns.")
else:
    st.info("Please upload a CSV file to begin.")
