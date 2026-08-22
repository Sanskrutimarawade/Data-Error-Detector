import streamlit as st
import pandas as pd
from ui import apply_ui

st.set_page_config(page_title="Upload Dataset", page_icon="📂", layout="wide")

apply_ui()

# 🎯 Centered Title
st.markdown("<div class='main-title'>📂 Upload Dataset</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload your dataset to start analysis</div>", unsafe_allow_html=True)

st.divider()

uploaded_file = st.file_uploader("📂 Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.session_state["df"] = df
    st.session_state["filename"] = uploaded_file.name

    st.success("Dataset Uploaded Successfully!")

    col1, col2 = st.columns(2)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])

    st.subheader("Preview")
    st.dataframe(df.head(), use_container_width=True)

else:
    st.info("⬆️ Upload a CSV file to begin.")