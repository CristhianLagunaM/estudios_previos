import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Procesador de Excel", page_icon="📊")

st.title("📂 Procesador de Excel")
st.write("Sube un archivo Excel (.xlsx o .xls) para procesarlo automáticamente.")

uploaded_file = st.file_uploader("Selecciona tu archivo Excel", type=["xlsx", "xls"])

if uploaded_file:
    new_filename = "archivo_generico.xlsx"
    with open(new_filename, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success(f"✅ Archivo cargado correctamente como {new_filename}")

    try:
        df = pd.read_excel(new_filename)
        st.subheader("Vista previa del contenido:")
        st.dataframe(df.head())
    except Exception as e:
        st.error(f"Ocurrió un error al leer el archivo: {e}")
