"""
Extensiones de Flask inicializadas sin app (lazy binding).
Se vinculan a la app en la factory con init_app().
"""

from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow

# ORM para la base de datos MySQL
db = SQLAlchemy()

# Serialización / validación de datos
ma = Marshmallow()
