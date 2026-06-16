# ============================================================
# GAMEPULSE AI — PÁGINA INICIAL
# Arquivo: Inicio.py
# ============================================================

import streamlit as st

from utils_modelo import (
    analisar_avaliacao,
    carregar_modelo,
)


# ============================================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="GamePulse AI",
    page_icon="🎮",
    layout="centered",
)


# ============================================================
# 2. INICIALIZAÇÃO DO SESSION STATE
# ============================================================

st.session_state.setdefault(
    "resultado_analise",
    None,
)

st.session_state.setdefault(
    "texto_analisado",
    None,
)

st.session_state.setdefault(
    "historico",
    [],
)


# ============================================================
# 3. CARREGAMENTO DO MODELO
# ============================================================

tokenizador, modelo, dispositivo = carregar_modelo()


# ============================================================
# 4. ESTILO DA PÁGINA
# ============================================================

st.markdown(
    """
<style>
.block-container {
    max-width: 950px;
    padding-top: 2.5rem;
    padding-bottom: 4rem;
}

.hero {
    padding: 2rem;
    border-radius: 18px;
    background: linear-gradient(
        135deg,
        rgba(46, 57, 92, 0.70),
        rgba(22, 28, 45, 0.85)
    );
    border: 1px solid rgba(126, 192, 238, 0.18);
    margin-bottom: 1.6rem;
}

.titulo-principal {
    font-size: 3rem;
    font-weight: 800;
    margin: 0;
}

.subtitulo {
    color: #b9c4d8;
    font-size: 1.08rem;
    line-height: 1.7;
    margin-top: 0.8rem;
}

.etapa-box {
    padding: 1.1rem;
    border-radius: 14px;
    background-color: rgba(31, 38, 55, 0.78);
    border: 1px solid rgba(140, 160, 200, 0.15);
    min-height: 170px;
}

.etapa-numero {
    font-size: 1.5rem;
    font-weight: 800;
    color: #7ec0ee;
    margin-bottom: 0.4rem;
}

.categoria-box {
    padding: 0.9rem 1rem;
    border-radius: 12px;
    background-color: rgba(35, 42, 60, 0.70);
    border: 1px solid rgba(126, 192, 238, 0.12);
    margin-bottom: 0.6rem;
}

.aviso-box {
    padding: 1rem 1.1rem;
    border-radius: 12px;
    background-color: rgba(28, 76, 58, 0.35);
    border-left: 4px solid #4ade80;
    margin-top: 1rem;
    margin-bottom: 1.5rem;
}

div.stButton > button {
    height: 3.2rem;
    font-size: 1rem;
    font-weight: 700;
    border-radius: 10px;
}
</style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 5. APRESENTAÇÃO DO PROJETO
# ============================================================
st.markdown(
    """
<div class="aviso-box">
<strong>Infraestrutura utilizada</strong>
<br><br>
O ajuste fino e a execução do modelo foram realizados localmente
com PyTorch e aceleração por GPU utilizando uma NVIDIA GeForce RTX 5060.
</div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
    <p class="titulo-principal">🎮 GamePulse AI</p>

    <p class="subtitulo">
    Uma aplicação de Processamento de Linguagem Natural criada para
    identificar automaticamente o assunto principal de avaliações
    escritas por jogadores.
    <br><br>
    O projeto utiliza o BERTimbau, um modelo de linguagem pré-treinado
    em português, ajustado para reconhecer diferentes temas relacionados
    à experiência em jogos.
    </p>
    </div>
        """,
        unsafe_allow_html=True,
)


# ============================================================
# 6. COMO FUNCIONA
# ============================================================

st.subheader("Como funciona")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
            <div class="etapa-box">
            <div class="etapa-numero">01</div>
            <strong>Digite uma avaliação</strong>
            <br><br>
            Escreva uma frase como você escreveria em uma loja,
            fórum, rede social ou comunidade de jogos.
            </div>
                    """,
                    unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="etapa-box">
            <div class="etapa-numero">02</div>
            <strong>O modelo interpreta o texto</strong>
            <br><br>
            A frase é tokenizada e processada pelo modelo BERT
            treinado com avaliações classificadas.
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="etapa-box">
            <div class="etapa-numero">03</div>
            <strong>Você recebe o resultado</strong>
            <br><br>
            O app mostra a categoria principal, a confiança,
            a segunda possibilidade e a distribuição completa.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 7. O QUE O USUÁRIO DEVE DIGITAR
# ============================================================

st.write("")
st.subheader("O que você pode digitar")

st.write(
    """
    Digite uma avaliação curta ou longa, positiva ou negativa.
    O importante é que o texto fale sobre algum aspecto do jogo.
    """
)

exemplos = [
    "Depois da atualização, o FPS caiu muito e o jogo começou a travar.",
    "A história é emocionante e os personagens são muito bem escritos.",
    "O jogo está caro demais para a quantidade de conteúdo oferecida.",
    "O servidor cai toda vez que tento jogar com meus amigos.",
]

for exemplo in exemplos:
    st.markdown(
        f"""
        <div class="categoria-box">
            “{exemplo}”
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 8. CATEGORIAS RECONHECIDAS
# ============================================================

st.write("")
st.subheader("Categorias reconhecidas")

col_a, col_b = st.columns(2)

with col_a:
    st.write(
        """
        - 🐞 **Bug**
        - 📦 **Conteúdo**
        - 📖 **História**
        - 🎯 **Jogabilidade**
        """
    )

with col_b:
    st.write(
        """
        - ⚡ **Performance**
        - 💰 **Preço**
        - 🌐 **Servidor**
        """
    )


# ============================================================
# 9. EXPLICAÇÃO SOBRE A CONFIANÇA
# ============================================================

st.markdown(
    """
        <div class="aviso-box">
        <strong>Como interpretar a confiança</strong>
        <br><br>
        A porcentagem exibida representa a distribuição calculada pelo
        modelo entre as sete categorias.
        <br><br>
        Ela não é uma certeza absoluta. Quando duas categorias ficam muito
        próximas, o sistema informa que a avaliação pode ser ambígua ou tratar
        de mais de um assunto.
        </div>
            """,
            unsafe_allow_html=True,
)


# ============================================================
# 10. INFORMAÇÃO DO DISPOSITIVO
# ============================================================

if str(dispositivo) == "cuda":
    st.caption(
        "Modelo executando com aceleração por GPU: "
        "NVIDIA GeForce RTX 5060"
    )
else:
    st.caption(
        "Modelo executando pela CPU"
    )


# ============================================================
# 11. ÁREA DE ENTRADA
# ============================================================


st.subheader("Analise uma avaliação")

texto_usuario = st.text_area(
    "Digite uma avaliação de jogo:",
    placeholder=(
        "Exemplo: Mesmo com os gráficos no mínimo, "
        "o jogo perde FPS e apresenta travamentos."
    ),
    height=180,
    key="entrada_avaliacao",
)

analisar = st.button(
    "🔍 Analisar avaliação",
    type="primary",
    use_container_width=True,
)



# ============================================================
# 12. PROCESSAMENTO
# ============================================================

if analisar:

    texto_limpo = texto_usuario.strip()

    if not texto_limpo:

        st.warning(
            "Digite uma avaliação antes de realizar a análise."
        )

    else:

        try:

            with st.spinner(
                "O modelo está interpretando a avaliação..."
            ):

                resultado = analisar_avaliacao(
                    texto_limpo,
                    tokenizador,
                    modelo,
                    dispositivo,
                )

            if not isinstance(resultado, dict):

                st.error(
                    "O modelo não retornou um resultado válido."
                )

                st.stop()

            st.session_state["texto_analisado"] = (
                texto_limpo
            )

            st.session_state["resultado_analise"] = (
                resultado
            )

            st.session_state["historico"].append({
                "Texto": texto_limpo,
                "Categoria": resultado["categoria"],
                "Confiança": resultado["confianca"],
                "Segunda categoria": (
                    resultado["categoria_alternativa"]
                ),
            })

            st.switch_page(
                "pages/1_Analise.py"
            )

        except Exception as erro:

            st.error(
                "Não foi possível analisar a avaliação."
            )

            st.exception(erro)