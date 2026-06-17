import streamlit as st
import pandas as pd

st.set_page_config(page_title="Health Analyzer", page_icon="", layout="wide")

st.title("Health Analyzer")

st.write("Bem-vindo ao Health Analyzer! Este aplicativo ajuda você a analisar seus hábitos de saúde e bem-estar. Carregue seus dados para obter insights valiosos sobre sua rotina diária e identificar áreas para melhoria. Vamos começar a explorar seus hábitos juntos!")

df = pd.read_csv("data/habitos.csv")

st.dataframe(df)

media_sono = df["sono_horas"].mean()
st.metric(label="Média de Horas de Sono", value=f"{media_sono:.2f}")
