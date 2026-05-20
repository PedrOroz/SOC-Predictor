"""
Modelos ORM para la base de datos.
Exporta todos los modelos desde un único punto.
"""

from app.models.prediction import Prediction
from app.models.consulta import Consulta
from app.models.dataset_point import DatasetPoint

__all__ = ["Prediction", "Consulta", "DatasetPoint"]
