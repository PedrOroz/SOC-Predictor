"""
Repositorio __init__.
Exporta todos los repositorios desde un único punto.
"""

from app.repositories.prediction_repository import PredictionRepository
from app.repositories.consulta_repository import ConsultaRepository

__all__ = ["PredictionRepository", "ConsultaRepository"]
