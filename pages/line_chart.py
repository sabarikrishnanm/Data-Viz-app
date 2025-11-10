import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Line Chart Builder")
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Preview:", df.head())
    x_col = st.selectbox("X-Axis", df.columns)
    y_col = st.selectbox("Y-Axis", df.columns)
    if st.button("Plot Bar Chart"):
        fig, ax = plt.subplots()
        ax.plot(df[x_col], df[y_col])
        st.pyplot(fig)
