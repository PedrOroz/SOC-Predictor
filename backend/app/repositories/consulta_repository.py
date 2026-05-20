"""
Repositorio de Consultas.
Capa de acceso a datos para el log de consultas de usuario.
"""

from app.extensions import db
from app.models.consulta import Consulta


class ConsultaRepository:
    """Operaciones CRUD para el modelo Consulta."""

    @staticmethod
    def save(consulta_data: dict) -> Consulta:
        """
        Registra una nueva consulta en la base de datos.

        Args:
            consulta_data: Diccionario con latitud, longitud, ip_address, etc.

        Returns:
            Instancia de Consulta guardada.
        """
        consulta = Consulta(
            latitud=consulta_data["latitud"],
            longitud=consulta_data["longitud"],
            ip_address=consulta_data.get("ip_address"),
            user_agent=consulta_data.get("user_agent"),
        )
        db.session.add(consulta)
        db.session.commit()
        return consulta

    @staticmethod
    def get_all(limit: int = 100) -> list[Consulta]:
        """Obtiene las consultas más recientes."""
        return (
            Consulta.query
            .order_by(Consulta.requested_at.desc())
            .limit(limit)
            .all()
        )

    @staticmethod
    def count() -> int:
        """Cuenta el total de consultas almacenadas."""
        return Consulta.query.count()
