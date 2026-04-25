# Frontend Dockerfile
# Multi-stage build

# Stage 1: Build
FROM node:18-alpine AS builder

WORKDIR /app

# Copiar arquivos do frontend
COPY frontend/package.json frontend/package-lock.json* ./

# Instalar dependências
RUN npm install

# Copiar código-fonte
COPY frontend/src ./src
COPY frontend/index.html ./
COPY frontend/vite.config.js ./

# Build
RUN npm run build

# Stage 2: Production
FROM node:18-alpine

WORKDIR /app

# Instalar serve para servir arquivos estáticos
RUN npm install -g serve

# Copiar build do stage anterior
COPY --from=builder /app/dist ./dist

# Expor porta
EXPOSE 3000

# Comando para rodar a aplicação
CMD ["serve", "-s", "dist", "-l", "3000"]
