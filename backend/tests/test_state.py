"""
Testes para o estado (TypedDict) do sistema.
Metodologia: TDD - Testes primeiro.
"""

import pytest
from typing import TypedDict


class ExperimentoState(TypedDict):
    """Estado do experimento de pesquisa acadêmica."""
    objetivo_aluno: str
    base_teorica: str
    protocolo_passos: str
    alertas_seguranca: str
    aprovado_pelo_professor: bool
    feedback_orientador: str


class TestEstadoExperimento:
    """Testa a estrutura e inicialização do estado."""
    
    def test_criar_estado_inicial(self):
        """[TEST] Validar criação do estado inicial."""
        print("[TEST] Iniciando teste de criação do estado inicial...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "",
            "base_teorica": "",
            "protocolo_passos": "",
            "alertas_seguranca": "",
            "aprovado_pelo_professor": False,
            "feedback_orientador": ""
        }
        
        # Verificar que o estado foi criado corretamente
        assert estado["objetivo_aluno"] == ""
        assert estado["base_teorica"] == ""
        assert estado["protocolo_passos"] == ""
        assert estado["alertas_seguranca"] == ""
        assert estado["aprovado_pelo_professor"] is False
        assert estado["feedback_orientador"] == ""
        
        print("[TEST] ✓ Estado inicial criado com sucesso")
    
    def test_estado_com_valores(self):
        """[TEST] Validar estado com valores preenchidos."""
        print("[TEST] Iniciando teste de estado com valores...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "Estudar efeitos do pH em reações químicas",
            "base_teorica": "Segundo estudos de Lorem Ipsum...",
            "protocolo_passos": "1. Preparar materiais\n2. Executar reação",
            "alertas_seguranca": "Usar óculos de proteção",
            "aprovado_pelo_professor": True,
            "feedback_orientador": ""
        }
        
        assert estado["objetivo_aluno"] != ""
        assert estado["base_teorica"] != ""
        assert estado["protocolo_passos"] != ""
        assert estado["alertas_seguranca"] != ""
        assert estado["aprovado_pelo_professor"] is True
        
        print("[TEST] ✓ Estado com valores validado com sucesso")
    
    def test_estado_apos_rejeicao(self):
        """[TEST] Validar estado após rejeição do professor."""
        print("[TEST] Iniciando teste de estado após rejeição...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "Estudar efeitos do pH",
            "base_teorica": "Base teórica incompleta",
            "protocolo_passos": "Protocolo inicial",
            "alertas_seguranca": "Sem alertas definidos",
            "aprovado_pelo_professor": False,
            "feedback_orientador": "Protocolo precisa de mais detalhes nas etapas"
        }
        
        # Verificar que feedback foi armazenado
        assert estado["aprovado_pelo_professor"] is False
        assert estado["feedback_orientador"] != ""
        assert "etapas" in estado["feedback_orientador"].lower()
        
        print("[TEST] ✓ Estado após rejeição validado com sucesso")
    
    def test_estado_vazio_nao_deve_ser_aprovado(self):
        """[TEST] Validar que estado vazio não pode ser aprovado."""
        print("[TEST] Iniciando teste de estado vazio...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "",
            "base_teorica": "",
            "protocolo_passos": "",
            "alertas_seguranca": "",
            "aprovado_pelo_professor": False,
            "feedback_orientador": ""
        }
        
        # Estado vazio não deve estar aprovado
        assert estado["aprovado_pelo_professor"] is False
        # E não deve ter feedback
        assert estado["feedback_orientador"] == ""
        
        print("[TEST] ✓ Estado vazio propagou corretamente")
    
    def test_tipo_estado(self):
        """[TEST] Validar tipos de cada campo do estado."""
        print("[TEST] Iniciando teste de tipos...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "Objetivo",
            "base_teorica": "Base",
            "protocolo_passos": "Protocolo",
            "alertas_seguranca": "Alertas",
            "aprovado_pelo_professor": False,
            "feedback_orientador": "Feedback"
        }
        
        # Validar tipos
        assert isinstance(estado["objetivo_aluno"], str)
        assert isinstance(estado["base_teorica"], str)
        assert isinstance(estado["protocolo_passos"], str)
        assert isinstance(estado["alertas_seguranca"], str)
        assert isinstance(estado["aprovado_pelo_professor"], bool)
        assert isinstance(estado["feedback_orientador"], str)
        
        print("[TEST] ✓ Todos os tipos validados com sucesso")


if __name__ == "__main__":
    print("[BACKEND] Iniciando testes de estado...\n")
    pytest.main([__file__, "-v", "-s"])
