"""
graph.py - Define o grafo LangGraph com os nós e fluxo.
Implementação do fluxo com LangGraph e persistência com integração Gemini AI.
"""

import os
from typing import Literal
from dotenv import load_dotenv

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.base import BaseCheckpointSaver
from langchain_google_genai import ChatGoogleGenerativeAI

from app.state import ExperimentoState, criar_estado_inicial, validar_estado

# Carregar variáveis de ambiente
load_dotenv()

# Inicializar LLM Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.5,
    timeout=120  # 2 minutos
)

# Inicializar checkpointer SQLite para persistência
DB_PATH = os.getenv("DB_PATH", "./experimentos.db")
try:
    from langgraph_checkpoint_sqlite import SqliteSaver
    checkpointer = SqliteSaver.from_conn_string(DB_PATH)
except Exception as e:
    # Fallback para versão alternativa ou None
    try:
        import sqlite3
        from langgraph_checkpoint_sqlite import SqliteSaver
        conn = sqlite3.connect(DB_PATH)
        checkpointer = SqliteSaver(conn)
    except Exception:
        # Se falhar, usar None (sem persistência)
        print(f"[AVISO] Não foi possível inicializar checkpointer: {e}")
        checkpointer = None


def agente_pesquisador(state: ExperimentoState) -> ExperimentoState:
    """
    Nó 1: Agente Pesquisador
    Gera a base teórica baseada no objetivo do aluno usando Gemini AI.
    
    Args:
        state: Estado atual do experimento
        
    Returns:
        ExperimentoState: Estado atualizado com base teórica
    """
    print(f"[AGENTE PESQUISADOR] Gerando base teórica para: {state['objetivo_aluno']}")
    
    prompt = f"""
    Você é um especialista em metodologia científica.

    Objetivo do aluno:
    {state['objetivo_aluno']}

    Gere uma base teórica COMPLETA, incluindo:
    - Explicação científica detalhada
    - Conceitos envolvidos
    - Reações químicas (se houver)
    - Explicação clara mas técnica
    """
    
    try:
        resposta = llm.invoke(prompt, timeout=120)
        state["base_teorica"] = str(resposta.content)
    except Exception as e:
        print(f"[ERRO AGENTE PESQUISADOR] {e}")
        state["base_teorica"] = f"Erro ao gerar base teórica: {str(e)}"
    
    print(f"[AGENTE PESQUISADOR] Base teórica gerada com sucesso")
    return state


def agente_metodologico(state: ExperimentoState) -> ExperimentoState:
    """
    Nó 2: Agente Metodológico
    Cria o protocolo experimental baseado na base teórica e feedback usando Gemini AI.
    
    Args:
        state: Estado atual do experimento
        
    Returns:
        ExperimentoState: Estado atualizado com protocolo
    """
    print(f"[AGENTE METODOLÓGICO] Criando protocolo para: {state['objetivo_aluno']}")
    
    # Se há feedback, incorporar na correção
    feedback_text = ""
    if state["feedback_orientador"]:
        print(f"[AGENTE METODOLÓGICO] Incorporando feedback: {state['feedback_orientador']}")
        feedback_text = f"\n\nFeedback do professor para correção:\n{state['feedback_orientador']}"
    
    prompt = f"""
    Com base no experimento abaixo:

    Objetivo:
    {state['objetivo_aluno']}

    Base teórica:
    {state['base_teorica']}{feedback_text}

    Gere um protocolo experimental DETALHADO com:

    1. Materiais e equipamentos necessários
    2. Passo a passo detalhado (numerado)
    3. Variáveis (independente, dependente, controle)
    4. Forma de coleta de dados
    5. Possíveis erros experimentais e como evitá-los

    Seja técnico e específico.
    """
    
    try:
        resposta = llm.invoke(prompt, timeout=120)
        state["protocolo_passos"] = str(resposta.content)
    except Exception as e:
        print(f"[ERRO AGENTE METODOLÓGICO] {e}")
        state["protocolo_passos"] = f"Erro ao gerar protocolo: {str(e)}"
    
    print(f"[AGENTE METODOLÓGICO] Protocolo criado com sucesso")
    return state


