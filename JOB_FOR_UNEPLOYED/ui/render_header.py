import streamlit as st
import os

# Fix: Get project root (ui/ -> project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def render_header():
    st.image(os.path.join(BASE_DIR, "ui/assets/header.png"), use_container_width=True)
    st.write("")
    st.caption("<p style='text-align: center;'>An intelligent tool to analyze your resume, match job roles, and evaluate job descriptions — all in one place</p>", unsafe_allow_html=True)
    st.divider()

