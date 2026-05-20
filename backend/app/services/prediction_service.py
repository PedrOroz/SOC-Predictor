"""
Servicio de Predicción de Machine Learning.

Carga el modelo XGBoost serializado (joblib) al iniciar,
aplica el StandardScaler a los features y realiza la predicción.
Interpreta el resultado en niveles de SOC.

Flujo:
    1. Carga modelo, escalador y columnas desde modelo_soc_final.joblib
    2. Recibe vector de features enriquecido
    3. Escala con StandardScaler
    4. Predice con XGBoost
    5. Interpreta nivel (bajo/medio/alto)
"""

import logging
import numpy as np
import joblib

logger = logging.getLogger(__name__)

# Umbrales para interpretar el nivel de SOC stocks (kg/m²)
# Basados en la distribución real del dataset WoSIS para Latinoamérica:
#   P25 = 1.92, P50 (mediana) = 2.69, P75 = 3.47, P95 = 7.07
SOC_THRESHOLDS = {
    "bajo": (0, 2),
    "medio": (2, 4),
    "alto": (4, float("inf")),
}


class PredictionService:
    """
    Servicio de predicción de Carbono Orgánico del Suelo.
    Encapsula la carga y ejecución del modelo de ML.
    """

    def __init__(self):
        self._model = None
        self._scaler = None
        self._columns: list[str] = []
        self._initialized = False

    def init(self, model_path: str):
        """
        Carga el modelo serializado desde archivo .joblib.

        El archivo contiene un diccionario con:
            - 'modelo': XGBRegressor entrenado
            - 'escalador': StandardScaler ajustado
            - 'columnas_x': lista de nombres de features

        Args:
            model_path: Ruta al archivo .joblib del modelo.
        """
        logger.info("Cargando modelo ML desde: %s", model_path)

        model_data = joblib.load(model_path)

        self._model = model_data["modelo"]
        self._scaler = model_data["escalador"]
        self._columns = model_data["columnas_x"]
        self._initialized = True

        logger.info(
            "Modelo cargado exitosamente. Tipo: %s, Features: %d",
            type(self._model).__name__,
            len(self._columns),
        )
        logger.info("Columnas del modelo: %s", self._columns)

    @property
    def is_initialized(self) -> bool:
        return self._initialized

    @property
    def feature_columns(self) -> list[str]:
        """Devuelve la lista de columnas que espera el modelo."""
        return self._columns.copy()

    def predict(self, features: list[float]) -> dict:
        """
        Realiza una predicción de SOC a partir del vector de features.

        Args:
            features: Lista de valores numéricos en el orden de columnas_x.

        Returns:
            Diccionario con:
                - soc_estimado: valor numérico de SOC stocks predicho (kg/m²)
                - nivel_soc: interpretación categórica (bajo/medio/alto)

        Raises:
            RuntimeError: Si el servicio no fue inicializado.
            ValueError: Si el número de features no coincide.
        """
        if not self._initialized:
            raise RuntimeError("PredictionService no ha sido inicializado")

        expected = len(self._columns)
        received = len(features)
        if received != expected:
            raise ValueError(
                f"El modelo espera {expected} features, se recibieron {received}. "
                f"Columnas esperadas: {self._columns}"
            )

        # Convertir a numpy array 2D para el scaler y el modelo
        feature_array = np.array(features).reshape(1, -1)

        # Aplicar escalado (StandardScaler)
        scaled_features = self._scaler.transform(feature_array)

        # Ejecutar predicción y revertir transformación logarítmica (log1p)
        raw_prediction = self._model.predict(scaled_features)
        soc_value = float(np.expm1(raw_prediction[0]))

        # Asegurar que el valor sea no negativo
        soc_value = max(0.0, soc_value)

        # Interpretar el nivel de SOC
        nivel = self._interpret_level(soc_value)

        logger.debug(
            "Predicción: SOC=%.4f kg/m², Nivel=%s",
            soc_value, nivel,
        )

        return {
            "soc_estimado": round(soc_value, 4),
            "nivel_soc": nivel,
        }

    @staticmethod
    def _interpret_level(soc_value: float) -> str:
        """
        Clasifica el valor de SOC stocks en una categoría interpretable.

        Umbrales basados en distribución real del dataset WoSIS:
            - bajo: 0 - 2 kg/m²
            - medio: 2 - 4 kg/m²
            - alto: > 4 kg/m²

        Args:
            soc_value: Valor numérico de SOC stocks predicho (kg/m²).

        Returns:
            String con el nivel: 'bajo', 'medio' o 'alto'.
        """
        for nivel, (low, high) in SOC_THRESHOLDS.items():
            if low <= soc_value < high:
                return nivel
        return "alto"  # Fallback para valores muy altos





# Instancia singleton del servicio
prediction_service = PredictionService()
