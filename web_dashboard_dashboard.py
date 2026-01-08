import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text

# =============================
# CONFIG
# =============================
engine = create_engine("sqlite:///database.db")

st.set_page_config(
    page_title="MineOps Dashboard",
    layout="wide"
)

st.title("📊 MineOps – Tableau de bord minier")

# =============================
# INITIALISATION BASE DE DONNÉES
# =============================
def init_db():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS production (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            tonnage REAL,
            carburant REAL,
            cout_total REAL,
            conso_par_tonne REAL,
            cout_par_tonne REAL
        )
        """))
        conn.commit()

init_db()

# =============================
# CHARGEMENT DONNÉES
# =============================
try:
    df = pd.read_sql("SELECT * FROM production", engine)

    if df.empty:
        st.info("📭 Aucune donnée de production enregistrée pour le moment.")
    else:
        st.success("✅ Données chargées avec succès")
        st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error("❌ Erreur lors du chargement des données")
    st.exception(e)
