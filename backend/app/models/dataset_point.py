"""
Modelo ORM: DatasetPoint
Representa un punto del dataset original de SOC en Latinoamérica.
Permite consultar la base de datos en vez del CSV una vez importado.
"""

from app.extensions import db


class DatasetPoint(db.Model):
    """Punto geoespacial del dataset WoSIS con datos de SOC."""

    __tablename__ = "dataset_points"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    wosis_id = db.Column(db.Integer, nullable=True, index=True)
    country = db.Column(db.String(100), nullable=False, index=True)
    latitud = db.Column(db.Float, nullable=False, index=True)
    longitud = db.Column(db.Float, nullable=False, index=True)
    soil_organic_carbon = db.Column(db.Float, nullable=True)
    bulk_density = db.Column(db.Float, nullable=True)
    coarse_fragments = db.Column(db.Float, nullable=True)
    soc_stocks = db.Column(db.Float, nullable=True)
    socs_mean_error = db.Column(db.Float, nullable=True)

    def to_dict(self):
        """Serializa el registro a diccionario."""
        return {
            "id": self.id,
            "country": self.country,
            "latitud": self.latitud,
            "longitud": self.longitud,
            "soil_organic_carbon": self.soil_organic_carbon,
            "bulk_density": self.bulk_density,
            "coarse_fragments": self.coarse_fragments,
            "soc_stocks": self.soc_stocks,
            "socs_mean_error": self.socs_mean_error,
        }

    def __repr__(self):
        return f"<DatasetPoint id={self.id} country={self.country} lat={self.latitud}>"
