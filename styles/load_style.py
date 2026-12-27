import streamlit as st
from pathlib import Path


def load_global_style():
    css_path = Path(__file__).parent / "style.css"

    with open(css_path, encoding="utf-8") as file:
        css = file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )
