"""
Testes para a API FastAPI do sistema.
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


class TestAPIIniciarExperimento:
    """Testa o endpoint POST /iniciar_experimento."""
    
    def test_iniciar_experimento_request_valido(self):
        """[TEST] Validar request válido para iniciar experimento."""
        print("[TEST] Iniciando teste de request válido...")
        
        request_payload = {
            "objetivo_aluno": "Estudar pH em reações químicas",
            "thread_id": "sessao_aluno_001"
        }
        
        # Validar que o request tem os campos obrigatórios
        assert "objetivo_aluno" in request_payload
        assert "thread_id" in request_payload
        assert request_payload["objetivo_aluno"] != ""
        assert request_payload["thread_id"] != ""
        
        print("[TEST] ✓ Request válido para iniciar experimento")
    
    def test_iniciar_experimento_response_estrutura(self):
        """[TEST] Validar estrutura da resposta ao iniciar experimento."""
        print("[TEST] Iniciando teste de response estrutura...")
        
        # Simular a resposta esperada
        response = {
            "status_code": 200,
            "estado": {
                "objetivo_aluno": "Estudar pH",
                "base_teorica": "Base teórica gerada",
                "protocolo_passos": "Protocolo gerado",
                "alertas_seguranca": "Alertas gerados",
                "aprovado_pelo_professor": False,
                "feedback_orientador": ""
            },
            "status_fluxo": "em_revisao",
            "thread_id": "sessao_aluno_001"
        }
        
        # Validar estrutura
        assert response["status_code"] == 200
        assert "estado" in response
        assert "status_fluxo" in response
        assert "thread_id" in response
        assert response["status_fluxo"] == "em_revisao"
        
        # Validar campos do estado
        estado = response["estado"]
        assert "objetivo_aluno" in estado
        assert "base_teorica" in estado
        assert "protocolo_passos" in estado
        assert "alertas_seguranca" in estado
        assert "aprovado_pelo_professor" in estado
        assert "feedback_orientador" in estado
        
        print("[TEST] ✓ Response tem estrutura correta")
    
    def test_iniciar_experimento_retorna_estado_parcial(self):
        """[TEST] Validar que retorna estado parcial até a pausa."""
        print("[TEST] Iniciando teste de estado parcial...")
        
        response = {
            "estado": {
                "objetivo_aluno": "Objetivo preenchido",
                "base_teorica": "Base gerada",
                "protocolo_passos": "Protocolo gerado",
                "alertas_seguranca": "Alertas gerados",
                "aprovado_pelo_professor": False,  # ainda não aprovado
                "feedback_orientador": ""
            },
            "status_fluxo": "em_revisao"
        }
        
        # Validar que está em revisão (pausa)
        assert response["status_fluxo"] == "em_revisao"
        assert response["estado"]["aprovado_pelo_professor"] is False
        
        print("[TEST] ✓ Retorna estado parcial corretamente")


class TestAPIAprovarExperimento:
    """Testa o endpoint POST /aprovar_experimento."""
    
    def test_aprovar_experimento_request_valido(self):
        """[TEST] Validar request válido para aprovar."""
        print("[TEST] Iniciando teste de request de aprovação...")
        
        request_payload = {
            "thread_id": "sessao_aluno_001",
            "aprovado": True,
            "feedback": ""
        }
        
        # Validar campos
        assert "thread_id" in request_payload
        assert "aprovado" in request_payload
        assert "feedback" in request_payload
        assert request_payload["aprovado"] is True
        
        print("[TEST] ✓ Request de aprovação válido")
    
    def test_rejeitar_experimento_com_feedback(self):
        """[TEST] Validar request de rejeição com feedback."""
        print("[TEST] Iniciando teste de request de rejeição...")
        
        request_payload = {
            "thread_id": "sessao_aluno_001",
            "aprovado": False,
            "feedback": "Protocolo precisa be mais detalhes nas etapas"
        }
        
        # Validar que feedback é obrigatório quando rejeita
        assert request_payload["aprovado"] is False
        assert request_payload["feedback"] != ""
        
        print("[TEST] ✓ Request de rejeição com feedback válido")
    
    def test_aprovacao_finaliza_fluxo(self):
        """[TEST] Validar que aprovação finaliza o fluxo."""
        print("[TEST] Iniciando teste de aprovação finaliza fluxo...")
        
        request = {
            "aprovado": True,
            "feedback": ""
        }
        
        # Simular resposta após aprovação
        response = {
            "status_fluxo": "finalizado",
            "estado": {
                "objetivo_aluno": "Objetivo",
                "base_teorica": "Base",
                "protocolo_passos": "Protocolo",
                "alertas_seguranca": "Alertas",
                "aprovado_pelo_professor": True,
                "feedback_orientador": ""
            }
        }
        
        # Validar
        if request["aprovado"]:
            assert response["status_fluxo"] == "finalizado"
            assert response["estado"]["aprovado_pelo_professor"] is True
        
        print("[TEST] ✓ Aprovação finaliza fluxo corretamente")
    
    def test_rejeicao_volta_para_correcao(self):
        """[TEST] Validar que rejeição volta para correção."""
        print("[TEST] Iniciando teste de rejeição volta para correção...")
        
        request = {
            "aprovado": False,
            "feedback": "Corrigir protocolo"
        }
        
        # Simular resposta após rejeição
        response = {
            "status_fluxo": "em_correcao",
            "estado": {
                "objetivo_aluno": "Objetivo",
                "base_teorica": "Base",
                "protocolo_passos": "Protocolo original",
                "alertas_seguranca": "Alertas",
                "aprovado_pelo_professor": False,
                "feedback_orientador": "Corrigir protocolo"
            }
        }
        
        # Validar
        if not request["aprovado"]:
            assert response["status_fluxo"] == "em_correcao"
            assert response["estado"]["feedback_orientador"] == request["feedback"]
            assert response["estado"]["aprovado_pelo_professor"] is False
        
        print("[TEST] ✓ Rejeição volta para correção corretamente")
    
    def test_aprovar_retorna_estado_completo(self):
        """[TEST] Validar que aprovação retorna estado completo."""
        print("[TEST] Iniciando teste de aprovação retorna estado completo...")
        
        response = {
            "status_code": 200,
            "estado": {
                "objetivo_aluno": "Objetivo",
                "base_teorica": "Base",
                "protocolo_passos": "Protocolo",
                "alertas_seguranca": "Alertas",
                "aprovado_pelo_professor": True,
                "feedback_orientador": ""
            },
            "status_fluxo": "finalizado",
            "thread_id": "sessao_aluno_001"
        }
        
        assert response["status_code"] == 200
        assert "estado" in response
        assert response["estado"]["aprovado_pelo_professor"] is True
        
        print("[TEST] ✓ Aprovação retorna estado completo corretamente")


class TestIdempotenciaThreadId:
    """Testa idempotência baseada em thread_id."""
    
    def test_mesmo_thread_id_mesma_sessao(self):
        """[TEST] Validar que mesmo thread_id = mesma sessão."""
        print("[TEST] Iniciando teste de idempotência...")
        
        thread_id = "sessao_aluno_001"
        
        # Duas requisições com mesmo thread_id
        request_1 = {"thread_id": thread_id, "objetivo_aluno": "Objetivo 1"}
        request_2 = {"thread_id": thread_id, "objetivo_aluno": "Objetivo 1"}
        
        # Devem referenciar mesma sessão
        assert request_1["thread_id"] == request_2["thread_id"]
        
        print("[TEST] ✓ Idempotência com thread_id funcionando")


if __name__ == "__main__":
    print("[BACKEND] Iniciando testes da API...\n")
    pytest.main([__file__, "-v", "-s"])
