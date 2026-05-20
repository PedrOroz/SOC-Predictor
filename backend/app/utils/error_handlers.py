"""
Manejo centralizado de errores para la API.
Registra handlers para códigos HTTP comunes y excepciones de validación.
"""

import logging
from flask import jsonify
from marshmallow import ValidationError

logger = logging.getLogger(__name__)


def register_error_handlers(app):
    """
    Registra handlers de error globales en la app Flask.

    Args:
        app: Instancia de Flask.
    """

    @app.errorhandler(400)
    def bad_request(error):
        """Error de petición mal formada."""
        return jsonify({
            "error": "Bad Request",
            "mensaje": str(error.description) if hasattr(error, "description") else "Petición inválida.",
        }), 400

    @app.errorhandler(404)
    def not_found(error):
        """Recurso no encontrado."""
        return jsonify({
            "error": "Not Found",
            "mensaje": "El recurso solicitado no existe.",
        }), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        """Método HTTP no permitido."""
        return jsonify({
            "error": "Method Not Allowed",
            "mensaje": "Método HTTP no permitido para esta ruta.",
        }), 405

    @app.errorhandler(500)
    def internal_error(error):
        """Error interno del servidor."""
        logger.error("Error interno: %s", error)
        return jsonify({
            "error": "Internal Server Error",
            "mensaje": "Error interno del servidor. Intente de nuevo más tarde.",
        }), 500

    @app.errorhandler(ValidationError)
    def validation_error(error):
        """Error de validación de Marshmallow."""
        return jsonify({
            "error": "Validation Error",
            "mensaje": "Datos de entrada inválidos.",
            "detalles": error.messages,
        }), 422
