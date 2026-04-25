Atue como um Engenheiro de Software Sênior e Arquiteto de IA, especialista em Python, FastAPI, LangGraph, Docker, React e Test-Driven Development (TDD).

Sua missão é desenvolver o código fundacional de um sistema chamado "Planejador de Experimentos de Pesquisa Acadêmica", seguindo boas práticas de engenharia de software modernas e arquitetura de microserviços.

### 1. Arquitetura Geral
O sistema deve ser dividido em microserviços:
- backend (FastAPI + LangGraph)
- frontend (React)
- banco de persistência (SQLite inicialmente, preparado para futura migração)
Utilizar Docker para orquestração.

### 2. Boas Práticas Obrigatórias
- **Ambiente Python:** Utilizar ambiente virtual (venv).
- **Variáveis de Ambiente:** Utilizar arquivo `.env` (python-dotenv). Nunca hardcodar chaves de API (ex: `GOOGLE_API_KEY=your_key_here`).

### 3. Estrutura de Pastas
/backend
  /app
    main.py
    graph.py
    state.py
    config.py
  requirements.txt
  Dockerfile
/frontend
  /src
    App.jsx
    services/api.js
  package.json
  Dockerfile
/docker-compose.yml
/.env

### 4. Backend (FastAPI + LangGraph)
- **Stack:** FastAPI, LangGraph, langchain-google-genai.
- **Persistência:** Utilizar a biblioteca oficial `langgraph-checkpoint-sqlite` (SqliteSaver).
- **Estado (TypedDict - state.py):**
  - objetivo_aluno: str
  - base_teorica: str
  - protocolo_passos: str
  - alertas_seguranca: str
  - aprovado_pelo_professor: bool
  - feedback_orientador: str (Usado caso o orientador rejeite o experimento)

### 5. Fluxo do Grafo (graph.py)
Nós: `agente_pesquisador` → `agente_metodologico` → `agente_seguranca` → `aguardar_revisao`
- Implementar interrupção: `interrupt_before=["aguardar_revisao"]`.
- **Roteamento Condicional:** Após o nó `aguardar_revisao`, crie um `conditional_edge`. Se `aprovado_pelo_professor` for True, vá para `END`. Se False, volte para o `agente_metodologico` (para que ele corrija o protocolo usando o `feedback_orientador`).
- O grafo compilado DEVE usar um `checkpointer` (SqliteSaver) para garantir a memória da sessão usando um `thread_id`.

### 6. API (FastAPI - main.py)
- **POST /iniciar_experimento**
  - Request: `{"objetivo_aluno": "string", "thread_id": "string"}`
  - Response: Estado parcial até a pausa.
- **POST /aprovar_experimento**
  - Request: `{"thread_id": "string", "aprovado": boolean, "feedback": "string"}` (feedback preenchido se aprovado=false).
  - Response: Retoma o grafo do estado salvo, atualiza os dados e retorna o estado final ou o novo ciclo.

### 7. Frontend (React)
- **Requisitos:** Interface simples com campo para objetivo, botão "Iniciar Experimento" e área para exibir o resultado parcial.
- **Ação do Orientador:** Botões "Aprovar" (encerra) e "Rejeitar" (Abre um campo de texto para digitar o motivo da rejeição e envia para a API).
- **Integração:** Criar `services/api.js` usando fetch ou axios para consumir o backend.

### 8. Dockerização
- **Backend Dockerfile:** Base `python:3.10`. Instalar dependências, rodar FastAPI com uvicorn.
- **Frontend Dockerfile:** Base `node:18`. Build do React e servir (ex: vite preview ou nginx).
- **docker-compose.yml:** Serviços `backend` (porta 8000) e `frontend` (porta 3000), configurando volumes, envs e dependências (depends_on).

### 9. Logs
Adicionar logs claros no backend, ex:
[BACKEND] Iniciando servidor...
[AGENTE PESQUISADOR] Gerando base teórica...
[AGENTE METODOLÓGICO] Criando protocolo...
[AGENTE SEGURANÇA] Avaliando riscos...
[HUMAN-IN-LOOP] Aguardando aprovação...

### 10. Segurança (básico)
- Uso de `.env`.
- Validação de inputs (Pydantic).
- CORS configurado no FastAPI para permitir o front local.

### 11. Entrega
Por favor, escreva e separe o código fonte completo nos seguintes arquivos:
1. `requirements.txt`
2. `state.py`
3. `graph.py`
4. `main.py`
5. `backend/Dockerfile`
6. `App.jsx`
7. `api.js`
8. `frontend/Dockerfile`
9. `docker-compose.yml`

### 12. Regras Avançadas

- O agente_metodologico deve usar o campo `feedback_orientador` para corrigir o protocolo quando houver rejeição.
- As respostas da API devem conter:
  - estado completo
  - status do fluxo ("em_revisao", "finalizado", "em_correcao")
- Garantir idempotência baseada no `thread_id`.
- Logs devem incluir:
  - thread_id
  - nome do nó atual
  - resumo do estado
- No frontend, utilizar gerenciamento de estado com React (useState ou useReducer).


Certifique-se de que o código seja limpo, comentado em Português e siga estritamente a arquitetura solicitada.


---

# 1. Regra Principal (OBRIGATÓRIO)

Você DEVE seguir o ciclo:

1. Escrever testes primeiro (FAIL)
2. Implementar o código mínimo (PASS)
3. Refatorar mantendo os testes passando

NUNCA escreva código antes dos testes.

---

# 2. Estrutura de Testes

Crie a seguinte estrutura:

/backend/tests
test_state.py
test_graph.py
test_api.py

---

# 3. Escopo dos Testes

Você deve criar testes para:

## 3.1 Estado

* Validar estrutura do estado (TypedDict)
* Validar valores iniciais

## 3.2 Agentes (Nodes)

* agente_pesquisador
* agente_metodologico
* agente_seguranca

Testar:

* entrada → saída
* alteração correta do estado

---

## 3.3 Fluxo do Grafo (LangGraph)

Testar:

* Execução completa até interrupção
* Persistência com thread_id
* Comportamento do Human-in-the-loop
* Loop de correção (quando rejeitado)

---

## 3.4 API (FastAPI)

Testar:

### POST /iniciar_experimento

* status 200
* retorno do estado parcial

### POST /aprovar_experimento

* aprovação → finaliza fluxo
* rejeição → retorna para correção

---

# 4. Ferramentas

Utilizar:

* pytest
* pytest-asyncio
* fastapi.testclient (TestClient)

---

# 5. Ordem de Implementação (CRÍTICO)

Para cada módulo:

1. Gerar testes completos
2. Mostrar que falhariam (explicar brevemente)
3. Implementar código mínimo para passar
4. Refatorar

---

# 6. Qualidade dos Testes

Os testes devem:

* Ser claros e legíveis
* Testar comportamento real (não superficial)
* Cobrir casos de sucesso e erro
* Incluir prints de debug:

Exemplo:
[TEST] Iniciando teste do agente pesquisador...

---

# 7. Integração com LangGraph

Simular ou mockar chamadas de LLM quando necessário, focando na lógica do fluxo.

---

# 8. Persistência

Testar:

* Uso de thread_id
* Continuidade do estado entre chamadas

---

# 9. Resultado Esperado

A saída deve ser organizada em:

1. Arquivos de teste completos
2. Implementação correspondente
3. Explicação breve do ciclo TDD aplicado

---

# 10. Regras Finais

* Código limpo e tipado
* Comentários em português
* Sem código desnecessário
* Foco em confiabilidade e testabilidade

---

Inicie gerando os testes do estado (test_state.py).
