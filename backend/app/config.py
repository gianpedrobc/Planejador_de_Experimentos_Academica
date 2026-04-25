"""
config.py - Configurações do sistema.
"""

import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configurações de banco de dados
DB_PATH = os.getenv("DB_PATH", "./experimentos.db")

# Configurações de API
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_DEBUG = os.getenv("API_DEBUG", "False").lower() == "true"

# Configurações de LLM (Google Generative AI)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Configurações de CORS
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",  # Vite
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

# Configurações de logs
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
