# ============================================================
# GAMEPULSE AI — FUNÇÕES DO MODELO
# Arquivo: utils_modelo.py
# ============================================================

from pathlib import Path

import numpy as np
import streamlit as st
import torch

from transformers import (
    BertForSequenceClassification,
    BertTokenizer,
)


# ============================================================
# 1. CAMINHOS DO PROJETO
# ============================================================

# Pasta em que o arquivo utils_modelo.py está salvo.
PASTA_PROJETO = Path(__file__).resolve().parent

# Pasta que contém o modelo e o tokenizador treinados.
PASTA_MODELO = PASTA_PROJETO / "modelo_gamepulse_final"


# ============================================================
# 2. CARREGAMENTO DO MODELO
# ============================================================

@st.cache_resource
def carregar_modelo():
    """
    Carrega o tokenizador e o modelo somente uma vez.

    Retorna:
        tokenizador
        modelo
        dispositivo utilizado: CUDA ou CPU
    """

    if not PASTA_MODELO.exists():
        raise FileNotFoundError(
            f"Pasta do modelo não encontrada: {PASTA_MODELO}"
        )

    dispositivo = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    tokenizador = BertTokenizer.from_pretrained(
        PASTA_MODELO
    )

    modelo = BertForSequenceClassification.from_pretrained(
        PASTA_MODELO
    )

    modelo.to(dispositivo)
    modelo.eval()

    return tokenizador, modelo, dispositivo


# ============================================================
# 3. ANÁLISE DE UMA AVALIAÇÃO
# ============================================================

def analisar_avaliacao(
    texto,
    tokenizador,
    modelo,
    dispositivo,
):
    """
    Classifica uma avaliação de jogo.

    Retorna um dicionário contendo:
        categoria principal;
        confiança principal;
        categoria alternativa;
        confiança alternativa;
        margem entre primeira e segunda;
        probabilidades de todas as categorias.
    """

    texto = texto.strip()

    if not texto:
        raise ValueError(
            "O texto da avaliação não pode estar vazio."
        )

    # Transforma o texto em tensores.
    entradas = tokenizador(
        texto,
        return_tensors="pt",
        padding=True,
        truncation=True,
        max_length=128,
    )

    # Move os tensores para GPU ou CPU.
    entradas = {
        nome: tensor.to(dispositivo)
        for nome, tensor in entradas.items()
    }

    # Inferência sem cálculo de gradientes.
    with torch.inference_mode():
        saida = modelo(**entradas)

    # Converte logits em probabilidades.
    probabilidades_tensor = torch.softmax(
        saida.logits,
        dim=1,
    )[0]

    probabilidades = (
        probabilidades_tensor
        .detach()
        .cpu()
        .numpy()
    )

    # Ordena da maior para a menor probabilidade.
    ordem = np.argsort(probabilidades)[::-1]

    indice_principal = int(ordem[0])
    indice_alternativo = int(ordem[1])

    categoria_principal = modelo.config.id2label[
        indice_principal
    ]

    categoria_alternativa = modelo.config.id2label[
        indice_alternativo
    ]

    confianca = float(
        probabilidades[indice_principal]
    )

    confianca_alternativa = float(
        probabilidades[indice_alternativo]
    )

    margem = confianca - confianca_alternativa

    # Cria um dicionário simples, adequado ao session_state.
    probabilidades_por_categoria = {
        modelo.config.id2label[indice]: float(probabilidade)
        for indice, probabilidade in enumerate(probabilidades)
    }

    return {
        "categoria": categoria_principal,
        "confianca": confianca,
        "categoria_alternativa": categoria_alternativa,
        "confianca_alternativa": confianca_alternativa,
        "margem": margem,
        "probabilidades_por_categoria": (
            probabilidades_por_categoria
        ),
    }


# ============================================================
# 4. INTERPRETAÇÃO DA CONFIANÇA
# ============================================================

def interpretar_confianca(confianca, margem):
    """
    Interpreta a força da previsão considerando:
        probabilidade principal;
        margem para a segunda categoria.

    Os limites são regras de negócio da V1.
    """

    if confianca >= 0.70:
        return "Alta confiança"

    if confianca >= 0.55 and margem >= 0.30:
        return "Alta confiança relativa"

    if confianca >= 0.45 and margem >= 0.15:
        return "Confiança moderada"

    if margem >= 0.20:
        return (
            "Categoria predominante, "
            "mas com probabilidade moderada"
        )

    return "Baixa confiança ou avaliação ambígua"

