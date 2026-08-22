import streamlit as st
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ui import apply_ui
from services.detector import detect_outliers, detect_duplicates

st.set_page_config(page_title="Visualization", layout="wide")

apply_ui()

st.markdown("<div class='main-title'>📊 Visualization</div>", unsafe_allow_html=True)
st.divider()

if "df" not in st.session_state:
    st.warning(" Upload a dataset from the Home page first.")
    st.stop()

df = st.session_state["df"]

chart = st.selectbox("Choose a chart", [
    " Missing Values per Column",
    " Outliers per Numeric Column",
    " Duplicate vs Unique Rows",
    " Box Plot",
])

st.divider()

if chart == " Missing Values per Column":
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if missing.empty:
        st.success(" No missing values!")
    else:
        fig, ax = plt.subplots()
        ax.bar(missing.index, missing.values)
        ax.set_ylabel("Missing Count")
        plt.xticks(rotation=30, ha="right")
        st.pyplot(fig)

elif chart == " Outliers per Numeric Column":
    _, outliers = detect_outliers(df)
    if not outliers:
        st.success(" No outliers found!")
    else:
        fig, ax = plt.subplots()
        ax.bar(outliers.keys(), outliers.values())
        ax.set_ylabel("Outlier Count")
        plt.xticks(rotation=30, ha="right")
        st.pyplot(fig)

elif chart == " Duplicate vs Unique Rows":
    dups, _ = detect_duplicates(df)
    uniq = len(df) - dups
    fig, ax = plt.subplots()
    ax.barh(["Unique", "Duplicate"], [uniq, dups])
    ax.set_xlabel("Row Count")
    st.pyplot(fig)

elif chart == " Box Plot":
    num_cols = df.select_dtypes(include=np.number).columns.tolist()
    if not num_cols:
        st.info("No numeric columns available.")
    else:
        col_pick = st.selectbox("Pick a column", num_cols)
        fig, ax  = plt.subplots()
        ax.boxplot(df[col_pick].dropna())
        ax.set_title(col_pick)
        st.pyplot(fig)