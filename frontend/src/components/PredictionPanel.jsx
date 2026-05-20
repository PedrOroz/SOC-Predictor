/**
 * Componente PredictionPanel.
 * Panel lateral que muestra:
 * - Coordenadas seleccionadas
 * - Resultado de la predicción de SOC
 * - Nivel interpretado con badge de color
 * - Error estimado
 * - Estado de carga
 * - Estado vacío
 */

import './PredictionPanel.css';

/**
 * Icono SVG para cada nivel de SOC.
 */
function SOCLevelIcon({ level }) {
  const iconMap = {
    bajo: (
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
        <path d="M12 8v4m0 4h.01M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0z"/>
      </svg>
    ),
    medio: (
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
        <path d="M12 9v2m0 4h.01M5.07 19H19a2 2 0 0 0 1.75-2.97L13.73 4a2 2 0 0 0-3.46 0L3.34 16.03A2 2 0 0 0 5.07 19z"/>
      </svg>
    ),
    alto: (
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
        <path d="M9 12l2 2 4-4m6 2a9 9 0 1 1-18 0 9 9 0 0 1 18 0z"/>
      </svg>
    ),
  };
  return iconMap[level] || null;
}

export default function PredictionPanel({
  selectedPosition,
  result,
  loading,
  error,
  onClear,
}) {
  return (
    <div className="prediction-panel glass-card" id="prediction-panel">
      <div className="panel-header">
        <h2 className="panel-title">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M9 19v-6a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2zm0 0V9a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v10m-6 0a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2m0 0V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2z"/>
          </svg>
          Resultado de Predicción
        </h2>
        {selectedPosition && (
          <button className="btn btn-secondary btn-sm" onClick={onClear} id="clear-btn">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M18 6L6 18M6 6l12 12"/>
            </svg>
            Limpiar
          </button>
        )}
      </div>

      {/* Estado vacío */}
      {!selectedPosition && !loading && (
        <div className="panel-empty animate-fade-in">
          <div className="empty-icon">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
              <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
              <circle cx="12" cy="10" r="3"/>
            </svg>
          </div>
          <p className="empty-title">Selecciona una ubicación</p>
          <p className="empty-desc">
            Haz clic en cualquier punto del mapa de Latinoamérica para 
            obtener una predicción del Carbono Orgánico del Suelo.
          </p>
        </div>
      )}

      {/* Estado de carga */}
      {loading && (
        <div className="panel-loading animate-fade-in">
          <div className="spinner"></div>
          <p>Analizando ubicación...</p>
          <p className="loading-sub">Enriqueciendo datos y ejecutando modelo ML</p>
        </div>
      )}

      {/* Error */}
      {error && !loading && (
        <div className="panel-error animate-fade-in-up">
          <div className="error-icon">⚠️</div>
          <p className="error-title">Error en la predicción</p>
          <p className="error-desc">{error}</p>
        </div>
      )}

      {/* Resultado */}
      {result && !loading && !error && (
        <div className="panel-result animate-fade-in-up">
          {/* Coordenadas */}
          <div className="result-section">
            <h3 className="section-label">Ubicación</h3>
            <div className="coord-grid">
              <div className="coord-item">
                <span className="coord-label">Latitud</span>
                <span className="coord-value">{result.latitud?.toFixed(4)}°</span>
              </div>
              <div className="coord-item">
                <span className="coord-label">Longitud</span>
                <span className="coord-value">{result.longitud?.toFixed(4)}°</span>
              </div>
            </div>
          </div>

          {/* SOC Estimado — métrica principal */}
          <div className="result-main">
            <div className="soc-value-container">
              <span className="soc-label">Carbono Orgánico del Suelo</span>
              <div className="soc-value-row">
                <span className={`soc-value soc-value-${result.nivel_soc}`}>
                  {result.soc_estimado?.toFixed(2)}
                </span>
                <span className="soc-unit">g/kg</span>
              </div>
            </div>
            <div className={`badge badge-${result.nivel_soc}`}>
              <SOCLevelIcon level={result.nivel_soc} />
              {result.nivel_soc?.toUpperCase()}
            </div>
          </div>

          {/* Detalles */}
          <div className="result-details">
            <div className="detail-row">
              <span className="detail-label">Densidad aparente</span>
              <span className="detail-value">{result.bulk_density?.toFixed(3)} g/cm³</span>
            </div>
            <div className="detail-row">
              <span className="detail-label">Error estimado</span>
              <span className="detail-value">±{result.error_estimado?.toFixed(2)}</span>
            </div>
          </div>

          {/* Mensaje */}
          {result.mensaje && (
            <div className="result-message">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <circle cx="12" cy="12" r="10"/>
                <path d="M12 16v-4m0-4h.01"/>
              </svg>
              <p>{result.mensaje}</p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
