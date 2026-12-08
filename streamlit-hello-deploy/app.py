import os
import streamlit as st

app_env = os.environ.get("APP_ENV", "local")
greeting = os.environ.get("GREETING_NAME", "Welt")

st.set_page_config(page_title="Hello World")
st.title(f"Hallo {greeting}!")
st.caption(f"Aktive Umgebung (APP_ENV): {app_env}")