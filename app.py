from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Sarkari Mock Test Practice", page_icon="📝", layout="centered")

# Hide Streamlit's header and let the test app fill the screen
st.markdown(
    """
    <style>
    header[data-testid="stHeader"] {display: none;}
    .block-container {padding: 0.5rem;}
    iframe {height: calc(100vh - 2rem) !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.iframe(Path(__file__).parent / "index.html", height=800)
