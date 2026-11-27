import streamlit as st
from calculos import calcular

st.set_page_config(
    page_title="NEXUS-01",
    page_icon="🧮",
    layout="centered"
)

st.title("NEXUS-01")
st.subheader("Calculadora web")

st.write("Primera versión web de nuestra calculadora.")

numero1 = st.number_input("Primer número", value=0.0)
numero2 = st.number_input("Segundo número", value=0.0)

operacion = st.selectbox(
    "Operación",
    ["Suma", "Resta", "Multiplicación", "División"]
)
if st.button("Calcular"):
    resultado = calcular(numero1, numero2, operacion)
    st.success(f"Resultado: {resultado}")


    st.success(f"Resultado: {resultado}")
from calculos import calcular
