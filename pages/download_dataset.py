import streamlit as st
from ui import apply_ui

st.set_page_config(page_title="Download", layout="wide")

apply_ui()

st.markdown("<div class='main-title'>Download Cleaned Dataset</div>", unsafe_allow_html=True)
st.divider()

if "cleaned_df" not in st.session_state:
    st.warning("Run Clean Dataset first.")
    st.stop()

df   = st.session_state["cleaned_df"]
orig = st.session_state.get("df")
name = st.session_state.get("filename", "data.csv").replace(".csv", "_cleaned.csv")

if orig is not None:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows (original)",  orig.shape[0])
    c2.metric("Rows (cleaned)",   df.shape[0])
    c3.metric("Missing (before)", int(orig.isnull().sum().sum()))
    c4.metric("Missing (after)",  int(df.isnull().sum().sum()))

st.divider()
st.subheader("Preview")
st.dataframe(df.head(10), use_container_width=True)

st.divider()
csv = df.to_csv(index=False).encode("utf-8")
st.download_button("Download Cleaned CSV", csv, name, "text/csv")
st.caption(f"`{name}` · {df.shape[0]:,} rows × {df.shape[1]} columns")