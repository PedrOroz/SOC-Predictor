"""
Rutas de la API REST.

Endpoints:
    GET  /api/health       - Health check del servidor
    GET  /api/predict       - Predicción de SOC (lat, lon como query params)
    GET  /api/points        - Puntos del dataset para el mapa
    POST /api/consultas     - Registrar consulta de uso
    GET  /api/predictions   - Historial de predicciones
    GET  /api/stats         - Estadísticas generales
"""

import logging
from flask import Blueprint, jsonify, request
from marshmallow import ValidationError

from app.api.schemas import predict_query_schema, consulta_input_schema
from app.services.enrichment_service import enrichment_service
from app.services.prediction_service import prediction_service
from app.repositories.prediction_repository import PredictionRepository
from app.repositories.consulta_repository import ConsultaRepository

logger = logging.getLogger(__name__)

# Blueprint para las rutas de la API
api_bp = Blueprint("api", __name__, url_prefix="/api")


# ─────────────────────────────────────────────
# Health Check
# ─────────────────────────────────────────────

@api_bp.route("/health", methods=["GET"])
def health():
    """
    Verifica que el backend esté funcionando.
    Útil para monitoreo y health checks.
    """
    return jsonify({
        "status": "ok",
        "services": {
            "enrichment": enrichment_service.is_initialized,
            "prediction": prediction_service.is_initialized,
        },
        "mensaje": "El servidor está funcionando correctamente.",
    }), 200


# ─────────────────────────────────────────────
# Predicción de SOC
# ─────────────────────────────────────────────

@api_bp.route("/predict", methods=["GET"])
def predict():
    """
    Endpoint principal: Predicción de Carbono Orgánico del Suelo.

    Query params:
        lat (float): Latitud (-60 a 35)
        lon (float): Longitud (-120 a -30)

    Flujo:
        1. Validar parámetros de entrada
        2. Enriquecer con datos del dataset (KDTree)
        3. Predecir SOC con el modelo XGBoost
        4. Persistir resultado en MySQL
        5. Retornar respuesta JSON estándar

    Returns:
        JSON con latitud, longitud, bulk_density, soc_estimado,
        nivel_soc, error_estimado y mensaje.
    """
    # 1. Validar entrada
    try:
        params = predict_query_schema.load(request.args)
    except ValidationError as err:
        return jsonify({
            "error": "Validation Error",
            "mensaje": "Parámetros de entrada inválidos.",
            "detalles": err.messages,
        }), 422

    lat = params["lat"]
    lon = params["lon"]

    logger.info("Predicción solicitada: lat=%.4f, lon=%.4f", lat, lon)

    try:
        # 2. Feature Enrichment
        enriched = enrichment_service.enrich(lat, lon)

        # 3. Predicción ML
        prediction_result = prediction_service.predict(enriched["features"])

        # 4. Construir respuesta estándar
        response_data = {
            "latitud": lat,
            "longitud": lon,
            "bulk_density": enriched["bulk_density"],
            "soc_estimado": prediction_result["soc_estimado"],
            "nivel_soc": prediction_result["nivel_soc"],
            "error_estimado": enriched["socs_mean_error"],
            "mensaje": (
                f"Predicción realizada exitosamente. "
                f"Punto de referencia más cercano en {enriched['country']} "
                f"a {enriched['distance']:.4f}° de distancia."
            ),
        }

        # 5. Persistir en MySQL
        try:
            PredictionRepository.save({
                "latitud": lat,
                "longitud": lon,
                "bulk_density_used": enriched["bulk_density"],
                "predicted_soc": prediction_result["soc_estimado"],
                "soc_level": prediction_result["nivel_soc"],
                "error_estimado": enriched["socs_mean_error"],
                "country": enriched["country"],
            })
        except Exception as db_err:
            # No fallar la predicción si la persistencia falla
            logger.error("Error al guardar predicción en DB: %s", db_err)

        # 6. Registrar consulta
        try:
            ConsultaRepository.save({
                "latitud": lat,
                "longitud": lon,
                "ip_address": request.remote_addr,
                "user_agent": request.headers.get("User-Agent", "")[:255],
            })
        except Exception as log_err:
            logger.error("Error al registrar consulta: %s", log_err)

        return jsonify(response_data), 200

    except Exception as e:
        logger.error("Error en predicción: %s", e, exc_info=True)
        return jsonify({
            "error": "Prediction Error",
            "mensaje": f"Error al realizar la predicción: {str(e)}",
        }), 500


