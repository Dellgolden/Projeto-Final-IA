# TestGenie – Gerador Inteligente de Testes Unitários

## Objetivo
Gerar automaticamente testes unitários para código Python usando IA generativa (Gemini).

## Como rodar
1. Instale as dependências:
   pip install -r requirements.txt

2. Crie o arquivo .env com sua chave da API Gemini.

3. Execute:
   streamlit run main.py

## Como funciona
Cole um trecho de código Python na interface e receba testes unitários gerados automaticamente.

## MVP
- Geração de testes unitários para funções Python.
- Interface web simples via Streamlit.

## Possíveis evoluções
- Suporte a outras linguagens.
- Geração de mocks e testes parametrizados.
- Integração com repositórios GitHub.
