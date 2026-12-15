"""MyRadAI v0.9 demonstration on Streamlit Community Cloud."""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="MyRadAI | RPO assistant", layout="wide", initial_sidebar_state="collapsed")
page = Path(__file__).with_name("MyRadAI_v09.html").read_text(encoding="utf-8")
# The standalone demo's optional development-only classifier is not hosted here.
page = page.replace("location.protocol==='http:'", "false")
components.html(page, height=1120, scrolling=True)
