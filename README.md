# 🔬 Planejador de Experimentos de Pesquisa Acadêmica

Sistema inteligente de planejamento de experimentos acadêmicos com IA generativa e revisão humana (human-in-the-loop).

## 📋 Visão Geral

Este projeto implementa um sistema de microserviços que utiliza:
- **Backend**: FastAPI + LangGraph com persistência SQLite
- **Frontend**: React com interface intuitiva
- **IA**: Integração com Google Generative AI
- **Arquitetura**: Microserviços com Docker e Docker Compose

## ✨ Funcionalidades

### Fluxo Principal
1. **Aluno propõe** um objetivo de experimento
2. **Agente Pesquisador** gera a base teórica
3. **Agente Metodológico** cria o protocolo experimental
4. **Agente de Segurança** identifica riscos e alertas
5. **Professor revisa** e aprova ou rejeita com feedback
6. **Loop de correção** se necessário

### Características Técnicas
- ✅ Test-Driven Development (TDD) com pytest
- ✅ Persistência de sessão com `thread_id`
- ✅ Human-in-the-loop com interrupções no grafo
- ✅ Checkpointer SQLite para continuidade
- ✅ API RESTful com FastAPI
- ✅ CORS configurado
- ✅ Logs estruturados
- ✅ Docker e Docker Compose

## 🚀 Quick Start

### Opção 1: Com Docker Compose (Recomendado)

```bash
# 1. Clone ou extraia o projeto
cd "Planejador de Experimentos de Pesquisa Acadêmica"

# 2. Configure as variáveis de ambiente
cp .env.example .env
# Edite .env e adicione sua GOOGLE_API_KEY

# 3. Suba os containers
docker-compose up -d

# 4. Acesse
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# Docs: http://localhost:8000/docs
```

### Opção 2: Desenvolvimento Local

**Pré-requisitos:**
- Python 3.10+
- Node.js 18+

**Backend:**
```bash
# 1. Crie ambiente virtual
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 2. Instale dependências
pip install -r requirements.txt

# 3. Configure .env
cp ../.env.example .env
# Edite .env com suas configurações

# 4. Execute testes
pytest tests/ -v -s

# 5. Inicie servidor
python -m uvicorn app.main:app --reload
# Backend rodará em http://localhost:8000
```

**Frontend:**
```bash
cd frontend

# 1. Instale dependências
npm install

# 2. Configure API URL em .env
echo "REACT_APP_API_URL=http://localhost:8000" > .env.local

# 3. Inicie desenvolvimento
npm run dev
# Frontend rodará em http://localhost:5173
```

## 📊 Estrutura do Projeto

```
.
├── backend/
│   ├── app/
│   │   ├── main.py              # API FastAPI
│   │   ├── graph.py             # Grafo LangGraph
│   │   ├── state.py             # Estado (TypedDict)
│   │   ├── config.py            # Configurações
│   │   └── __init__.py
│   ├── tests/
│   │   ├── test_state.py        # Testes do estado
│   │   ├── test_graph.py        # Testes do grafo
│   │   └── test_api.py          # Testes da API
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .gitignore
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Componente principal
│   │   ├── App.css              # Estilos
│   │   ├── main.jsx             # Entrada React
│   │   ├── index.css            # Estilos globais
│   │   └── services/
│   │       └── api.js           # Serviço HTTP
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── Dockerfile
│   └── .gitignore
├── docker-compose.yml           # Orquestração
├── .env                         # Variáveis de ambiente
├── .env.example                 # Template
└── README.md                    # Este arquivo
```

## 🧪 Testes (TDD)

Todos os testes foram escritos **ANTES** da implementação:

```bash
cd backend

# Executar todos os testes
pytest tests/ -v -s

# Testes específicos
pytest tests/test_state.py -v
pytest tests/test_graph.py -v
pytest tests/test_api.py -v

# Com cobertura
pytest tests/ --cov=app --cov-report=html
```

### Estrutura dos Testes

**test_state.py:**
- ✅ Criação de estado inicial
- ✅ Estado com valores preenchidos
- ✅ Estado após rejeição
- ✅ Validação de tipos

**test_graph.py:**
- ✅ Agentes (nós) processam entrada → saída
- ✅ Agente metodológico usa feedback
- ✅ Agente de segurança valida alertas
- ✅ Fluxo completo até interrupção
- ✅ Roteamento condicional (aprovação/rejeição)
- ✅ Persistência com thread_id

