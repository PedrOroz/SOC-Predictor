"""
Modelo ORM: Consulta
Registra cada solicitud de consulta al sistema (log de uso).
"""

from datetime import datetime, timezone
from app.extensions import db


class Consulta(db.Model):
    """Registro de una consulta realizada por un usuario."""

    __tablename__ = "consultas"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    latitud = db.Column(db.Float, nullable=False)
    longitud = db.Column(db.Float, nullable=False)
    ip_address = db.Column(db.String(45), nullable=True)  # IPv4 o IPv6
    user_agent = db.Column(db.String(255), nullable=True)
    requested_at = db.Column(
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
            "ip_address": self.ip_address,
            "requested_at": self.requested_at.isoformat() if self.requested_at else None,
        }

    def __repr__(self):
        return f"<Consulta id={self.id} lat={self.latitud} lon={self.longitud}>"
