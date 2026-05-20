"""
Schemas de validación y serialización (Marshmallow).
Define la estructura de entrada/salida de la API.
"""

from marshmallow import Schema, fields, validate, ValidationError


class PredictQuerySchema(Schema):
    """Valida los query params del endpoint /api/predict."""

    lat = fields.Float(
        required=True,
        validate=validate.Range(min=-60, max=35),
        error_messages={
            "required": "El parámetro 'lat' es obligatorio.",
            "invalid": "'lat' debe ser un número válido.",
        },
    )
    lon = fields.Float(
        required=True,
        validate=validate.Range(min=-120, max=-30),
        error_messages={
            "required": "El parámetro 'lon' es obligatorio.",
            "invalid": "'lon' debe ser un número válido.",
        },
    )


class ConsultaInputSchema(Schema):
    """Valida el body del endpoint POST /api/consultas."""

    latitud = fields.Float(required=True)
    longitud = fields.Float(required=True)


class PredictionResponseSchema(Schema):
    """Esquema de la respuesta del endpoint de predicción."""

    latitud = fields.Float()
    longitud = fields.Float()
    bulk_density = fields.Float()
    soc_estimado = fields.Float()
    nivel_soc = fields.String()
    error_estimado = fields.Float()
    mensaje = fields.String()


# Instancias reutilizables
predict_query_schema = PredictQuerySchema()
consulta_input_schema = ConsultaInputSchema()
prediction_response_schema = PredictionResponseSchema()
