import streamlit as st
from streamlit_geolocation import _streamlit_geolocation
import rasterio
import gdown
import os

st.title("Sistema de Evaluación Estructural")

# 🔹 CONFIGURACIÓN GOOGLE DRIVE
FILE_ID = "1vuP1XTzTjo-g6DYxymK457kabROm_8OY"
RASTER_LOCAL = "VS30.tif"

# --- Descargar raster si no existe ---
def descargar_raster():
    if not os.path.exists(RASTER_LOCAL):
        with st.spinner("Descargando raster VS30..."):
            url = f"https://drive.google.com/uc?id={FILE_ID}"
            gdown.download(url, RASTER_LOCAL, quiet=False)

# --- Función para leer el raster ---
def obtener_valor_raster(lat, lon):
    with rasterio.open(RASTER_LOCAL) as src:
        fila, col = src.index(lon, lat)
        valor = src.read(1)[fila, col]
    return valor

# --- Clasificación de suelo ---
clasificacion_suelo = {
    0: "D", 1: "E", 2: "C", 3: "C",
    4: "D", 5: "D", 6: "A/B", 7: "C",
    8: "D", 9: "D", 10: "C",
    11: "D", 12: "D", 13: "D"
}

# --- GPS ---
st.subheader("Detección automática de ubicación")
location = _streamlit_geolocation()

if location:
    lat = location["latitude"]
    lon = location["longitude"]

    st.success("Ubicación detectada correctamente")
    st.write("Latitud:", lat)
    st.write("Longitud:", lon)

    # 👇 descarga solo si no existe
    descargar_raster()

    try:
        valor_raster = obtener_valor_raster(lat, lon)

        st.write("Valor del raster:", valor_raster)

        tipo_suelo = clasificacion_suelo.get(int(valor_raster), "No clasificado")

        st.success(f"Tipo de suelo detectado: {tipo_suelo}")

    except Exception:
        st.error("La coordenada está fuera del área del raster o hay un problema de proyección.")

else:
    st.info("Permite acceso a ubicación para continuar")