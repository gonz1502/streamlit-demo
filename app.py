import streamlit as st
import pandas as pd

st.title("Mi primera app en Streamlit")
st.write("**¡Hola mundo!**")

url_data = "https://raw.githubusercontent.com/mwaskom/seaborn-data/refs/heads/master/tips.csv"
df = pd.read_csv(url_data)

st.header("Dataset de tips")
st.dataframe(df)

st.subheader("Propina promedio por día de la semana")
tip_by = df.groupby("day")["tip"].mean()
st.bar_chart(tip_by)

min_tip = st.slider("Seleccione un valor mínimo", min_value=1.0, max_value=10.0, step=0.5)
st.dataframe(df.query("tip>=@min_tip"))

mostrar = st.button("Mostrar histograma")

if "mostrar" not in st.session_state:
    st.session_state.mostrar = False

if mostrar:
    st.session_state.mostrar = True
    
if st.session_state.mostrar:
    st.subheader("Histograma de la cuenta")
    ax = df["total_bill"].hist()
    st.pyplot(ax.figure)