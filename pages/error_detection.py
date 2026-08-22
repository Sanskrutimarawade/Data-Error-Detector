import streamlit as st
import pandas as pd
from ui import apply_ui
from services.detector import detect_missing, detect_duplicates, detect_outliers, get_column_outliers

st.set_page_config(page_title="Error Detection", page_icon="🔍", layout="wide")

apply_ui()

st.markdown("<div class='main-title'>Error Detection</div>", unsafe_allow_html=True)
st.divider()

if "df" not in st.session_state:
    st.warning("Upload a dataset from the Home page first.")
    st.stop()

df = st.session_state["df"]

# Top metrics using detection services
total_missing, missing_df = detect_missing(df)
total_dups, dup_rows      = detect_duplicates(df)
outlier_count, outlier_cols = detect_outliers(df)

col1, col2, col3 = st.columns(3)
col1.metric("Missing Cells",  total_missing)
col2.metric("Duplicate Rows", total_dups)
col3.metric("Outlier Cells",  outlier_count)

st.divider()

tab1, tab2, tab3 = st.tabs(["Missing Values", "Duplicates", "Outliers"])

with tab1:
    if missing_df.empty:
        st.success("No missing values found!")
    else:
        st.dataframe(missing_df, use_container_width=True, hide_index=True)

with tab2:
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
        outlier_rows = get_column_outliers(df, col_pick)
        st.caption(f"{len(outlier_rows)} outlier rows in **{col_pick}**")
        st.dataframe(outlier_rows[[col_pick]].describe().T, use_container_width=True)