"""
API Blueprint __init__.
Registra el blueprint de rutas.
"""

from app.api.routes import api_bp

__all__ = ["api_bp"]
