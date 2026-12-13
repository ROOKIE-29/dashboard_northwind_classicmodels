"""Helper tampilan bersama."""
import streamlit as st

CSS = """
<style>
.block-container {padding-top: 1.6rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {border: 1px solid rgba(128,128,128,.25);
    padding: 12px 14px; border-radius: 12px;}
div[data-testid="stTabs"] button {font-weight: 600;}
</style>
"""


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def usd(x: float) -> str:
    return f"${x:,.2f}"


def pct(x: float, nd: int = 1) -> str:
    return f"{x * 100:.{nd}f}%"


def db_error(exc: Exception, section: str) -> None:
    st.error(f"Tidak dapat memuat database **{section}**. Periksa MySQL, nama database, "
             f"dan bagian `[{section}]` pada `.streamlit/secrets.toml`.")
    with st.expander("Detail teknis"):
        st.code(f"{type(exc).__name__}: {exc}")
    st.stop()


def date_range_input(label: str, lo, hi, help_text: str | None = None):
    """date_input rentang; mengembalikan (start, end) atau menghentikan halaman."""
    val = st.date_input(label, value=(lo, hi), min_value=lo, max_value=hi, help=help_text)
    if not isinstance(val, (tuple, list)) or len(val) != 2:
        st.info("Pilih tanggal mulai dan tanggal akhir pada filter.")
        st.stop()
    return val


def show_insights(items: list[str], minimum: int = 3) -> None:
    if len(items) < minimum:
        st.info("Data hasil filter terlalu sedikit untuk menghasilkan insight. Perluas filter.")
    for i, t in enumerate(items, 1):
        st.markdown(f"**Insight {i}.** {t}")
