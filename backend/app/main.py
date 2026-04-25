"""
main.py - API FastAPI para o sistema de planejamento de experimentos.
"""

import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging

from app.state import ExperimentoState, criar_estado_inicial
from app.graph import grafo_experimento
from app.config import CORS_ORIGINS, API_DEBUG, LOG_LEVEL

# Configurar logging
logging.basicConfig(
    level=LOG_LEVEL,
    format="[%(asctime)s] %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Criar instância da API
app = FastAPI(
    title="Planejador de Experimentos de Pesquisa Acadêmica",
    description="API para planejamento de experimentos com IA e revisão humana",
    version="1.0.0"
)

# Adicionar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Modelos Pydantic
class IniciarExperimentoRequest(BaseModel):
    """Request para iniciar um experimento."""
    objetivo_aluno: str
    thread_id: str


class AprovarExperimentoRequest(BaseModel):
    """Request para aprovar ou rejeitar um experimento."""
    thread_id: str
    aprovado: bool
    feedback: str = ""


class EstadoResponse(BaseModel):
    """Response com o estado atual."""
    estado: ExperimentoState
    status_fluxo: str
    thread_id: str


# Endpoints
@app.get("/")
async def root():
    """Endpoint raiz."""
    logger.info("[BACKEND] Servidor iniciado")
    return {
        "mensagem": "Bem-vindo ao Planejador de Experimentos de Pesquisa Acadêmica",
        "versao": "1.0.0",
        "status": "online"
    }


@app.get("/health")
async def health_check():
    """Health check da API."""
    logger.info("[HEALTH] Verificação de saúde realizada")
    return {"status": "healthy", "service": "backend"}


@app.post("/iniciar_experimento", response_model=EstadoResponse)
async def iniciar_experimento(request: IniciarExperimentoRequest):
    """
    Endpoint para iniciar um novo experimento.
    
    Fluxo:
    1. Cria estado inicial
    2. Executa grafo até a pausa (interrupt_before)
    3. Retorna estado parcial para revisão
    
    Args:
        request: IniciarExperimentoRequest contendo objetivo_aluno e thread_id
        
    Returns:
        EstadoResponse com estado parcial e status
    """
    try:
        logger.info(f"[API] POST /iniciar_experimento - thread_id: {request.thread_id}")
        print(f"[BACKEND] Iniciando experimento para: {request.objetivo_aluno}")
        
        # Criar estado inicial
        estado_inicial = criar_estado_inicial()
        estado_inicial["objetivo_aluno"] = request.objetivo_aluno
        
        # Executar grafo com thread_id para persistência
        logger.info(f"[GRAFO] Executando para thread_id: {request.thread_id}")
        
        # Executar grafo até a interrupção
        final_state = None
        for event in grafo_experimento.stream(
            estado_inicial,
            config={"configurable": {"thread_id": request.thread_id}},
            stream_mode="values"
        ):
            final_state = event
            print(f"[GRAFO] Evento: {final_state}")
        
        logger.info(f"[API] Retornando estado para revisão - thread_id: {request.thread_id}")
        
        # Retornar estado parcial
        return EstadoResponse(
            estado=final_state or estado_inicial,
            status_fluxo="em_revisao",
            thread_id=request.thread_id
        )
        
    except Exception as e:
        logger.error(f"[ERRO] Ao iniciar experimento: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao iniciar experimento: {str(e)}"
        )


@app.post("/aprovar_experimento", response_model=EstadoResponse)
async def aprovar_experimento(request: AprovarExperimentoRequest):
    """
    Endpoint para aprovar ou rejeitar um experimento.
    
    Fluxo:
    1. Se aprovado: marca aprovado_pelo_professor = True e finaliza
    2. Se rejeitado: salva feedback e volta para agente_metodologico
    
    Args:
        request: AprovarExperimentoRequest com thread_id, aprovado e feedback
        
    Returns:
        EstadoResponse com estado atualizado
    """
    try:
        logger.info(f"[API] POST /aprovar_experimento - thread_id: {request.thread_id}")
        print(f"[BACKEND] Aprovação/Rejeição - thread_id: {request.thread_id}")
        
        # Recuperar estado anterior usando thread_id
        logger.info(f"[GRAFO] Recuperando estado para thread_id: {request.thread_id}")
        
        # Simular recuperação do estado (em produção, usar checkpointer)
        # Aqui fazemos stream com o thread_id para recuperar
        estado_recuperado = None
        
        # Tentar recuperar do checkpointer
        try:
            config = {"configurable": {"thread_id": request.thread_id}}
            values = grafo_experimento.get_state(config)
            if values.values:
                estado_recuperado = values.values
        except:
            pass
        
        if not estado_recuperado:
            logger.error(f"[ERRO] Não foi possível recuperar estado para thread_id: {request.thread_id}")
            raise HTTPException(
                status_code=404, 
                detail=f"Sessão não encontrada: {request.thread_id}"
            )
        
        # Atualizar estado com aprovação/rejeição
        estado_recuperado["aprovado_pelo_professor"] = request.aprovado
        
        if not request.aprovado:
            estado_recuperado["feedback_orientador"] = request.feedback
            status_fluxo = "em_correcao"
            logger.info(f"[REVISAO] Experimento rejeitado - feedback: {request.feedback}")
        else:
            status_fluxo = "finalizado"
            logger.info(f"[REVISAO] Experimento aprovado")
        
        # Continuar execução do grafo com o estado atualizado
        config = {"configurable": {"thread_id": request.thread_id}}
        
        final_state = None
        for event in grafo_experimento.stream(
            None,  # None para continuar do estado anterior
            config=config,
            stream_mode="values"
        ):
            final_state = event
        
        logger.info(f"[API] Retornando resultado - thread_id: {request.thread_id}")
        
        return EstadoResponse(
            estado=final_state or estado_recuperado,
            status_fluxo=status_fluxo,
            thread_id=request.thread_id
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"[ERRO] Ao aprovar/rejeitar experimento: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar aprovação: {str(e)}"
        )


@app.get("/experimento/{thread_id}")
async def obter_experimento(thread_id: str):
    """
    Endpoint para obter estado atual de um experimento.
    
    Args:
        thread_id: ID único da sessão do experimento
        
    Returns:
        Estado atual do experimento
    """
    try:
        logger.info(f"[API] GET /experimento/{thread_id}")
        
        config = {"configurable": {"thread_id": thread_id}}
        values = grafo_experimento.get_state(config)
        
        if not values.values:
            raise HTTPException(
                status_code=404,
                detail=f"Sessão não encontrada: {thread_id}"
            )
        
        return EstadoResponse(
            estado=values.values,
            status_fluxo="aguardando_revisao",
            thread_id=thread_id
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"[ERRO] Ao obter experimento: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter experimento: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    
    logger.info("[BACKEND] Iniciando servidor...")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=API_DEBUG
    )
