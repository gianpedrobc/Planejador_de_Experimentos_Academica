"""
test_gemini_integration.py - Teste rápido da integração com Gemini
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Carregar variáveis de ambiente
load_dotenv()

def test_gemini_connection():
    """Testa conexão com Gemini"""
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            temperature=0.5,
            timeout=120  # 2 minutos
        )
        
        resposta = llm.invoke("Diga 'Gemini funcionando!' em uma frase curta.")
        print(f"✅ Gemini conectado com sucesso!")
        print(f"Resposta: {resposta.content}")
        return True
    except Exception as e:
        print(f"❌ Erro ao conectar ao Gemini: {e}")
        return False

if __name__ == "__main__":
    test_gemini_connection()
