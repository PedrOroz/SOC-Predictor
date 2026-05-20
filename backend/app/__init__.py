"""
App Factory de Flask.

Crea y configura la aplicación Flask usando el patrón Factory.
Inicializa extensiones, registra blueprints, configura CORS,
y arranca los servicios de ML y enrichment.
"""

import os
import logging
from flask import Flask
from flask_cors import CORS

from app.config import config_by_name
from app.extensions import db, ma
from app.utils.error_handlers import register_error_handlers


def create_app(config_name: str = None) -> Flask:
    """
    Crea y retorna una instancia configurada de Flask.

    Args:
        config_name: Nombre del entorno ('development', 'production', 'testing').
                     Si no se provee, se lee de FLASK_ENV.

    Returns:
        Instancia de Flask lista para ejecutar.
    """
    # Determinar configuración
    if config_name is None:
        config_name = os.getenv("FLASK_ENV", "development")

    app = Flask(__name__)
    config_class = config_by_name.get(config_name, config_by_name["development"])
    app.config.from_object(config_class)

    # ── Logging ──
    logging.basicConfig(
        level=getattr(logging, app.config.get("LOG_LEVEL", "INFO")),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logger = logging.getLogger(__name__)
    logger.info("Creando app Flask con configuración: %s", config_name)

    # ── CORS ──
    cors_origins = app.config.get("CORS_ORIGINS", "*")
    if isinstance(cors_origins, str):
        cors_origins = [o.strip() for o in cors_origins.split(",")]
    CORS(app, origins=cors_origins)

    # ── Extensiones ──
    db.init_app(app)
    ma.init_app(app)

    # ── Blueprints ──
    from app.api import api_bp
    app.register_blueprint(api_bp)

    # ── Error handlers ──
    register_error_handlers(app)

    # ── Inicialización dentro del contexto de la app ──
    with app.app_context():
        # Crear tablas si no existen
        _init_database(app, logger)

        # Inicializar servicios de ML
        _init_ml_services(app, logger)

    return app


def _init_database(app: Flask, logger: logging.Logger):
    """Crea las tablas en la base de datos si no existen."""
    try:
        db.create_all()
        logger.info("Tablas de la base de datos verificadas/creadas.")
    except Exception as e:
        logger.error("Error al crear tablas: %s", e)
        logger.warning(
            "La aplicación continuará sin base de datos. "
            "Verifica la conexión a MySQL."
        )


def _init_ml_services(app: Flask, logger: logging.Logger):
    """Inicializa los servicios de Feature Enrichment y Predicción."""
    from app.services.prediction_service import prediction_service
    from app.services.enrichment_service import enrichment_service

    dataset_path = app.config.get("DATASET_PATH", "../ML_Data/SOC_estimates_LatinAmerica.csv")

    # Resolver ruta del dataset relativa al directorio del backend
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not os.path.isabs(dataset_path):
        dataset_path = os.path.join(base_dir, dataset_path)

    try:
        # Cargar el modelo desde archivo local
        model_path = app.config.get(
            "MODEL_PATH", "../ML_Data/modelo_soc_final.joblib"
        )
        if not os.path.isabs(model_path):
            model_path = os.path.join(base_dir, model_path)
        prediction_service.init(model_path)

        # Guardar columnas del modelo en la config para acceso global
        app.config["_MODEL_COLUMNS"] = prediction_service.feature_columns

        # Inicializar enrichment con las columnas del modelo
        enrichment_service.init(dataset_path, prediction_service.feature_columns)

        logger.info("Servicios de ML inicializados correctamente.")
    except FileNotFoundError as e:
        logger.error("Archivo no encontrado: %s", e)
        logger.warning("Los servicios de ML no están disponibles.")
    except Exception as e:
        logger.error("Error al inicializar servicios de ML: %s", e)
        logger.warning("Los servicios de ML no están disponibles.")
