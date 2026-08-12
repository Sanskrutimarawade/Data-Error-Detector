import streamlit as st

def sidebar_navigation():
    st.sidebar.title("🤖 AI Navigator")

    page = st.sidebar.radio(
        "",
        [
            "📂 Upload Dataset",
            "🔍 Error Detection",
            "🛠 Clean Dataset",
            "📊 Visualization",
            "📥 Download"
        ]
    )

    return page