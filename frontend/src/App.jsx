/**
 * App.jsx — Componente principal de la aplicación.
 * 
 * Layout responsive con mapa interactivo, panel de predicción
 * y panel de información del proyecto.
 */

import { useState, useCallback } from 'react';
import Header from './components/Header';
import MapView from './components/MapView';
import PredictionPanel from './components/PredictionPanel';
import ProjectInfo from './components/ProjectInfo';
import { usePrediction } from './hooks/usePrediction';
import { useDatasetPoints } from './hooks/useDatasetPoints';
import './App.css';

// Opciones de densidad de puntos en el mapa
export const DENSITY_OPTIONS = [
  { label: 'Muy ligero (5%)', value: 0.05 },
  { label: 'Ligero (15%)', value: 0.15 },
  { label: 'Normal (30%)', value: 0.30 },
  { label: 'Completo (60%)', value: 0.60 },
];

export default function App() {
  // Posición seleccionada en el mapa
  const [selectedPosition, setSelectedPosition] = useState(null);

  // Densidad de puntos en el mapa
  const [pointDensity, setPointDensity] = useState(0.15);

  // Hook de predicción (estado, loading, error, acciones)
  const { result, loading, error, predict, clear } = usePrediction();

  // Hook de puntos del dataset (puede variar la densidad)
  const { points: datasetPoints, loading: pointsLoading } = useDatasetPoints(pointDensity);

  /**
   * Maneja el clic en el mapa.
   * Actualiza la posición seleccionada y dispara la predicción.
   */
  const handleMapClick = useCallback((lat, lon) => {
    setSelectedPosition({ lat, lon });
    predict(lat, lon);
  }, [predict]);

  /**
   * Limpia la selección y el resultado.
   */
  const handleClear = useCallback(() => {
    setSelectedPosition(null);
    clear();
  }, [clear]);

  return (
    <div className="app" id="app-root">
      <Header
        pointDensity={pointDensity}
        onDensityChange={setPointDensity}
        pointsLoading={pointsLoading}
      />

      <main className="main-content">
        {/* Glow de fondo decorativo */}
        <div className="bg-glow" aria-hidden="true"></div>

        <div className="content-grid">
          {/* Columna izquierda — Mapa */}
          <div className="map-column animate-fade-in-up">
            <MapView
              selectedPosition={selectedPosition}
              onMapClick={handleMapClick}
              datasetPoints={datasetPoints}
              predictionResult={result}
            />
          </div>

          {/* Columna derecha — Paneles */}
          <aside className="side-column">
            <div className="animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
              <PredictionPanel
                selectedPosition={selectedPosition}
                result={result}
                loading={loading}
                error={error}
                onClear={handleClear}
              />
            </div>

            <div className="animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
              <ProjectInfo />
            </div>
          </aside>
        </div>
      </main>

      {/* Footer */}
      <footer className="app-footer">
        <p>
          Proyecto académico · ODS 13 — Acción por el Clima ·
          Datos: <a href="https://www.isric.org/explore/wosis" target="_blank" rel="noopener noreferrer">WoSIS/ISRIC</a>
        </p>
      </footer>
    </div>
  );
}