def agente_seguranca(state: ExperimentoState) -> ExperimentoState:
    """
    Nó 3: Agente de Segurança
    Identifica e documenta alertas de segurança usando Gemini AI.
    
    Args:
        state: Estado atual do experimento
        
    Returns:
        ExperimentoState: Estado atualizado com alertas
    """
    print(f"[AGENTE SEGURANÇA] Avaliando riscos para: {state['objetivo_aluno']}")
    
    prompt = f"""
    Você é um especialista em segurança em laboratórios de pesquisa.
    
    Analise os riscos do experimento abaixo e liste TODOS os alertas de segurança específicos e detalhados:

    Objetivo do experimento:
    {state['objetivo_aluno']}

    Protocolo experimental:
    {state['protocolo_passos']}

    Forneça:
    1. Alertas de segurança específicos
    2. Equipamentos de proteção individual (EPI) necessários
    3. Riscos associados
    4. Procedimentos de emergência
    5. Recomendações de segurança

    Seja específico e detalhado.
    """
    
    try:
        resposta = llm.invoke(prompt, timeout=120)
        state["alertas_seguranca"] = str(resposta.content)
    except Exception as e:
        print(f"[ERRO AGENTE SEGURANÇA] {e}")
        state["alertas_seguranca"] = f"Erro ao analisar segurança: {str(e)}"
    
    print(f"[AGENTE SEGURANÇA] Alertas de segurança identificados")
    return state


def aguardar_revisao(state: ExperimentoState) -> ExperimentoState:
    """
    Nó 4: Aguardar Revisão (Interrupção)
    Pausa o fluxo para que o professor revise o experimento.
    
    Args:
        state: Estado atual do experimento
        
    Returns:
        ExperimentoState: Estado (sem modificações)
    """
    print("[HUMAN-IN-LOOP] Experimento pronto para revisão do professor")
    print("[HUMAN-IN-LOOP] Fluxo interrompido, aguardando aprovação...")
    
    # Este nó apenas marca a pausa
    # O estado será modificado via API externa
    return state


def condicional_aprovacao(state: ExperimentoState) -> Literal["END", "agente_metodologico"]:
    """
    Edge condicional após revisão.
    Se aprovado, vai para END. Se rejeitado, volta para agente_metodologico.
    
    Args:
        state: Estado atual do experimento
        
    Returns:
        Literal: Próximo nó ("END" ou "agente_metodologico")
    """
    if state["aprovado_pelo_professor"]:
        print("[FLUXO] Experimento aprovado! Finalizando...")
        return "END"
    else:
        print("[FLUXO] Experimento rejeitado. Voltando para correção...")
        return "agente_metodologico"


def criar_grafo():
    """
    Cria e compila o grafo LangGraph com persistência.
    
    Returns:
        Grafo compilado com checkpointer
    """
    # Criar grafo
    workflow = StateGraph(ExperimentoState)
    
    # Adicionar nós
    workflow.add_node("agente_pesquisador", agente_pesquisador)
    workflow.add_node("agente_metodologico", agente_metodologico)
    workflow.add_node("agente_seguranca", agente_seguranca)
    workflow.add_node("aguardar_revisao", aguardar_revisao)
    
    # Adicionar edges (fluxo sequencial)
    workflow.add_edge("agente_pesquisador", "agente_metodologico")
    workflow.add_edge("agente_metodologico", "agente_seguranca")
    workflow.add_edge("agente_seguranca", "aguardar_revisao")
    
    # Adicionar edge condicional após revisão
    workflow.add_conditional_edges(
        "aguardar_revisao",
        condicional_aprovacao,
        {
            "END": END,
            "agente_metodologico": "agente_metodologico"
        }
    )
    
    # Definir ponto de entrada
    workflow.set_entry_point("agente_pesquisador")
    
    # Compilar com checkpointer (persistência)
    graph = workflow.compile(
        checkpointer=checkpointer,
        interrupt_before=["aguardar_revisao"]
    )
    
    print("[GRAFO] Grafo compilado com sucesso com checkpointer SQLite")
    print(f"[GRAFO] Banco de dados: {DB_PATH}")
    
    return graph


# Instância global do grafo
grafo_experimento = criar_grafo()
