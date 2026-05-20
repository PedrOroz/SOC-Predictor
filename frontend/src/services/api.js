/**
 * Servicio centralizado de comunicación con la API del backend.
 * Todas las llamadas HTTP pasan por aquí para mantener consistencia.
 *
 * Base URL configurable via VITE_API_URL.
 */

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:5000/api"
/**
 * Wrapper genérico para peticiones fetch con manejo de errores.
 */
async function request(endpoint, options = {}) {
  const url = `${API_BASE}${endpoint}`;

  try {
    const response = await fetch(url, {
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    });

    const data = await response.json();

    if (!response.ok) {
      const errorMsg = data.mensaje || data.error || `Error ${response.status}`;
      throw new Error(errorMsg);
    }

    return data;
  } catch (error) {
    // Re-throw con contexto si es un error de red
    if (error.name === 'TypeError' && error.message.includes('fetch')) {
      throw new Error('No se pudo conectar con el servidor. Verifica que el backend esté corriendo.');
    }
    throw error;
  }
}

/**
 * Obtiene la predicción de SOC para las coordenadas dadas.
 * 
 * @param {number} lat - Latitud (-60 a 35)
 * @param {number} lon - Longitud (-120 a -30)
 * @returns {Promise<Object>} Respuesta con soc_estimado, nivel_soc, etc.
 */
export async function predictSOC(lat, lon) {
  return request(`/predict?lat=${lat}&lon=${lon}`);
}

/**
 * Obtiene puntos del dataset para visualizar en el mapa.
 * 
 * @param {number} fraction - Porcentaje del dataset a devolver (0.01 a 1.0). Default: 0.15
 * @returns {Promise<Object>} { total, points: [...] }
 */
export async function getPoints(fraction = 0.15) {
  return request(`/points?fraction=${fraction}`);
}

/**
 * Obtiene el historial de predicciones realizadas.
 * 
 * @param {number} limit - Máximo de registros (default 50)
 * @returns {Promise<Object>} { total, predictions: [...] }
 */
export async function getPredictions(limit = 50) {
  return request(`/predictions?limit=${limit}`);
}

/**
 * Registra una consulta de uso.
 * 
 * @param {Object} data - { latitud, longitud }
 * @returns {Promise<Object>} Confirmación
 */
export async function logConsulta(data) {
  return request('/consultas', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

/**
 * Verifica que el backend esté funcionando.
 * 
 * @returns {Promise<Object>} { status, services, mensaje }
 */
export async function healthCheck() {
  return request('/health');
}

/**
 * Obtiene estadísticas del sistema.
 * 
 * @returns {Promise<Object>} { total_predictions, total_consultas, countries }
 */
export async function getStats() {
  return request('/stats');
}
