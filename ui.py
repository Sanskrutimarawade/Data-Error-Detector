import streamlit as st

def apply_ui():
    st.markdown("""
    <style>

    /* Background */
    .stApp {
        background: linear-gradient(135deg, #0E1117, #111827);
        font-family: 'Segoe UI', sans-serif;
    }

    /* Centered Title */
    .main-title {
        text-align: center;
        font-size: 40px;
        font-weight: 700;
        color: #4F8EF7;
        margin-bottom: 5px;
        text-shadow: 0px 0px 15px rgba(79,142,247,0.5);
    }

    .subtitle {
        text-align: center;
        color: #9CA3AF;
        margin-bottom: 25px;
        font-size: 16px;
    }

    /* Card */
    .card {
        background: #1C1F26;
        padding: 18px;
        border-radius: 14px;
        border: 1px solid #2A2F3A;
        text-align: center;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.4);
    }

    .card h3 {
        color: #9CA3AF;
        margin-bottom: 5px;
        font-size: 16px;
    }

    .card p {
        font-size: 22px;
        font-weight: bold;
        color: #4F8EF7;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #4F8EF7, #6366F1);
        color: white;
        border-radius: 10px;
        padding: 10px 18px;
        border: none;
        font-weight: 600;
    }

    .stButton > button:hover {
        transform: scale(1.05);
    }

    /* Download Button */
    .stDownloadButton > button {
        background: linear-gradient(90deg, #00C9A7, #4F8EF7);
        color: white;
        border-radius: 10px;
    }

    /* File uploader */
    .stFileUploader {
        border: 2px dashed #4F8EF7;
        padding: 15px;
        border-radius: 12px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    </style>
    """, unsafe_allow_html=True)