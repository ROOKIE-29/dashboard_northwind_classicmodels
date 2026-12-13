"""Titik masuk aplikasi: navigasi Overview / Northwind / Classic Models.
Jalankan: python -m streamlit run app.py
"""
import streamlit as st

from ui import inject_css

st.set_page_config(page_title="Dashboard Northwind & Classic Models",
                   page_icon="📊", layout="wide")
inject_css()

pages = [
    st.Page("views/overview.py", title="Overview", icon="🏠", default=True),
    st.Page("views/northwind.py", title="Dashboard Northwind", icon="📦", url_path="northwind"),
    st.Page("views/classicmodels.py", title="Dashboard Classic Models", icon="🚗", url_path="classicmodels"),
]
st.navigation(pages).run()
