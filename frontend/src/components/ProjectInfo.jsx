/**
 * Componente ProjectInfo.
 * Tarjeta informativa sobre el proyecto y su relación con ODS 13.
 */

import './ProjectInfo.css';

export default function ProjectInfo() {
  return (
    <div className="project-info glass-card" id="project-info">
      {/* Sección ODS 13 */}
      <div className="info-section">
        <div className="info-header">
          <div className="info-icon info-icon-climate">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>
              <circle cx="12" cy="12" r="4"/>
            </svg>
          </div>
          <h3 className="info-title">Acción por el Clima</h3>
        </div>
        <p className="info-text">
          Este proyecto se alinea con el <strong>Objetivo de Desarrollo Sostenible 13</strong> de 
          la ONU, que busca adoptar medidas urgentes para combatir el cambio climático y sus efectos.
        </p>
      </div>

      {/* Sección SOC */}
      <div className="info-section">
        <div className="info-header">
          <div className="info-icon info-icon-soil">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M2 22h20M12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.5 1.3 5h17.4c.8-1.5 1.3-3.2 1.3-5 0-5.5-4.5-10-10-10z"/>
            </svg>
          </div>
          <h3 className="info-title">¿Qué es el SOC?</h3>
        </div>
        <p className="info-text">
          El <strong>Carbono Orgánico del Suelo (SOC)</strong> es una medida del carbono 
          almacenado en la materia orgánica del suelo. Es un indicador clave para evaluar 
          la salud del suelo y su capacidad como sumidero de carbono frente al cambio climático.
        </p>
      </div>

      {/* Sección Tecnología */}
      <div className="info-section">
        <div className="info-header">
          <div className="info-icon info-icon-tech">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <rect x="2" y="3" width="20" height="14" rx="2"/>
              <path d="M8 21h8m-4-4v4"/>
            </svg>
          </div>
          <h3 className="info-title">Tecnología</h3>
        </div>
        <div className="tech-stack">
          <span className="tech-chip">React</span>
          <span className="tech-chip">Leaflet</span>
          <span className="tech-chip">Flask</span>
          <span className="tech-chip">XGBoost</span>
          <span className="tech-chip">MySQL</span>
          <span className="tech-chip">KDTree</span>
        </div>
      </div>

      {/* Sección Metodología */}
      <div className="info-section">
        <div className="info-header">
          <div className="info-icon info-icon-method">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M22 12h-4l-3 9L9 3l-3 9H2"/>
            </svg>
          </div>
          <h3 className="info-title">Metodología</h3>
        </div>
        <ol className="method-list">
          <li>Selecciona un punto en el mapa</li>
          <li>El sistema busca el punto más cercano del dataset WoSIS</li>
          <li>Enriquece la consulta con variables geoespaciales</li>
          <li>Ejecuta un modelo XGBoost entrenado</li>
          <li>Devuelve la predicción con nivel interpretado</li>
        </ol>
      </div>

      {/* Footer con datos del dataset */}
      <div className="info-footer">
        <div className="footer-stat">
          <span className="stat-value">11,268</span>
          <span className="stat-label">Puntos de datos</span>
        </div>
        <div className="footer-stat">
          <span className="stat-value">20</span>
          <span className="stat-label">Países</span>
        </div>
        <div className="footer-stat">
          <span className="stat-value">WoSIS</span>
          <span className="stat-label">Fuente</span>
        </div>
      </div>
    </div>
  );
}
