"""
Modelo ORM: Prediction
Almacena cada predicción de SOC realizada por el sistema.
"""

from datetime import datetime, timezone
from app.extensions import db


class Prediction(db.Model):
    """Registro de una predicción de Carbono Orgánico del Suelo."""

    __tablename__ = "predictions"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    latitud = db.Column(db.Float, nullable=False, index=True)
    longitud = db.Column(db.Float, nullable=False, index=True)
    bulk_density_used = db.Column(db.Float, nullable=True)
    predicted_soc = db.Column(db.Float, nullable=False)
    soc_level = db.Column(db.String(10), nullable=False)  # bajo | medio | alto
    error_estimado = db.Column(db.Float, nullable=True)
    country = db.Column(db.String(100), nullable=True)
    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    def to_dict(self):
        """Serializa el registro a diccionario."""
        return {
            "id": self.id,
            "latitud": self.latitud,
            "longitud": self.longitud,
            "bulk_density_used": self.bulk_density_used,
            "predicted_soc": self.predicted_soc,
            "soc_level": self.soc_level,
            "error_estimado": self.error_estimado,
            "country": self.country,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def __repr__(self):
        return f"<Prediction id={self.id} soc={self.predicted_soc:.2f} level={self.soc_level}>"
