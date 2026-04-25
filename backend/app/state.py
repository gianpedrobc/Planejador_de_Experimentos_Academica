"""
state.py - Define o estado (TypedDict) do sistema.
Implementação mínima para passar nos testes.
"""

from typing_extensions import TypedDict


class ExperimentoState(TypedDict):
    """
    Estado do experimento de pesquisa acadêmica.
    
    Campos:
    - objetivo_aluno: Objetivo do experimento proposto pelo aluno
    - base_teorica: Base teórica gerada pela IA
    - protocolo_passos: Passos do protocolo experimental
    - alertas_seguranca: Alertas de segurança identificados
    - aprovado_pelo_professor: Flag indicando aprovação do professor
    - feedback_orientador: Feedback do professor para correções
    """
    objetivo_aluno: str
    base_teorica: str
    protocolo_passos: str
    alertas_seguranca: str
    aprovado_pelo_professor: bool
    feedback_orientador: str


def criar_estado_inicial() -> ExperimentoState:
    """
    Cria um estado inicial vazio do experimento.
    
    Returns:
        ExperimentoState: Estado vazio pronto para ser preenchido
    """
    return {
        "objetivo_aluno": "",
        "base_teorica": "",
        "protocolo_passos": "",
        "alertas_seguranca": "",
        "aprovado_pelo_professor": False,
        "feedback_orientador": ""
    }


def validar_estado(estado: ExperimentoState) -> bool:
    """
    Valida se o estado possui campos obrigatórios preenchidos.
    
    Args:
        estado: State do experimento a validar
        
    Returns:
        bool: True se válido, False caso contrário
    """
    return (
        len(estado["objetivo_aluno"]) > 0 and
        len(estado["base_teorica"]) > 0 and
        len(estado["protocolo_passos"]) > 0 and
        len(estado["alertas_seguranca"]) > 0
    )
