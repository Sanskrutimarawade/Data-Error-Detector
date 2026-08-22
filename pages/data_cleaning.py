import streamlit as st
import pandas as pd
from ui import apply_ui
from services.cleaner import clean_dataset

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
    cleaned_df, log = clean_dataset(
        st.session_state["df"],
        fix_nulls=fix_nulls,
        fix_dups=fix_dups,
        fix_outliers=fix_outliers
    )

    st.session_state["cleaned_df"] = cleaned_df

    if log:
        st.success(f"Cleaning done — {len(log)} fix(es) applied.")
        for entry in log:
            st.markdown(f"- {entry}")
    else:
        st.info("Nothing to fix — dataset is already clean!")

    st.subheader("Cleaned Preview")
    st.dataframe(cleaned_df.head(10), use_container_width=True)

    orig = st.session_state["df"]
    st.subheader("Before vs After")
    c1, c2 = st.columns(2)
    c1.metric("Rows before", orig.shape[0])
    c2.metric("Rows after", cleaned_df.shape[0])
    c1.metric("Missing before", int(orig.isnull().sum().sum()))
    c2.metric("Missing after", int(cleaned_df.isnull().sum().sum()))