/**
 * api.js - Serviço para comunicação com o backend.
 * Utiliza fetch para fazer requisições HTTP.
 */

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

/**
 * Iniciar um novo experimento
 * @param {string} objetivo_aluno - Objetivo do experimento
 * @returns {Promise<Object>} - Resposta com estado e thread_id
 */
export const iniciarExperimento = async (objetivo_aluno) => {
  console.log("[API] POST /iniciar_experimento");

  try {
    const response = await fetch(`${API_URL}/iniciar_experimento`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        objetivo_aluno: objetivo_aluno,
        thread_id: `sessao_${Date.now()}`, // Gerar thread_id único
      }),
    });

    if (!response.ok) {
      throw new Error(`Erro HTTP: ${response.status}`);
    }

    const data = await response.json();
    console.log("[API] Experimento iniciado com sucesso", data);
    return data;

  } catch (error) {
    console.error("[API] Erro ao iniciar experimento:", error);
    throw error;
  }
};

/**
 * Aprovar um experimento
 * @param {string} thread_id - ID da sessão
 * @returns {Promise<Object>} - Resposta com estado final
 */
export const aprovarExperimento = async (thread_id) => {
  console.log("[API] POST /aprovar_experimento");

  try {
    const response = await fetch(`${API_URL}/aprovar_experimento`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        thread_id: thread_id,
        aprovado: true,
        feedback: "",
      }),
    });

    if (!response.ok) {
      throw new Error(`Erro HTTP: ${response.status}`);
    }

    const data = await response.json();
    console.log("[API] Experimento aprovado com sucesso", data);
    return data;

  } catch (error) {
    console.error("[API] Erro ao aprovar experimento:", error);
    throw error;
  }
};

/**
 * Rejeitar um experimento com feedback
 * @param {string} thread_id - ID da sessão
 * @param {string} feedback - Feedback para correção
 * @returns {Promise<Object>} - Resposta com estado para correção
 */
export const rejeitarExperimento = async (thread_id, feedback) => {
  console.log("[API] POST /aprovar_experimento (rejeição)");

  try {
    const response = await fetch(`${API_URL}/aprovar_experimento`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        thread_id: thread_id,
        aprovado: false,
        feedback: feedback,
      }),
    });

    if (!response.ok) {
      throw new Error(`Erro HTTP: ${response.status}`);
    }

    const data = await response.json();
    console.log("[API] Experimento rejeitado, enviado para correção", data);
    return data;

  } catch (error) {
    console.error("[API] Erro ao rejeitar experimento:", error);
    throw error;
  }
};

/**
 * Obter estado atual de um experimento
 * @param {string} thread_id - ID da sessão
 * @returns {Promise<Object>} - Estado atual do experimento
 */
export const obterExperimento = async (thread_id) => {
  console.log(`[API] GET /experimento/${thread_id}`);

  try {
    const response = await fetch(`${API_URL}/experimento/${thread_id}`);

    if (!response.ok) {
      throw new Error(`Erro HTTP: ${response.status}`);
    }

    const data = await response.json();
    console.log("[API] Estado obtido com sucesso", data);
    return data;

  } catch (error) {
    console.error("[API] Erro ao obter experimento:", error);
    throw error;
  }
};

/**
 * Health check do backend
 * @returns {Promise<Object>} - Status do backend
 */
export const healthCheck = async () => {
  try {
    const response = await fetch(`${API_URL}/health`);
    const data = await response.json();
    return data;
  } catch (error) {
    console.error("[API] Backend indisponível:", error);
    throw error;
  }
};
