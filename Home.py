import streamlit as st
import pandas as pd
from ui import apply_ui
from services.detector import detect_missing, detect_duplicates

st.set_page_config(page_title="Data Error Detector", page_icon="🔬", layout="wide")

apply_ui()

# Header
st.markdown("<div class='main-title'>🔬 Data Error Detector</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload a CSV to detect missing values, duplicates and outliers</div>", unsafe_allow_html=True)

st.divider()

uploaded_file = st.file_uploader(" Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.session_state["df"] = df
    st.session_state["filename"] = uploaded_file.name

    st.success(f" {uploaded_file.name} loaded!")

    total_missing, _ = detect_missing(df)
    total_dups, _ = detect_duplicates(df)

    col1, col2, col3, col4 = st.columns(4)

    col1.markdown(f"<div class='card'><h3>Rows</h3><p>{df.shape[0]}</p></div>", unsafe_allow_html=True)
    col2.markdown(f"<div class='card'><h3>Columns</h3><p>{df.shape[1]}</p></div>", unsafe_allow_html=True)
    col3.markdown(f"<div class='card'><h3>Missing</h3><p>{total_missing}</p></div>", unsafe_allow_html=True)
    col4.markdown(f"<div class='card'><h3>Duplicates</h3><p>{total_dups}</p></div>", unsafe_allow_html=True)

    st.divider()

    st.subheader("Preview")
    st.dataframe(df.head(10), use_container_width=True)

else:
    st.info("⬆️ Upload a CSV file to begin")