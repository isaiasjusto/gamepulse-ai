# 🎮 GamePulse AI

Aplicação de **Processamento de Linguagem Natural — NLP** desenvolvida para identificar automaticamente o assunto principal de avaliações escritas por jogadores.

O projeto utiliza o **BERTimbau**, um modelo BERT pré-treinado em português, ajustado para classificar avaliações de jogos em sete categorias diferentes.

---

## 📌 Objetivo

Avaliações de jogos podem conter informações importantes sobre problemas técnicos, experiência do jogador, preço, história e qualidade do conteúdo.

O objetivo do GamePulse AI é transformar textos não estruturados em informações organizadas, identificando automaticamente o principal assunto mencionado pelo jogador.

O modelo reconhece as seguintes categorias:

* 🐞 Bug
* 📦 Conteúdo
* 📖 História
* 🎯 Jogabilidade
* ⚡ Performance
* 💰 Preço
* 🌐 Servidor

---

## 🧠 Como funciona

O fluxo da aplicação é composto por quatro etapas:

1. O usuário escreve uma avaliação de jogo.
2. O texto é tokenizado pelo tokenizador do BERTimbau.
3. O modelo processa a avaliação e gera uma probabilidade para cada categoria.
4. A aplicação apresenta:

   * categoria principal;
   * confiança da previsão;
   * segunda categoria mais provável;
   * margem entre as duas categorias;
   * distribuição completa das probabilidades;
   * interpretação automática do resultado.

---

## 🖥️ Aplicação

A interface foi desenvolvida com **Streamlit** e possui duas páginas.

### Página inicial

A página inicial apresenta o projeto, explica as categorias reconhecidas e permite que o usuário digite uma avaliação.

### Página de resultado

A página de resultado exibe:

* categoria prevista;
* indicador visual de confiança;
* gráfico com as probabilidades;
* categoria alternativa;
* interpretação automática;
* histórico das análises realizadas durante a sessão.

---

## 📊 Resultados do modelo

O conjunto inicial possui **420 avaliações**, distribuídas igualmente entre as sete categorias.

A divisão utilizada foi:

* 336 avaliações para treinamento;
* 84 avaliações para teste;
* 60 avaliações por categoria;
* 48 exemplos de treino por categoria;
* 12 exemplos de teste por categoria.

Resultados obtidos no conjunto de teste:

| Métrica            | Resultado |
| ------------------ | --------: |
| Acurácia           |    91,67% |
| Precisão ponderada |    92,35% |
| Recall ponderado   |    91,67% |
| F1-score ponderado |    91,50% |
| Validation Loss    |      0,73 |

O modelo acertou **77 das 84 avaliações** utilizadas no teste.

> Os resultados representam o desempenho nesta base inicial. O projeto ainda será evoluído com avaliações reais, textos mais variados e novas validações.

---

## ⚙️ Tecnologias utilizadas

* Python
* PyTorch
* CUDA
* Hugging Face Transformers
* BERTimbau
* Scikit-learn
* Pandas
* NumPy
* Streamlit
* Plotly
* Jupyter Notebook
* Git LFS

---

## 🚀 Infraestrutura

O ajuste fino e a inferência do modelo foram executados localmente utilizando:

* NVIDIA GeForce RTX 5060
* PyTorch 2.12
* CUDA 13.0
* Precisão mista BF16

A utilização da GPU reduziu o tempo de treinamento e permitiu executar o modelo diretamente na aplicação.

---

## 🗂️ Estrutura do projeto

```text
gamepulse-ai/
├── Inicio.py
├── utils_modelo.py
├── avaliacoes_jogos.csv
├── treinamento_gamepulse.ipynb
├── modelo_gamepulse_final/
│   ├── config.json
│   ├── model.safetensors
│   ├── tokenizer.json
│   └── tokenizer_config.json
├── pages/
│   └── 1_Analise.py
├── .gitattributes
├── .gitignore
└── README.md
```

### Principais arquivos

* `treinamento_gamepulse.ipynb`: preparação dos dados, treinamento e avaliação.
* `Inicio.py`: página inicial da aplicação.
* `pages/1_Analise.py`: página de visualização dos resultados.
* `utils_modelo.py`: carregamento do modelo e funções de inferência.
* `avaliacoes_jogos.csv`: base inicial de avaliações classificadas.
* `modelo_gamepulse_final/`: modelo e tokenizador salvos.

---

## ▶️ Como executar

### 1. Clone o repositório

Como o modelo utiliza Git LFS, instale e inicialize o recurso antes de clonar:

```bash
git lfs install
git clone https://github.com/isaiasjusto/gamepulse-ai.git
cd gamepulse-ai
```

### 2. Crie um ambiente virtual

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux ou macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
python -m pip install --upgrade pip
python -m pip install streamlit torch transformers numpy pandas plotly scikit-learn datasets langid rich
```

### 4. Execute a aplicação

```bash
python -m streamlit run Inicio.py
```

A aplicação será aberta normalmente em:

```text
http://localhost:8501
```

---

## 💬 Exemplos para teste

### Performance

```text
Mesmo com os gráficos no mínimo, o jogo perde FPS e apresenta travamentos constantes.
```

### História

```text
A narrativa é emocionante e os personagens são muito bem desenvolvidos.
```

### Preço

```text
O jogo está caro demais para a quantidade de conteúdo oferecida.
```

### Servidor

```text
O servidor caiu durante a partida e fui desconectado.
```

### Bug

```text
A missão principal travou e não consigo continuar o jogo.
```

---

## 🔎 Interpretação da confiança

A porcentagem exibida representa a distribuição calculada pelo modelo entre as sete categorias.

Ela não deve ser interpretada como uma certeza absoluta.

A aplicação considera também a margem entre a primeira e a segunda categoria para identificar situações como:

* alta confiança;
* confiança moderada;
* categoria predominante;
* baixa confiança;
* texto ambíguo.

Quando duas categorias apresentam valores muito próximos, a aplicação informa que o texto pode abordar mais de um assunto.

---

## ⚠️ Limitações

Esta é uma primeira versão do projeto.

Algumas limitações atuais:

* base inicial relativamente pequena;
* avaliações majoritariamente sintéticas;
* classificação de apenas uma categoria principal;
* confusão ocasional entre Bug, Performance e Servidor;
* probabilidades ainda não calibradas;
* modelo ainda não validado em ambiente de produção.

---

## 🛣️ Próximos passos

* coletar avaliações reais de jogos;
* ampliar e diversificar o dataset;
* melhorar a distinção entre Bug, Performance e Servidor;
* avaliar calibração das probabilidades;
* adicionar matriz de confusão à documentação;
* testar classificação multirrótulo;
* permitir múltiplos assuntos por avaliação;
* publicar a aplicação online;
* criar uma API para consumo do modelo;
* adicionar testes automatizados.

---

## 📚 Aprendizados

Durante o desenvolvimento foram trabalhados conceitos como:

* preparação e validação de dados;
* divisão estratificada entre treino e teste;
* tokenização de textos;
* ajuste fino de modelos BERT;
* classificação multiclasse;
* uso de GPU com CUDA;
* precisão mista BF16;
* avaliação com accuracy, precision, recall e F1-score;
* análise de erros do modelo;
* inferência com PyTorch;
* construção de aplicações com Streamlit;
* organização do projeto em módulos;
* versionamento de modelos grandes com Git LFS.

---

## 👨‍💻 Autor

Desenvolvido por **Isaias Justo**.

Projeto criado para estudo e aplicação prática de Machine Learning, NLP, PyTorch, BERT e desenvolvimento de aplicações de dados.

---

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais e de portfólio.
