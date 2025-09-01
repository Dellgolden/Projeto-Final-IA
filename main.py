import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

st.title("TestGenie – Gerador de Testes Unitários com IA")

codigo = st.text_area("Cole aqui o código Python para gerar testes:")

if st.button("Gerar testes"):
    if not codigo.strip():
        st.warning("Cole um código para gerar testes.")
    else:
        prompt = f"Escreva testes unitários para o seguinte código Python:\n\n{codigo}\n\nUse pytest."
        response = genai.generate_text(model="gemini-pro", prompt=prompt)
        st.code(response.result, language="python")
