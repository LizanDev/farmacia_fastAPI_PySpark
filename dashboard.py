import streamlit as st
import requests
import pandas as pd
import plotly.express as px

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Pharma Dashboard", layout="wide")
st.title("Pipeline de Dispensacion Farmaceutica")

tab1, tab2, tab3 = st.tabs(["Resumen", "Alertas Stock", "Farmacias"])

with tab1:
    st.subheader("Dispensacion por categoria")
    data = requests.get(f"{BASE_URL}/dispensaciones/resumen").json()
    df = pd.DataFrame(data["resultado"])
    fig = px.bar(df, x="categoria", y="total_dispensado", color="categoria")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)

with tab2:
    st.subheader("Medicamentos en stock critico")
    data = requests.get(f"{BASE_URL}/dispensaciones/alertas").json()
    st.metric("Total alertas", data["total_alertas"])
    df = pd.DataFrame(data["alertas"])
    fig = px.bar(df, x="principio_activo", y="deficit", color="farmacia", title="Deficit por medicamento y farmacia")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)

with tab3:
    st.subheader("Rendimiento por farmacia")
    data = requests.get(f"{BASE_URL}/dispensaciones/farmacias").json()
    df = pd.DataFrame(data["resultado"])
    fig = px.pie(df, names="farmacia", values="total_dispensado")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)