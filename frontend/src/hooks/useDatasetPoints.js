/**
 * Hook personalizado para cargar los puntos del dataset.
 * Se ejecuta al montar y cada vez que cambia la fracción.
 * 
 * @param {number} fraction - Porcentaje del dataset (0.01 a 1.0). Default: 0.15
 */

import { useState, useEffect } from 'react';
import { getPoints } from '../services/api';

export function useDatasetPoints(fraction = 0.15) {
  const [points, setPoints] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let cancelled = false;

    async function fetchPoints() {
      setLoading(true);
      try {
        const data = await getPoints(fraction);
        if (!cancelled) {
          setPoints(data.points || []);
        }
      } catch (err) {
        if (!cancelled) {
          setError(err.message || 'Error al cargar puntos del dataset.');
          console.warn('No se pudieron cargar los puntos del dataset:', err.message);
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    fetchPoints();

    return () => { cancelled = true; };
  }, [fraction]);

  return { points, loading, error };
}
