/**
 * App.jsx - Componente principal da aplicação React.
 * Interface para planejamento de experimentos acadêmicos.
 */

import React, { useState, useEffect } from "react";
import {
  iniciarExperimento,
  aprovarExperimento,
  rejeitarExperimento,
  healthCheck,
} from "./services/api";
import "./App.css";

const App = () => {
  // Estado do componente
  const [objetivo, setObjetivo] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [resultado, setResultado] = useState(null);
  const [threadId, setThreadId] = useState(null);
  const [feedback, setFeedback] = useState("");
  const [backendOnline, setBackendOnline] = useState(false);

  // Verificar se backend está online ao carregar
  useEffect(() => {
    verificarBackend();
  }, []);

  const verificarBackend = async () => {
    try {
      await healthCheck();
      setBackendOnline(true);
      console.log("[FRONTEND] Backend está online");
    } catch (err) {
      setBackendOnline(false);
      console.log("[FRONTEND] Backend indisponível");
    }
  };

  // Handler para iniciar experimento
  const handleIniciarExperimento = async (e) => {
    e.preventDefault();

    if (!objetivo.trim()) {
      setError("Por favor, digite um objetivo para o experimento");
      return;
    }

    setLoading(true);
    setError(null);
    setResultado(null);

    try {
      console.log("[FRONTEND] Iniciando experimento:", objetivo);

      const data = await iniciarExperimento(objetivo);

      console.log("[FRONTEND] Experimento iniciado com sucesso");
      console.log("[FRONTEND] Thread ID:", data.thread_id);

      setResultado(data);
      setThreadId(data.thread_id);
      setFeedback("");
    } catch (err) {
      console.error("[FRONTEND] Erro:", err);
      setError(`Erro ao iniciar experimento: ${err.message}`);
      setResultado(null);
    } finally {
      setLoading(false);
    }
  };

  // Handler para aprovar experimento
  const handleAprovar = async () => {
    if (!threadId) {
      setError("Thread ID não encontrado");
      return;
    }

    setLoading(true);
    setError(null);

    try {
      console.log("[FRONTEND] Aprovando experimento:", threadId);

      const data = await aprovarExperimento(threadId);

      console.log("[FRONTEND] Experimento aprovado");

      setResultado(data);
      setObjetivo("");
      setFeedback("");
    } catch (err) {
      console.error("[FRONTEND] Erro:", err);
      setError(`Erro ao aprovar experimento: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  // Handler para rejeitar experimento
  const handleRejeitar = async () => {
    if (!threadId) {
      setError("Thread ID não encontrado");
      return;
    }

    if (!feedback.trim()) {
      setError("Por favor, digite o feedback antes de rejeitar");
      return;
    }

    setLoading(true);
    setError(null);

    try {
      console.log("[FRONTEND] Rejeitando experimento com feedback");

      const data = await rejeitarExperimento(threadId, feedback);

      console.log("[FRONTEND] Experimento rejeitado e enviado para correção");

      setResultado(data);
      setFeedback("");
    } catch (err) {
      console.error("[FRONTEND] Erro:", err);
      setError(`Erro ao rejeitar experimento: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  // Handler para novo experimento
  const handleNovoExperimento = () => {
    setObjetivo("");
    setResultado(null);
    setThreadId(null);
    setFeedback("");
    setError(null);
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>🔬 Planejador de Experimentos de Pesquisa Acadêmica</h1>
        <p>Sistema inteligente de planejamento com revisão humana</p>
        <div className={`status-backend ${backendOnline ? "online" : "offline"}`}>
          {backendOnline ? "✓ Backend Online" : "✗ Backend Offline"}
        </div>
      </header>

      <main className="app-main">
        {!resultado ? (
          // Formulário para iniciar experimento
          <section className="form-section">
            <h2>Propor Novo Experimento</h2>

            <form onSubmit={handleIniciarExperimento}>
              <div className="form-group">
                <label htmlFor="objetivo">Objetivo do Experimento:</label>
                <textarea
                  id="objetivo"
                  value={objetivo}
                  onChange={(e) => setObjetivo(e.target.value)}
                  placeholder="Ex: Estudar o efeito do pH em reações químicas com ácidos e bases"
                  rows="4"
                  disabled={loading}
                />
              </div>

              {error && <div className="error-message">❌ {error}</div>}

              <button
                type="submit"
                disabled={loading || !backendOnline}
                className="btn-primary"
              >
                {loading ? "⏳ Processando..." : "🚀 Iniciar Experimento"}
              </button>
            </form>
          </section>
        ) : (
          // Resultado e revisão
          <section className="result-section">
            <h2>Resultado da Análise</h2>

            <div className="status-badge">
              Status: <strong>{resultado.status_fluxo}</strong>
            </div>

            <div className="state-display">
              <div className="state-item">
                <h3>📋 Objetivo do Aluno</h3>
                <p>{resultado.estado.objetivo_aluno}</p>
              </div>

              <div className="state-item">
                <h3>📚 Base Teórica</h3>
                <p>{resultado.estado.base_teorica}</p>
              </div>

              <div className="state-item">
                <h3>🔬 Protocolo Experimental</h3>
                <pre>{resultado.estado.protocolo_passos}</pre>
              </div>

              <div className="state-item">
                <h3>⚠️ Alertas de Segurança</h3>
                <p>{resultado.estado.alertas_seguranca}</p>
              </div>

              {resultado.estado.feedback_orientador && (
                <div className="state-item feedback">
                  <h3>💬 Feedback anterior</h3>
                  <p>{resultado.estado.feedback_orientador}</p>
                </div>
              )}
            </div>

            {resultado.status_fluxo === "em_revisao" ||
            resultado.status_fluxo === "em_correcao" ? (
              // Botões de revisão
              <div className="review-actions">
                <h3>Ação do Orientador Acadêmico:</h3>

                <div className="review-buttons">
                  <button
                    onClick={handleAprovar}
                    disabled={loading}
                    className="btn-approve"
                  >
                    ✅ {loading ? "Processando..." : "Aprovar Experimento"}
                  </button>
                </div>

                <div className="feedback-form">
                  <label htmlFor="feedback">
                    Para rejeitar, digite o motivo:
                  </label>
                  <textarea
                    id="feedback"
                    value={feedback}
                    onChange={(e) => setFeedback(e.target.value)}
                    placeholder="Ex: O protocolo precisa especificar melhor as quantidades de reagentes e o tempo de reação"
                    rows="3"
                    disabled={loading}
                  />
                  <button
                    onClick={handleRejeitar}
                    disabled={loading || !feedback.trim()}
                    className="btn-reject"
                  >
                    ❌ {loading ? "Processando..." : "Rejeitar e Solicitar Correção"}
                  </button>
                </div>

                {error && <div className="error-message">❌ {error}</div>}
              </div>
            ) : (
              // Experimento finalizado
              <div className="finalizado">
                <h3>✓ Experimento Finalizado com Sucesso!</h3>
                <p>O protocolo experimental foi aprovado e está pronto para execução.</p>
              </div>
            )}

            <button
              onClick={handleNovoExperimento}
              className="btn-secondary"
              disabled={loading}
            >
              ➕ Novo Experimento
            </button>
          </section>
        )}
      </main>

      <footer className="app-footer">
        <p>
          Sistema de Planejamento de Experimentos v1.0 | Utilizando IA e
          Revisão Humana
        </p>
      </footer>
    </div>
  );
};

export default App;
