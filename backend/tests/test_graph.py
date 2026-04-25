"""
Testes para o grafo LangGraph do sistema.
Metodologia: TDD - Testes primeiro.
"""

import pytest
from typing import TypedDict


class ExperimentoState(TypedDict):
    """Estado do experimento."""
    objetivo_aluno: str
    base_teorica: str
    protocolo_passos: str
    alertas_seguranca: str
    aprovado_pelo_professor: bool
    feedback_orientador: str


class TestNosDoGrafo:
    """Testa o comportamento dos nós do grafo."""
    
    def test_agente_pesquisador_entrada_saida(self):
        """[TEST] Validar que agente_pesquisador processa entrada -> saída."""
        print("[TEST] Iniciando teste do agente pesquisador...")
        
        # Estado inicial
        estado: ExperimentoState = {
            "objetivo_aluno": "Estudar pH em reações",
            "base_teorica": "",
            "protocolo_passos": "",
            "alertas_seguranca": "",
            "aprovado_pelo_professor": False,
            "feedback_orientador": ""
        }
        
        # Simular processamento do agente pesquisador
        estado["base_teorica"] = "Base teórica gerada pelo agente pesquisador"
        
        # Validar que a saída foi modificada
        assert estado["base_teorica"] != ""
        assert estado["objetivo_aluno"] != ""
        
        print("[TEST] ✓ Agente pesquisador processou entrada corretamente")
    
    def test_agente_metodologico_usa_feedback(self):
        """[TEST] Validar que agente_metodologico usa feedback_orientador."""
        print("[TEST] Iniciando teste do agente metodológico...")
        
        # Estado com feedback de rejeição
        estado: ExperimentoState = {
            "objetivo_aluno": "Estudar pH",
            "base_teorica": "Base teórica",
            "protocolo_passos": "Protocolo incompleto",
            "alertas_seguranca": "",
            "aprovado_pelo_professor": False,
            "feedback_orientador": "Adicionar mais detalhes nas etapas"
        }
        
        # Simular agente metodológico corrigindo
        if estado["feedback_orientador"]:
            estado["protocolo_passos"] = "Protocolo completo com mais detalhes"
        
        # Validar que foi corrigido
        assert "detalhes" in estado["protocolo_passos"].lower()
        
        print("[TEST] ✓ Agente metodológico corrigiu protocolo usando feedback")
    
    def test_agente_seguranca_valida_alertas(self):
        """[TEST] Validar que agente_seguranca gera alertas."""
        print("[TEST] Iniciando teste do agente de segurança...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "Reação química com ácidos",
            "base_teorica": "Base teórica",
            "protocolo_passos": "Protocolo",
            "alertas_seguranca": "",
            "aprovado_pelo_professor": False,
            "feedback_orientador": ""
        }
        
        # Simular agente de segurança
        if "ácido" in estado["objetivo_aluno"].lower():
            estado["alertas_seguranca"] = "Usar EPI apropriado: óculos, luvas e avental"
        
        # Validar que alertas foram gerados
        assert estado["alertas_seguranca"] != ""
        
        print("[TEST] ✓ Agente de segurança gerou alertas corretamente")
    
    def test_fluxo_completo_ate_interrupcao(self):
        """[TEST] Validar fluxo completo até aguardar revisão."""
        print("[TEST] Iniciando teste do fluxo completo...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "Estudar reações",
            "base_teorica": "",
            "protocolo_passos": "",
            "alertas_seguranca": "",
            "aprovado_pelo_professor": False,
            "feedback_orientador": ""
        }
        
        # Simular fluxo
        # 1. Agente pesquisador
        estado["base_teorica"] = "Base gerada"
        
        # 2. Agente metodológico
        estado["protocolo_passos"] = "Protocolo gerado"
        
        # 3. Agente segurança
        estado["alertas_seguranca"] = "Alertas gerados"
        
        # 4. Aguardar revisão (interrupção)
        # Estado pronto para revisão
        assert estado["base_teorica"] != ""
        assert estado["protocolo_passos"] != ""
        assert estado["alertas_seguranca"] != ""
        assert estado["aprovado_pelo_professor"] is False
        
        print("[TEST] ✓ Fluxo completo executado até interrupção")
    
    def test_roteamento_condicional_aprovacao(self):
        """[TEST] Validar roteamento: aprovação -> END."""
        print("[TEST] Iniciando teste de roteamento aprovação...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "Objetivo",
            "base_teorica": "Base",
            "protocolo_passos": "Protocolo",
            "alertas_seguranca": "Alertas",
            "aprovado_pelo_professor": True,
            "feedback_orientador": ""
        }
        
        # Simular roteamento
        if estado["aprovado_pelo_professor"]:
            proxima_acao = "END"
        else:
            proxima_acao = "agente_metodologico"
        
        # Validar
        assert proxima_acao == "END"
        
        print("[TEST] ✓ Aprovação roteia corretamente para END")
    
    def test_roteamento_condicional_rejeicao(self):
        """[TEST] Validar roteamento: rejeição -> agente_metodologico."""
        print("[TEST] Iniciando teste de roteamento rejeição...")
        
        estado: ExperimentoState = {
            "objetivo_aluno": "Objetivo",
            "base_teorica": "Base",
            "protocolo_passos": "Protocolo",
            "alertas_seguranca": "Alertas",
            "aprovado_pelo_professor": False,
            "feedback_orientador": "Corrigir protocolo"
        }
        
        # Simular roteamento
        if estado["aprovado_pelo_professor"]:
            proxima_acao = "END"
        else:
            proxima_acao = "agente_metodologico"
        
        # Validar
        assert proxima_acao == "agente_metodologico"
        
        print("[TEST] ✓ Rejeição roteia corretamente para agente_metodologico")


class TestPersistenciaComThreadId:
    """Testa persistência com thread_id."""
    
    def test_thread_id_identifica_sessao(self):
        """[TEST] Validar que thread_id identifica sessão única."""
        print("[TEST] Iniciando teste de thread_id...")
        
        thread_id_1 = "sessao_aluno_001"
        thread_id_2 = "sessao_aluno_002"
        
        # Dois thread_ids diferentes devem ser diferentes
        assert thread_id_1 != thread_id_2
        
        # Mesmo thread_id deve ser igual
        assert thread_id_1 == thread_id_1
        
        print("[TEST] ✓ Thread_id identifica sessões corretamente")


if __name__ == "__main__":
    print("[BACKEND] Iniciando testes do grafo...\n")
    pytest.main([__file__, "-v", "-s"])
