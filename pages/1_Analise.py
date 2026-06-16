# ============================================================
# GAMEPULSE AI — PÁGINA DE RESULTADO
# Arquivo: pages/1_Analise.py
# ============================================================

import html
import sys
from pathlib import Path


# ============================================================
# 1. LOCALIZAÇÃO DA PASTA PRINCIPAL
# ============================================================

PASTA_PAGES = Path(__file__).resolve().parent
PASTA_PROJETO = PASTA_PAGES.parent

if str(PASTA_PROJETO) not in sys.path:
    sys.path.insert(
        0,
        str(PASTA_PROJETO),
    )


# ============================================================
# 2. IMPORTAÇÕES
# ============================================================

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from utils_modelo import interpretar_confianca


# ============================================================
# 3. CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="Resultado | GamePulse AI",
    page_icon="📊",
    layout="wide",
)


# ============================================================
# 4. RECUPERAÇÃO SEGURA DO RESULTADO
# ============================================================

resultado = st.session_state.get(
    "resultado_analise",
    None,
)

texto_analisado = st.session_state.get(
    "texto_analisado",
    None,
)


campos_obrigatorios = {
    "categoria",
    "confianca",
    "categoria_alternativa",
    "confianca_alternativa",
    "margem",
    "probabilidades_por_categoria",
}


resultado_valido = (
    isinstance(resultado, dict)
    and campos_obrigatorios.issubset(
        resultado.keys()
    )
)


if not resultado_valido or not texto_analisado:

    st.warning(
        "Nenhuma avaliação válida foi analisada ainda."
    )

    st.write(
        "Volte para a página inicial, digite uma avaliação "
        "e clique em **Analisar avaliação**."
    )

    if st.button(
        "⬅️ Voltar para a página inicial",
        use_container_width=True,
    ):
        st.switch_page("Inicio.py")

    st.stop()


# ============================================================
# 5. PREPARAÇÃO DOS DADOS
# ============================================================

interpretacao = interpretar_confianca(
    resultado["confianca"],
    resultado["margem"],
)

texto_seguro = html.escape(
    str(texto_analisado)
)


# ============================================================
# 6. HISTÓRICO
# ============================================================

if "historico" not in st.session_state:
    st.session_state["historico"] = []


registro_atual = {
    "Texto": texto_analisado,
    "Categoria": resultado["categoria"],
    "Confiança": resultado["confianca"],
    "Segunda categoria": resultado[
        "categoria_alternativa"
    ],
}


registro_ja_existe = any(
    registro.get("Texto") == texto_analisado
    and registro.get("Categoria") == resultado["categoria"]
    and registro.get("Confiança") == resultado["confianca"]
    for registro in st.session_state["historico"]
)


if not registro_ja_existe:
    st.session_state["historico"].append(
        registro_atual
    )


# ============================================================
# 7. ESTILO
# ============================================================

