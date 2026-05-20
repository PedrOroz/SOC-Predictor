/**
 * Componente MapView.
 * Mapa interactivo de Leaflet centrado en Latinoamérica.
 * 
 * - Click para seleccionar coordenadas
 * - Muestra puntos del dataset como circle markers
 * - Marker en la posición seleccionada
 * - Límites geográficos para Latinoamérica
 */

import { useMemo } from 'react';
import {
  MapContainer,
  TileLayer,
  Marker,
  Popup,
  CircleMarker,
  useMapEvents,
} from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import './MapView.css';

// Fix para el icono de Leaflet en Vite/Webpack
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png';
import markerIcon from 'leaflet/dist/images/marker-icon.png';
import markerShadow from 'leaflet/dist/images/marker-shadow.png';

delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: markerIcon2x,
  iconUrl: markerIcon,
  shadowUrl: markerShadow,
});

// Límites geográficos de Latinoamérica
const LATAM_BOUNDS = [
  [-56, -120],  // SW
  [33, -30],    // NE
];

// Centro del mapa
const MAP_CENTER = [-5, -65];
const MAP_ZOOM = 4;

/**
 * Sub-componente que captura clics en el mapa.
 */
function MapClickHandler({ onMapClick }) {
  useMapEvents({
    click(e) {
      const { lat, lng } = e.latlng;

      // Validar que el clic esté dentro de los límites de Latinoamérica
      if (lat < -56 || lat > 33 || lng < -120 || lng > -30) {
        return; // Ignorar clics fuera del área válida
      }

      onMapClick(lat, lng);
    },
  });
  return null;
}

/**
 * Determina el color del circle marker según el nivel de SOC.
 */
function getSOCColor(soc) {
  if (soc < 10) return '#ef4444';  // Rojo — bajo
  if (soc < 30) return '#f59e0b';  // Amarillo — medio
  return '#10b981';                 // Verde — alto
}

export default function MapView({
  selectedPosition,
  onMapClick,
  datasetPoints = [],
  predictionResult,
}) {
  // Memoizar los circle markers para evitar re-renderizados innecesarios
  const pointMarkers = useMemo(() => {
    return datasetPoints.map((point, idx) => (
      <CircleMarker
        key={`dp-${idx}`}
        center={[point.latitud, point.longitud]}
        radius={3}
        fillColor={getSOCColor(point.soil_organic_carbon)}
        fillOpacity={0.6}
        stroke={false}
      >
        <Popup>
          <div className="popup-content">
            <strong>{point.country}</strong>
            <span>SOC: {point.soil_organic_carbon?.toFixed(2)} g/kg</span>
            <span>BD: {point.bulk_density?.toFixed(2)} g/cm³</span>
          </div>
        </Popup>
      </CircleMarker>
    ));
  }, [datasetPoints]);

  return (
    <div className="map-container" id="map-container">
      <MapContainer
        center={MAP_CENTER}
        zoom={MAP_ZOOM}
        minZoom={3}
        maxZoom={15}
        maxBounds={LATAM_BOUNDS}
        maxBoundsViscosity={1.0}
        className="leaflet-map"
        id="leaflet-map"
      >
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org">OpenStreetMap</a> | <a href="https://carto.com">CARTO</a>'
          url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
        />

        {/* Handler de clics */}
        <MapClickHandler onMapClick={onMapClick} />

        {/* Puntos del dataset */}
        {pointMarkers}

        {/* Marker de selección del usuario */}
        {selectedPosition && (
          <Marker position={[selectedPosition.lat, selectedPosition.lon]}>
            <Popup>
              <div className="popup-content">
                <strong>📍 Punto seleccionado</strong>
                <span>Lat: {selectedPosition.lat.toFixed(4)}</span>
                <span>Lon: {selectedPosition.lon.toFixed(4)}</span>
                {predictionResult && (
                  <>
                    <hr className="popup-divider" />
                    <span>SOC: <strong>{predictionResult.soc_estimado?.toFixed(2)} g/kg</strong></span>
                    <span>Nivel: <strong className={`soc-level-${predictionResult.nivel_soc}`}>
                      {predictionResult.nivel_soc?.toUpperCase()}
                    </strong></span>
                  </>
                )}
              </div>
            </Popup>
          </Marker>
        )}
      </MapContainer>

      {/* Leyenda del mapa */}
      <div className="map-legend">
        <span className="legend-title">Nivel de SOC</span>
        <div className="legend-items">
          <div className="legend-item">
            <span className="legend-dot" style={{ background: '#ef4444' }}></span>
            <span>Bajo (&lt;10)</span>
          </div>
          <div className="legend-item">
            <span className="legend-dot" style={{ background: '#f59e0b' }}></span>
            <span>Medio (10-30)</span>
          </div>
          <div className="legend-item">
            <span className="legend-dot" style={{ background: '#10b981' }}></span>
            <span>Alto (&gt;30)</span>
          </div>
        </div>
      </div>

      {/* Instructional */}
      {!selectedPosition && (
        <div className="map-instruction animate-fade-in">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
            <circle cx="12" cy="10" r="3"/>
          </svg>
          <span>Haz clic en el mapa para seleccionar una ubicación</span>
        </div>
      )}
    </div>
  );
}