/**
 * Componente Header.
 * Barra de navegación principal con branding ODS 13 y control de densidad.
 */

import { DENSITY_OPTIONS } from '../App';
import './Header.css';

export default function Header({ pointDensity, onDensityChange, pointsLoading }) {
  return (
    <header className="header" id="app-header">
      <div className="header-content">
        {/* Logo y título */}
        <div className="header-brand">
          <div className="header-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <circle cx="12" cy="12" r="10"/>
              <path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/>
              <path d="M2 12h20"/>
            </svg>
          </div>
          <div className="header-titles">
            <h1 className="header-title">
              SOC <span className="text-gradient">Predictor</span>
            </h1>
            <p className="header-subtitle">
              Predicción de Carbono Orgánico del Suelo · Latinoamérica
            </p>
          </div>
        </div>

        {/* Control de densidad de puntos */}
        <div className="density-control">
          <label className="density-label" htmlFor="density-select">
            {pointsLoading ? 'Cargando...' : 'Densidad de puntos'}
          </label>
          <select
            id="density-select"
            className="density-select"
            value={pointDensity}
            onChange={(e) => onDensityChange(parseFloat(e.target.value))}
            disabled={pointsLoading}
          >
            {DENSITY_OPTIONS.map((option) => (
              <option key={option.value} value={option.value}>
                {option.label}
              </option>
            ))}
          </select>
        </div>

        {/* Badge ODS 13 */}
        <div className="header-ods-badge">
          <div className="ods-number">13</div>
          <div className="ods-text">
            <span className="ods-label">ODS</span>
            <span className="ods-name">Acción por el clima</span>
          </div>
        </div>
      </div>
    </header>
  );
}
