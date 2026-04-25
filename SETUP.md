# 🚀 Guia de Instalação e Execução

## Opção 1: Docker Compose (Recomendado - Mais Fácil)

### Pré-requisitos
- Docker instalado
- Docker Compose instalado

### Passo a Passo

```bash
# 1. Navigue até a pasta do projeto
cd "Planejador de Experimentos de Pesquisa Acadêmica"

# 2. Configure as variáveis de ambiente (opcional)
# Copie o .env.example para .env se necessário
cp .env.example .env

# 3. Inicie os containers
docker-compose up -d

# 4. Aguarde os serviços iniciarem (cerca de 30-60 segundos)
docker-compose ps

# Você verá os containers iniciando:
# backend      ... running
# frontend     ... running
# postgres     ... running

# 5. Acesse a aplicação
# Frontend:  http://localhost:3000
# Backend:   http://localhost:8000
# Docs API:  http://localhost:8000/docs
```

### Verificar Status

```bash
# Ver logs do backend
docker-compose logs -f backend

# Ver logs do frontend
docker-compose logs -f frontend

# Parar tudo
docker-compose down

# Limpar tudo (remover volumes)
docker-compose down -v
```

---

## Opção 2: Desenvolvimento Local

### Pré-requisitos
- Python 3.10 ou superior
- Node.js 18 ou superior
- Git (opcional)

### Backend (FastAPI + LangGraph)

#### Windows PowerShell

```powershell
# 1. Navegue até backend
cd backend

# 2. Crie ambiente virtual
python -m venv venv

# 3. Ative ambiente virtual
venv\Scripts\activate

# 4. Instale dependências
pip install -r requirements.txt

# 5. Configure .env (opcional)
copy ..\env.example .env
# Edite .env com suas configurações

# 6. Rode os testes (TDD)
pytest tests/ -v -s

# 7. Inicie o servidor
python -m uvicorn app.main:app --reload

# O backend estará rodando em http://localhost:8000
# Docs: http://localhost:8000/docs
```

#### Linux/Mac

```bash
# 1. Navegue até backend
cd backend

# 2. Crie ambiente virtual
python3 -m venv venv

# 3. Ative ambiente virtual
source venv/bin/activate

# 4. Instale dependências
pip install -r requirements.txt

# 5. Configure .env (opcional)
cp ../env.example .env
# Edite .env com suas configurações

# 6. Rode os testes (TDD)
pytest tests/ -v -s

# 7. Inicie o servidor
python -m uvicorn app.main:app --reload

# O backend estará rodando em http://localhost:8000
```

### Frontend (React + Vite)

#### Windows PowerShell

```powershell
# 1. Abra novo PowerShell/Terminal
# 2. Navegue até frontend
cd frontend

#instale o Node.js
install OpenJS.NodeJS

# 3. Instale dependências
npm install

# 4. Configure variáveis (opcional)
# Crie arquivo .env.local
echo "REACT_APP_API_URL=http://localhost:8000" > .env.local

# 5. Inicie desenvolvedor
npm run dev

# O frontend estará rodando em http://localhost:5173
# (Vite usa 5173, não 3000, por padrão)
```

#### Linux/Mac

```bash
# 1. Abra novo terminal
# 2. Navegue até frontend
cd frontend

# 3. Instale dependências
npm install

# 4. Configure variáveis (opcional)
echo "REACT_APP_API_URL=http://localhost:8000" > .env.local

# 5. Inicie desenvolvedor
npm run dev

# O frontend estará rodando em http://localhost:5173
```

### Acessar a Aplicação

Abra no seu navegador:
- **Frontend**: http://localhost:5173 (ou http://localhost:3000 se configurado)
- **Backend**: http://localhost:8000/docs
- **API**: http://localhost:8000

---

## Testando o Fluxo Completo

### 1. Health Check

```bash
# Verificar se backend está online
curl http://localhost:8000/health
# Resposta esperada: {"status": "healthy", "service": "backend"}
```

### 2. Frontend - Propor Experimento

1. Acesse http://localhost:3000 ou http://localhost:5173
2. Digite um objetivo, ex: "Estudar pH em reações químicas"
3. Clique em "Iniciar Experimento"
4. Aguarde processamento (2-5 segundos)