**test_api.py:**
- ✅ Endpoints retornam status 200
- ✅ Request/Response válidos
- ✅ Aprovação finaliza fluxo
- ✅ Rejeição volta para correção
- ✅ Idempotência com thread_id

## 📡 API Endpoints

### Health Check
```
GET /health
GET /
```

### Experimentos
```
POST /iniciar_experimento
{
  "objetivo_aluno": "Estudar pH em reações químicas",
  "thread_id": "sessao_aluno_001"
}

POST /aprovar_experimento
{
  "thread_id": "sessao_aluno_001",
  "aprovado": true,
  "feedback": ""
}

GET /experimento/{thread_id}
```

## 🔑 Variáveis de Ambiente

```env
# Backend
API_HOST=0.0.0.0
API_PORT=8000
API_DEBUG=False
LOG_LEVEL=INFO

# Database
DB_PATH=./experimentos.db

# Google AI (obtém em https://makersuite.google.com/app/apikey)
GOOGLE_API_KEY=your_key_here

# Frontend
REACT_APP_API_URL=http://localhost:8000
```

## 🏗️ Arquitetura

### Grafo LangGraph

```
agente_pesquisador
        ↓
agente_metodologico
        ↓
agente_seguranca
        ↓
aguardar_revisao (INTERRUPÇÃO)
        ↓
[Decisão Condicional]
  ├─ Aprovado → END (Finalizado)
  └─ Rejeitado → agente_metodologico (Loop de correção)
```

### Estado (TypedDict)

```python
{
    "objetivo_aluno": str,
    "base_teorica": str,
    "protocolo_passos": str,
    "alertas_seguranca": str,
    "aprovado_pelo_professor": bool,
    "feedback_orientador": str
}
```

## 📝 Exemplo de Uso

1. **Iniciar experimento:**
```javascript
const response = await iniciarExperimento("Estudar pH em reações químicas");
// Retorna estado parcial com base teórica, protocolo e alertas
```

2. **Revisor aprova:**
```javascript
await aprovarExperimento(response.thread_id);
// Finaliza experimento
```

3. **Revisor rejeita com feedback:**
```javascript
await rejeitarExperimento(
  response.thread_id, 
  "Protocolo precisa de mais detalhes"
);
// Volta para correção (agente_metodologico)
```

## 🔐 Segurança

- ✅ Variáveis de ambiente com `.env`
- ✅ Chaves de API nunca hardcodadas
- ✅ CORS configurado
- ✅ Validação com Pydantic
- ✅ SQLite com checkpointer seguro
- ✅ Logs com thread_id para rastreamento

## 📈 Logs

Sistema com logs estruturados e legíveis:

```
[BACKEND] Iniciando servidor...
[AGENTE PESQUISADOR] Gerando base teórica...
[AGENTE METODOLÓGICO] Criando protocolo...
[AGENTE SEGURANÇA] Avaliando riscos...
[HUMAN-IN-LOOP] Aguardando aprovação...
[FLUXO] Experimento aprovado! Finalizando...
```

## 🚢 Deploy

### Com Docker Compose (Local)
```bash
docker-compose up -d
```

### Production (Ajustes recomendados)
```env
API_DEBUG=False
LOG_LEVEL=WARNING
```

## 📦 Dependências Principais

**Backend:**
- fastapi==0.104.1
- langgraph==0.0.25
- langchain==0.1.0
- langgraph-checkpoint-sqlite==0.0.11
- pytest==7.4.3

**Frontend:**
- react==18.2.0
- vite==5.0.0

## 🤝 Contribuindo

1. Crie uma branch: `git checkout -b feature/nova-feature`
2. Commit: `git commit -m 'Adicioner nova feature'`
3. Push: `git push origin feature/nova-feature`
4. Crie Pull Request

## 📄 Licença

MIT License - veja LICENSE para detalhes

## 🆘 Troubleshooting

**Backend não inicia em Docker:**
```bash
docker-compose down
docker system prune -a
docker-compose up --build
```

**Frontend não conecta ao backend:**
- Verifique `REACT_APP_API_URL` em `.env`
- Confirme que backend está em `http://localhost:8000`
- Verifique CORS em `backend/app/config.py`

**Testes falhando:**
```bash
cd backend
pip install -r requirements.txt
pytest tests/ -v --tb=short
```

## 📚 Referências

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LangGraph Documentation](https://python.langchain.com/langgraph)
- [React Documentation](https://react.dev/)
- [Docker Documentation](https://docs.docker.com/)

---

**Desenvolvido com ❤️ por Engenheiro de Software**

Versão: 1.0.0 | Última atualização: 2024
