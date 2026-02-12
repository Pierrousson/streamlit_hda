# streamlit_app.py
import streamlit as st
from streamlit_gsheets import GSheetsConnection

st.title("Édition du catalogue")

conn = st.connection("gsheets", type=GSheetsConnection)

# Lire les données
df = conn.read(
    spreadsheet="https://docs.google.com/spreadsheets/d/1sif0wGOanhMq4f6JSrUl53V76xV3CXjw-g39xknzfrI/edit?gid=0#gid=0"
)

# Éditeur interactif
edited_df = st.data_editor(
    df,
    num_rows="dynamic",   # permet d'ajouter des lignes
    width='stretch'
)

# Bouton sauvegarde
if st.button("Sauvegarder les modifications"):
    conn.update(
        spreadsheet="https://docs.google.com/spreadsheets/d/1sif0wGOanhMq4f6JSrUl53V76xV3CXjw-g39xknzfrI/edit?gid=0#gid=0",
        data=edited_df
        )
    st.success("Tableur mis à jour ✅")