# ─────────────────────────────────────────────
# Puntos del dataset para el mapa
# ─────────────────────────────────────────────

@api_bp.route("/points", methods=["GET"])
def get_points():
    """
    Devuelve una muestra del dataset para visualizar en el mapa.
    
    Query params:
        fraction (float, opcional): Porcentaje del dataset a devolver (0.01 a 1.0).
                                    Default: 0.15 (15% del dataset).
    """
    try:
        fraction = request.args.get("fraction", 0.15, type=float)
        fraction = max(0.01, min(1.0, fraction))
        
        points = enrichment_service.get_sampled_points(fraction=fraction)
        return jsonify({
            "total": len(points),
            "points": points,
        }), 200
    except Exception as e:
        logger.error("Error al obtener puntos: %s", e)
        return jsonify({
            "error": "Error al obtener puntos del dataset.",
            "mensaje": str(e),
        }), 500


# ─────────────────────────────────────────────
# Registro de consultas
# ─────────────────────────────────────────────

@api_bp.route("/consultas", methods=["POST"])
def register_consulta():
    """
    Registra una consulta manual o evento de uso.

    Body JSON:
        latitud (float): Latitud de la consulta
        longitud (float): Longitud de la consulta
    """
    try:
        data = consulta_input_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({
            "error": "Validation Error",
            "detalles": err.messages,
        }), 422

    try:
        consulta = ConsultaRepository.save({
            "latitud": data["latitud"],
            "longitud": data["longitud"],
            "ip_address": request.remote_addr,
            "user_agent": request.headers.get("User-Agent", "")[:255],
        })
        return jsonify({
            "mensaje": "Consulta registrada exitosamente.",
            "id": consulta.id,
        }), 201
    except Exception as e:
        logger.error("Error al registrar consulta: %s", e)
        return jsonify({
            "error": "Error al registrar la consulta.",
            "mensaje": str(e),
        }), 500


# ─────────────────────────────────────────────
# Historial de predicciones
# ─────────────────────────────────────────────

@api_bp.route("/predictions", methods=["GET"])
def get_predictions():
    """
    Devuelve el historial de predicciones realizadas.
    Útil para el panel de historial del frontend.

    Query params:
        limit (int, opcional): Número máximo de registros (default 50).
    """
    limit = request.args.get("limit", 50, type=int)
    limit = min(limit, 200)  # Máximo 200 registros

    try:
        predictions = PredictionRepository.get_all(limit=limit)
        return jsonify({
            "total": len(predictions),
            "predictions": [p.to_dict() for p in predictions],
        }), 200
    except Exception as e:
        logger.error("Error al obtener predicciones: %s", e)
        return jsonify({
            "error": "Error al obtener el historial.",
            "mensaje": str(e),
        }), 500


# ─────────────────────────────────────────────
# Estadísticas
# ─────────────────────────────────────────────

@api_bp.route("/stats", methods=["GET"])
def get_stats():
    """Estadísticas generales del sistema."""
    try:
        return jsonify({
            "total_predictions": PredictionRepository.count(),
            "total_consultas": ConsultaRepository.count(),
            "countries": enrichment_service.get_all_countries(),
            "model_features": prediction_service.feature_columns,
        }), 200
    except Exception as e:
        logger.error("Error al obtener estadísticas: %s", e)
        return jsonify({
            "error": "Error al obtener estadísticas.",
            "mensaje": str(e),
        }), 500
