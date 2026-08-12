import streamlit as st
import pandas as pd
import numpy as np
from ui import apply_ui

st.set_page_config(page_title="Clean Dataset", page_icon="🛠️", layout="wide")

apply_ui()

st.markdown("<div class='main-title'>Clean Dataset</div>", unsafe_allow_html=True)
st.divider()

if "df" not in st.session_state:
    st.warning("Upload a dataset from the Home page first.")
    st.stop()

st.subheader("⚙️ Cleaning Options")
fix_nulls = st.toggle("Fix Missing Values", value=True)
fix_dups = st.toggle("Remove Duplicates", value=True)
fix_outliers = st.toggle("Cap Outliers (IQR)", value=True)

st.divider()

if st.button("▶ Run Cleaning"):
    df = st.session_state["df"].copy()
    log = []

    if fix_nulls:
        for col in df.columns:
            n = df[col].isnull().sum()
            if n:
                if df[col].dtype == "object":
                    df[col].fillna(df[col].mode()[0], inplace=True)
                    log.append(f" {col} — filled {n} nulls with mode")
                else:
                    df[col].fillna(df[col].median(), inplace=True)
                    log.append(f" {col} — filled {n} nulls with median")

    if fix_dups:
        before = len(df)
        df.drop_duplicates(inplace=True)
        removed = before - len(df)
        if removed:
            log.append(f"Removed {removed} duplicate rows")

    if fix_outliers:
        for col in df.select_dtypes(include=np.number).columns:
            Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower, upper = Q1 - 1.5*IQR, Q3 + 1.5*IQR
            n = int(((df[col] < lower) | (df[col] > upper)).sum())
            if n:
                df[col] = df[col].clip(lower, upper)
                log.append(f" {col} — capped {n} outliers")

    st.session_state["cleaned_df"] = df

    if log:
        st.success(f"Cleaning done — {len(log)} fix(es) applied.")
        for entry in log:
            st.markdown(f"- {entry}")
    else:
        st.info("Nothing to fix — dataset is already clean!")

    st.subheader("Cleaned Preview")
    st.dataframe(df.head(10), use_container_width=True)

    orig = st.session_state["df"]
    st.subheader("Before vs After")
    c1, c2 = st.columns(2)
    c1.metric("Rows before", orig.shape[0])
    c2.metric("Rows after", df.shape[0])
    c1.metric("Missing before", int(orig.isnull().sum().sum()))
    c2.metric("Missing after", int(df.isnull().sum().sum()))