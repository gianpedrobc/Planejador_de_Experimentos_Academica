# Backend Dockerfile
# Imagem base Python 3.10
FROM python:3.10-slim

# Definir diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements.txt
COPY backend/requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir --default-timeout=1000 -r requirements.txt

# Copiar código do backend
COPY backend/app ./app

# Criar arquivo vazio para testes
RUN touch /app/__init__.py

# Expor porta
EXPOSE 8000

# Comando para rodar a aplicação
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
