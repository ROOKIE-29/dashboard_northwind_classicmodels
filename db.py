"""Koneksi SQLAlchemy ke dua database MySQL (read-only) + cache."""
import pandas as pd
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

NORTHWIND = "northwind"
CLASSIC = "classicmodels"


@st.cache_resource
def get_engine(section: str):
    """Satu Engine per database; kredensial dari .streamlit/secrets.toml [section]."""
    cfg = st.secrets[section]
    url = URL.create(
        drivername="mysql+pymysql",
        username=cfg["user"],
        password=cfg["password"],
        host=cfg.get("host", "localhost"),
        port=int(cfg.get("port", 3306)),
        database=cfg.get("database", section),
        query={"charset": "utf8mb4"},
    )
    return create_engine(url, pool_pre_ping=True, pool_recycle=1800)


@st.cache_data(ttl=600, show_spinner="Memuat data dari MySQL...")
def read_query(section: str, query: str) -> pd.DataFrame:
    with get_engine(section).connect() as conn:
        return pd.read_sql_query(text(query), conn)


def clear_cache() -> None:
    read_query.clear()


def ping(section: str) -> bool:
    with get_engine(section).connect() as conn:
        return conn.execute(text("SELECT 1")).scalar_one() == 1