st.markdown(
    """
    <style>
        .block-container {
            max-width: 1350px;
            padding-top: 2rem;
        }

        .resultado-box {
            padding: 1.3rem;
            border-radius: 14px;
            background: linear-gradient(
                135deg,
                rgba(24, 88, 55, 0.75),
                rgba(18, 58, 42, 0.75)
            );
            border: 1px solid rgba(80, 220, 140, 0.35);
            font-size: 1.25rem;
            font-weight: 700;
        }

        .texto-analisado {
            padding: 1.2rem;
            border-radius: 12px;
            background-color: rgba(35, 41, 55, 0.65);
            border-left: 4px solid #7ec0ee;
            margin-bottom: 1.5rem;
        }

        .leitura-box {
            padding: 1rem;
            border-radius: 12px;
            background-color: rgba(40, 48, 65, 0.55);
            border: 1px solid rgba(140, 160, 200, 0.2);
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 8. CABEÇALHO
# ============================================================

col_titulo, col_voltar = st.columns(
    [5, 1]
)

with col_titulo:
    st.title(
        "📊 Resultado da análise"
    )

with col_voltar:
    if st.button(
        "⬅️ Nova análise",
        use_container_width=True,
    ):
        st.switch_page("Inicio.py")
        st.stop()


# ============================================================
# 9. TEXTO ANALISADO
# ============================================================

st.markdown(
    (
        '<div class="texto-analisado">'
        '<strong>Avaliação analisada</strong>'
        '<br><br>'
        f'{texto_seguro}'
        '</div>'
    ),
    unsafe_allow_html=True,
)


# ============================================================
# 10. CATEGORIA PREVISTA
# ============================================================

st.markdown(
    (
        '<div class="resultado-box">'
        'Categoria prevista: '
        f'{resultado["categoria"]}'
        '</div>'
    ),
    unsafe_allow_html=True,
)

st.write("")


# ============================================================
# 11. MÉTRICAS PRINCIPAIS
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Probabilidade principal",
        f"{resultado['confianca']:.2%}",
    )

with col2:
    st.metric(
        "Margem para a segunda categoria",
        f"{resultado['margem']:.2%}",
    )

with col3:
    st.metric(
        "Segunda categoria",
        resultado["categoria_alternativa"],
        delta=(
            f"{resultado['confianca_alternativa']:.2%}"
        ),
        delta_color="off",
    )


# ============================================================
# 12. INDICADOR DE CONFIANÇA
# ============================================================

valor_confianca = (
    resultado["confianca"] * 100
)

gauge = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=valor_confianca,
        number={
            "suffix": "%",
            "valueformat": ".1f",
        },
        title={
            "text": (
                "Confiança — "
                f"{resultado['categoria']}"
            )
        },
        gauge={
            "axis": {
                "range": [0, 100],
                "tickwidth": 1,
            },
            "bar": {
                "color": "#7ec0ee",
            },
            "steps": [
                {
                    "range": [0, 30],
                    "color": "#54252e",
                },
                {
                    "range": [30, 50],
                    "color": "#744425",
                },
                {
                    "range": [50, 70],
                    "color": "#71672a",
                },
                {
                    "range": [70, 85],
                    "color": "#49662e",
                },
                {
                    "range": [85, 100],
                    "color": "#245b3f",
                },
            ],
            "threshold": {
                "line": {
                    "color": "white",
                    "width": 4,
                },
                "thickness": 0.8,
                "value": valor_confianca,
            },
        },
    )
)

gauge.update_layout(
    height=350,
    margin={
        "l": 30,
        "r": 30,
        "t": 80,
        "b": 20,
    },
    paper_bgcolor="rgba(0,0,0,0)",
    font={
        "color": "white",
    },
)


# ============================================================
# 13. GRÁFICO DE PROBABILIDADES
# ============================================================

df_probabilidades = pd.DataFrame(
    list(
        resultado[
            "probabilidades_por_categoria"
        ].items()
    ),
    columns=[
        "Categoria",
        "Probabilidade",
    ],
)

df_probabilidades = (
    df_probabilidades
    .sort_values(
        "Probabilidade",
        ascending=True,
    )
    .reset_index(drop=True)
)

grafico_barras = go.Figure(
    go.Bar(
        x=df_probabilidades["Probabilidade"],
        y=df_probabilidades["Categoria"],
        orientation="h",
        text=[
            f"{valor:.2%}"
            for valor in df_probabilidades[
                "Probabilidade"
            ]
        ],
        textposition="auto",
        marker_color="#7ec0ee",
    )
)

grafico_barras.update_layout(
    title="Distribuição das probabilidades",
    xaxis_title="Probabilidade",
    yaxis_title="",
    xaxis_tickformat=".0%",
    xaxis_range=[0, 1],
    height=430,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font={
        "color": "white",
    },
)


# ============================================================
# 14. EXIBIÇÃO DOS GRÁFICOS
# ============================================================

col_gauge, col_barras = st.columns(
    [1, 1.7]
)

with col_gauge:
    st.plotly_chart(
        gauge,
        use_container_width=True,
    )

with col_barras:
    st.plotly_chart(
        grafico_barras,
        use_container_width=True,
    )


# ============================================================
# 15. LEITURA AUTOMÁTICA
# ============================================================

st.subheader(
    "🧠 Leitura automática"
)

conteudo_leitura = (
    '<div class="leitura-box">'
    '<strong>Interpretação:</strong> '
    f'{interpretacao}'
    '<br><br>'
    '<strong>Principal alternativa:</strong> '
    f'{resultado["categoria_alternativa"]} '
    f'({resultado["confianca_alternativa"]:.2%})'
    '</div>'
)

st.markdown(
    conteudo_leitura,
    unsafe_allow_html=True,
)

st.write("")


# ============================================================
# 16. INSIGHT POR CATEGORIA
# ============================================================

if "ambígua" in interpretacao.lower():

    st.warning(
        "A avaliação parece abordar mais de um assunto. "
        "O modelo ficou dividido entre as categorias principais."
    )

elif resultado["categoria"] == "Servidor":

    st.info(
        "Foram identificados sinais associados a conexão, "
        "ping, matchmaking ou desconexão."
    )

elif resultado["categoria"] == "Performance":

    st.info(
        "Foram identificados sinais associados a FPS, "
        "lentidão, travamentos ou otimização."
    )

elif resultado["categoria"] == "Bug":

    st.info(
        "Foram identificados sinais de falha, bloqueio "
        "ou comportamento inesperado."
    )

elif resultado["categoria"] == "História":

    st.info(
        "A avaliação destaca elementos de narrativa, "
        "personagens, diálogos ou desenvolvimento do enredo."
    )

elif resultado["categoria"] == "Jogabilidade":

    st.info(
        "A avaliação menciona controles, combate, câmera "
        "ou mecânicas do jogo."
    )

elif resultado["categoria"] == "Preço":

    st.info(
        "A avaliação apresenta sinais relacionados a preço, "
        "promoções, DLCs ou custo-benefício."
    )

elif resultado["categoria"] == "Conteúdo":

    st.info(
        "A avaliação aborda quantidade, variedade ou duração "
        "do conteúdo disponível."
    )


# ============================================================
# 17. HISTÓRICO
# ============================================================

historico = st.session_state.get(
    "historico",
    [],
)

if historico:

    st.divider()

    st.subheader(
        "🕘 Histórico desta sessão"
    )

    historico_df = pd.DataFrame(
        historico
    )

    historico_df["Confiança"] = (
        historico_df["Confiança"]
        .map(
            lambda valor: f"{valor:.2%}"
        )
    )

    st.dataframe(
        historico_df,
        use_container_width=True,
        hide_index=True,
    )

