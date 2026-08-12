import streamlit as st
import pandas as pd
import numpy as np
from ui import apply_ui

st.set_page_config(page_title="Error Detection", page_icon="🔍", layout="wide")

apply_ui()

st.markdown("<div class='main-title'>Error Detection</div>", unsafe_allow_html=True)
st.divider()

if "df" not in st.session_state:
    st.warning("Upload a dataset from the Home page first.")
    st.stop()

df = st.session_state["df"]

# Top metrics
total_missing = int(df.isnull().sum().sum())
total_dups    = int(df.duplicated().sum())
outlier_count = 0
outlier_cols  = {}

for col in df.select_dtypes(include="number").columns:
    Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
    IQR = Q3 - Q1
    n = int(((df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)).sum())
    if n:
        outlier_cols[col] = n
        outlier_count += n

col1, col2, col3 = st.columns(3)
col1.metric("Missing Cells",  total_missing)
col2.metric("Duplicate Rows", total_dups)
col3.metric("Outlier Cells",  outlier_count)

st.divider()

tab1, tab2, tab3 = st.tabs(["Missing Values", "Duplicates", "Outliers"])

with tab1:
    missing = df.isnull().sum()
    missing = missing[missing > 0].reset_index()
    missing.columns = ["Column", "Missing Count"]
    missing["% of Rows"] = (missing["Missing Count"] / len(df) * 100).round(2)
    if missing.empty:
        st.success("No missing values found!")
    else:
        st.dataframe(missing, use_container_width=True, hide_index=True)

with tab2:
    dup_rows = df[df.duplicated(keep=False)]
    if dup_rows.empty:
        st.success("No duplicate rows found!")
    else:
        st.warning(f"Found {total_dups} duplicate rows.")
        st.dataframe(dup_rows.head(20), use_container_width=True)

with tab3:
    if not outlier_cols:
        st.success("No outliers found!")
    else:
        out_df = pd.DataFrame(outlier_cols.items(), columns=["Column", "Outlier Count"])
        st.dataframe(out_df, use_container_width=True, hide_index=True)

        col_pick = st.selectbox("Inspect a column", list(outlier_cols.keys()))
        Q1, Q3   = df[col_pick].quantile(0.25), df[col_pick].quantile(0.75)
        IQR      = Q3 - Q1
        outlier_rows = df[(df[col_pick] < Q1 - 1.5*IQR) | (df[col_pick] > Q3 + 1.5*IQR)]
        st.caption(f"{len(outlier_rows)} outlier rows in **{col_pick}**")
        st.dataframe(outlier_rows[[col_pick]].describe().T, use_container_width=True)