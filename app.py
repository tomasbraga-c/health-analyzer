import streamlit as st
import pandas as pd

st.set_page_config(page_title="Health Analyzer", page_icon="assets/logo.svg", layout="wide")


st.title("Health Analyzer")

st.write("Bem-vindo ao Health Analyzer! Este aplicativo ajuda você a analisar seus hábitos de saúde e bem-estar. Carregue seus dados para obter insights valiosos sobre sua rotina diária e identificar áreas para melhoria. Vamos começar a explorar seus hábitos juntos!")

COLUNAS_ESPERADAS = ["data", "sono_horas", "agua_litros", "exercicio_min","humor", "calorias", "passos"]

arquivo = st.file_uploader("Carregue seu arquivo CSV", type=["csv"])
if arquivo is None:
    st.info(" Envie um arquivo CSV para começar.")
    st.stop()

df = pd.read_csv(arquivo)

faltando = [c for c in COLUNAS_ESPERADAS if c not in df.columns]
if faltando:
    st.error(f"Faltam estas colunas no CSV: {', '.join(faltando)}")
    st.stop()


st.dataframe(df)

media_sono = df["sono_horas"].mean()
st.metric(label="Média de Horas de Sono", value=f"{media_sono:.2f}")
