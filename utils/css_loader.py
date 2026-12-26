from pathlib import Path
import streamlit as st


def load_css(filename):

    project_root = Path(__file__).resolve().parent.parent

    css_file = project_root / "css" / filename

    if not css_file.exists():
        st.error(f"CSS file not found: {css_file}")
        return

    with open(css_file, "r", encoding="utf-8") as f:
        css = f.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )