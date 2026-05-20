"""
Repositorio de Predictions.
Capa de acceso a datos desacoplada de las rutas.
"""

from app.extensions import db
from app.models.prediction import Prediction


class PredictionRepository:
    """Operaciones CRUD para el modelo Prediction."""

    @staticmethod
    def save(prediction_data: dict) -> Prediction:
        """
        Guarda una nueva predicción en la base de datos.

        Args:
            prediction_data: Diccionario con los campos del modelo.

        Returns:
            Instancia de Prediction guardada.
        """
        prediction = Prediction(
            latitud=prediction_data["latitud"],
            longitud=prediction_data["longitud"],
            bulk_density_used=prediction_data.get("bulk_density_used"),
            predicted_soc=prediction_data["predicted_soc"],
            soc_level=prediction_data["soc_level"],
            error_estimado=prediction_data.get("error_estimado"),
            country=prediction_data.get("country"),
        )
        db.session.add(prediction)
        db.session.commit()
        return prediction

    @staticmethod
    def get_all(limit: int = 100) -> list[Prediction]:
        """
        Obtiene las predicciones más recientes.

        Args:
            limit: Número máximo de registros.

        Returns:
            Lista de predicciones ordenadas por fecha descendente.
        """
        return (
            Prediction.query
            .order_by(Prediction.created_at.desc())
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_by_id(prediction_id: int) -> Prediction | None:
        """Obtiene una predicción por su ID."""
        return Prediction.query.get(prediction_id)

    @staticmethod
    def count() -> int:
        """Cuenta el total de predicciones almacenadas."""
        return Prediction.query.count()
