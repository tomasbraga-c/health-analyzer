import streamlit as st
import pandas as pd

st.set_page_config(page_title="Health Analyzer", page_icon="assets/logo.png", layout="wide")

st.title("Health Analyzer")

st.write("Bem-vindo ao Health Analyzer! Este aplicativo ajuda você a analisar seus hábitos de saúde e bem-estar. Carregue seus dados para obter insights valiosos sobre sua rotina diária e identificar áreas para melhoria. Vamos começar a explorar seus hábitos juntos!")

COLUNAS_ESPERADAS = ["data", "sono_horas", "agua_litros", "exercicio_min", "humor", "calorias", "passos"]


@st.cache_data
def limpar_dados(df):
    df = df.copy()

    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    colunas_num = ["sono_horas", "agua_litros", "exercicio_min",
                   "humor", "calorias", "passos"]
    for col in colunas_num:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    total_nulos = df[colunas_num].isna().sum().sum()
    mapa_nulos = df.isna()

    df[colunas_num] = df[colunas_num].fillna(df[colunas_num].mean())

    df["sono_horas"] = df["sono_horas"].round(1)
    df["agua_litros"] = df["agua_litros"].round(1)
    df["calorias"] = df["calorias"].round(0).astype("Int64")
    df["passos"] = df["passos"].round(0).astype("Int64")
    df["exercicio_min"] = df["exercicio_min"].round(0).astype("Int64")
    df["humor"] = df["humor"].round(0).astype("Int64")

    return df, total_nulos, mapa_nulos


arquivo = st.file_uploader("Carregue seu arquivo CSV", type=["csv"])
if arquivo is None:
    st.info("Envie um arquivo CSV para começar.")
    st.stop()

df = pd.read_csv(arquivo)

faltando = [c for c in COLUNAS_ESPERADAS if c not in df.columns]
if faltando:
    st.error(f"Faltam estas colunas no CSV: {', '.join(faltando)}")
    st.stop()


df, total_nulos, mapa_nulos = limpar_dados(df)


def pintar_imputados(dados):
    cores = pd.DataFrame("", index=dados.index, columns=dados.columns)
    cores[mapa_nulos] = "background-color: rgba(255, 180, 0, 0.35)"
    return cores


st.caption(f"ℹ️ {total_nulos} valores estavam ausentes e foram preenchidos com a média da coluna (destacados em amarelo).")

st.dataframe(df.style.apply(pintar_imputados, axis=None))

media_sono = df["sono_horas"].mean()
st.metric(label="Média de Horas de Sono", value=f"{media_sono:.2f} h")