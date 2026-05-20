/**
 * Hook personalizado para manejar el estado de predicción de SOC.
 * Encapsula la lógica de carga, error, resultado y limpieza.
 */

import { useState, useCallback } from 'react';
import { predictSOC } from '../services/api';

export function usePrediction() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  /**
   * Solicita una predicción de SOC para las coordenadas dadas.
   * @param {number} lat - Latitud
   * @param {number} lon - Longitud
   */
  const predict = useCallback(async (lat, lon) => {
    setLoading(true);
    setError(null);

    try {
      const data = await predictSOC(lat, lon);
      setResult(data);
    } catch (err) {
      setError(err.message || 'Error al obtener la predicción.');
      setResult(null);
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * Limpia el estado de predicción (resultado, error).
   */
  const clear = useCallback(() => {
    setResult(null);
    setError(null);
  }, []);

  return {
    result,
    loading,
    error,
    predict,
    clear,
  };
}