### 3. Revisor - Aprovar ou Rejeitar

Após o experimento ser processado, você verá:
- ✓ Objetivo do Aluno
- ✓ Base Teórica
- ✓ Protocolo Experimental
- ✓ Alertas de Segurança

Clique em:
- **"Aprovar Experimento"** → Finaliza o processo ✓
- **"Rejeitar"** → Adicione feedback e o agente corrige

---

## Estrutura de Pastas Esperada

```
Planejador de Experimentos de Pesquisa Acadêmica/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── graph.py
│   │   ├── state.py
│   │   ├── config.py
│   │   └── __init__.py
│   ├── tests/
│   │   ├── test_state.py
│   │   ├── test_graph.py
│   │   ├── test_api.py
│   │   └── __init__.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── pytest.ini
│   └── .gitignore
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── main.jsx
│   │   ├── index.css
│   │   └── services/
│   │       └── api.js
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── Dockerfile
│   └── .gitignore
│
├── docker-compose.yml
├── .env
├── .env.example
├── README.md
├── PLAN.md
├── SETUP.md (este arquivo)
└── prompt.md
```

---

## Variáveis de Ambiente Importantes

### Backend (.env)

```env
# API
API_HOST=0.0.0.0
API_PORT=8000
API_DEBUG=True    # True para dev, False para prod
LOG_LEVEL=INFO

# Database
DB_PATH=./experimentos.db

# Google AI (obtém em https://makersuite.google.com)
GOOGLE_API_KEY=your_key_here
```

### Frontend (.env.local)

```env
REACT_APP_API_URL=http://localhost:8000
```

---

## Troubleshooting

### Backend não inicia

```bash
# Verificar se porta 8000 está em uso
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Caso necessário, mudar porta em .env
API_PORT=8001
```

### Frontend não conecta ao backend

1. Verifique se backend está rodando: http://localhost:8000/health
2. Verifique CORS em `backend/app/config.py`
3. Verifique `REACT_APP_API_URL` em `.env.local`

### Docker - Container não inicia

```bash
# Limpar cache do Docker
docker system prune -a

# Rebuildar sem cache
docker-compose up --build

# Ver logs de erro
docker-compose logs backend
```

### Testes falhando

```bash
# Backend deve estar na venv
cd backend
source venv/bin/activate  # ou venv\Scripts\activate (Windows)

# Reinstalar dependências
pip install --force-reinstall -r requirements.txt

# Rodar testes com mais detalhes
pytest tests/ -v --tb=long
```

---

## Próximos Passos Recomendados

1. **Explore a API**
   - Acesse http://localhost:8000/docs
   - Teste os endpoints
   - Leia a documentação interativa

2. **Rodando Testes**
   ```bash
   cd backend
   pytest tests/ -v -s
   ```

3. **Modificar o Código**
   - Backend recarrega automaticamente com `--reload`
   - Frontend recarrega com Hot Module Replacement (HMR)

4. **Build para Produção**
   ```bash
   # Backend
   cd backend
   pip install -r requirements.txt
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
   
   # Frontend
   cd frontend
   npm run build
   # Arquivos em `dist/`
   ```

---

## Recursos Úteis

- Frontend rodando em:         http://localhost:3000 (ou 5173)
- API Backend:                 http://localhost:8000
- Documentação Interativa:     http://localhost:8000/docs
- Servidor PostgreSQL:         localhost:5432
- Banco de dados experimentos: `./experimentos.db` (SQLite)

---

## Comandos Úteis

```bash
# Backend
pytest tests/                          # Rodar todos os testes
pytest tests/test_state.py -v          # Teste específico
python -m pytest tests/ --cov=app      # Com cobertura

# Frontend
npm run dev                            # Desenvolvimento
npm run build                          # Build produção
npm run preview                        # Preview do build

# Docker
docker-compose up -d                   # Iniciar
docker-compose down                    # Parar
docker-compose logs -f backend         # Logs
docker-compose restart backend         # Reiniciar
```

---

## Suporte

Consulte os arquivos:
- **README.md** - Documentação completa
- **PLAN.md** - Planejamento detalhado
- **prompt.md** - Requisitos originais

---

**Boa sorte! 🚀**
