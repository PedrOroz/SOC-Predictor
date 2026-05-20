"""
Servicio de Enriquecimiento de Features (Feature Enrichment).

Recibe latitud y longitud del usuario, busca el punto más cercano
en el dataset usando KDTree, y construye el vector de features
completo que necesita el modelo de ML.

Arquitectura:
    1. Al iniciar, carga el CSV y construye un KDTree con lat/lon.
    2. Al recibir una consulta, encuentra el vecino más cercano.
    3. Extrae country, bulk_density y socs_mean_error del punto cercano.
    4. Construye el vector one-hot de país.
    5. Ensambla el vector final de features para el modelo.
"""

import logging
import numpy as np
import pandas as pd
from scipy.spatial import KDTree

logger = logging.getLogger(__name__)


class EnrichmentService:
    """
    Servicio que enriquece coordenadas con datos del dataset WoSIS.
    Usa KDTree para búsqueda espacial eficiente O(log n).
    """

    def __init__(self):
        self._df: pd.DataFrame | None = None
        self._tree: KDTree | None = None
        self._country_columns: list[str] = []
        self._initialized = False

    def init(self, dataset_path: str, model_columns: list[str]):
        """
        Inicializa el servicio cargando el dataset y construyendo el KDTree.

        Args:
            dataset_path: Ruta al CSV del dataset.
            model_columns: Lista de columnas que espera el modelo (columnas_x).
        """
        logger.info("Cargando dataset desde: %s", dataset_path)
        self._df = pd.read_csv(dataset_path)
        logger.info("Dataset cargado: %d puntos", len(self._df))

        # Extraer las columnas de país que espera el modelo
        # Ejemplo: ['country_Brazil', 'country_Chile', ...]
        self._country_columns = [
            col for col in model_columns if col.startswith("country_")
        ]
        logger.info("Columnas de país del modelo: %d", len(self._country_columns))

        # Construir KDTree con coordenadas lat/lon
        coords = self._df[["latitude", "longitude"]].values
        self._tree = KDTree(coords)
        logger.info("KDTree construido con %d puntos", len(coords))

        self._initialized = True

    @property
    def is_initialized(self) -> bool:
        return self._initialized

    def enrich(self, lat: float, lon: float) -> dict:
        """
        Enriquece una consulta de coordenadas con datos del dataset.

        Args:
            lat: Latitud del punto seleccionado por el usuario.
            lon: Longitud del punto seleccionado por el usuario.

        Returns:
            Diccionario con:
                - features: lista de valores numéricos para el modelo
                - feature_names: nombres de las features en orden
                - bulk_density: densidad aparente del punto más cercano
                - socs_mean_error: error medio del punto más cercano
                - country: país del punto más cercano
                - distance: distancia al punto más cercano (grados)
                - nearest_lat: latitud del punto más cercano
                - nearest_lon: longitud del punto más cercano

        Raises:
            RuntimeError: Si el servicio no ha sido inicializado.
        """
        if not self._initialized:
            raise RuntimeError("EnrichmentService no ha sido inicializado")

        # Buscar el punto más cercano en el dataset
        distance, idx = self._tree.query([lat, lon])
        nearest_row = self._df.iloc[idx]

        country = nearest_row["country"]
        bulk_density = float(nearest_row.get("bulk_density", 0.0))
        socs_mean_error = float(nearest_row.get("socs_mean_error", 0.0))
        nearest_lat = float(nearest_row["latitude"])
        nearest_lon = float(nearest_row["longitude"])

        logger.debug(
            "Punto más cercano: %s (%.4f, %.4f) a %.4f grados",
            country, nearest_lat, nearest_lon, distance,
        )

        # Construir el vector de features en el orden exacto del modelo
        feature_values = self._build_feature_vector(
            lat, lon, country, bulk_density
        )

        return {
            "features": feature_values["values"],
            "feature_names": feature_values["names"],
            "bulk_density": bulk_density,
            "socs_mean_error": socs_mean_error,
            "country": country,
            "distance": float(distance),
            "nearest_lat": nearest_lat,
            "nearest_lon": nearest_lon,
        }

    def _build_feature_vector(
        self, lat: float, lon: float, country: str, bulk_density: float
    ) -> dict:
        """
        Construye el vector de features en el orden exacto que espera el modelo.

        El modelo puede esperar: [latitude, longitude, country_*, ...]
        o bien: [latitude, longitude, bulk_density, country_*, ...]
        según cómo fue entrenado. Este método se adapta dinámicamente
        a las columnas registradas en columnas_x del joblib.

        Args:
            lat: Latitud de la consulta.
            lon: Longitud de la consulta.
            country: País determinado por el punto más cercano.
            bulk_density: Densidad aparente del punto más cercano.

        Returns:
            Dict con 'names' (lista de nombres) y 'values' (lista de floats).
        """
        # One-hot encoding del país
        # El nombre en el dataset debe coincidir con el sufijo de la columna del modelo
        country_prefix = "country_"
        country_encoding = {}
        for col in self._country_columns:
            # Extraer nombre del país de la columna (e.g., "country_Brazil" -> "Brazil")
            col_country = col[len(country_prefix):]
            country_encoding[col] = 1.0 if col_country == country else 0.0

        # Construir diccionario completo de features
        all_features = {
            "latitude": lat,
            "longitude": lon,
            "bulk_density": bulk_density,
        }
        all_features.update(country_encoding)

        # Obtener las columnas que el modelo realmente necesita
        # (se leen de columnas_x del joblib al inicializar)
        from flask import current_app
        model_columns = current_app.config.get("_MODEL_COLUMNS", [])

        if not model_columns:
            # Fallback: usar latitude, longitude + country columns
            model_columns = ["latitude", "longitude"] + self._country_columns

        names = []
        values = []
        for col in model_columns:
            names.append(col)
            if col in all_features:
                values.append(float(all_features[col]))
            else:
                # Feature no reconocida — usar 0 como valor seguro
                logger.warning("Feature '%s' no encontrada, usando 0.0", col)
                values.append(0.0)

        return {"names": names, "values": values}

    def get_sampled_points(self, fraction: float = 0.4) -> list[dict]:
        """
        Devuelve una muestra del dataset para visualizar en el mapa.
        Se muestrea un porcentaje para no sobrecargar el frontend.

        Args:
            fraction: Porcentaje del dataset a devolver (0.0 a 1.0).

        Returns:
            Lista de diccionarios con lat, lon, country, soc.
        """
        if self._df is None:
            return []

        sample = self._df.sample(frac=fraction, random_state=42)
        points = []
        for _, row in sample.iterrows():
            points.append({
                "latitud": float(row["latitude"]),
                "longitud": float(row["longitude"]),
                "country": row["country"],
                "soil_organic_carbon": float(row.get("soil_organic_carbon", 0)),
                "bulk_density": float(row.get("bulk_density", 0)),
            })
        return points

    def get_all_countries(self) -> list[str]:
        """Devuelve la lista de países disponibles en el dataset."""
        if self._df is None:
            return []
        return sorted(self._df["country"].unique().tolist())


# Instancia singleton del servicio
enrichment_service = EnrichmentService()
