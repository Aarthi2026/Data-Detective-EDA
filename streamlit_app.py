import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Data Detective: Auto EDA")
file = st.file_uploader("Upload a CSV file", type="csv")

if file is not None:
    df = pd.read_csv(file)
    st.write("Rows and columns:", df.shape)
    st.dataframe(df.head())
    st.write("Missing values per column:")
    st.write(df.isna().sum())
    st.write("Duplicate rows:", df.duplicated().sum())
    st.write(df.describe())

    nums = df.select_dtypes("number")
    if nums.shape[1] > 0:
        nums.hist(figsize=(8, 6))
        st.pyplot(plt.gcf())
    if nums.shape[1] > 1:
        fig, ax = plt.subplots()
        sns.heatmap(nums.corr(), annot=True, ax=ax)
        st.pyplot(fig)
