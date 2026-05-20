"""
Servicios __init__.
Exporta los servicios singleton.
"""

from app.services.enrichment_service import enrichment_service
from app.services.prediction_service import prediction_service

__all__ = ["enrichment_service", "prediction_service"]
