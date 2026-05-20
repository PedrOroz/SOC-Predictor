"""
Punto de entrada del backend Flask.
Ejecuta la aplicación usando la app factory.

Uso local:
    python run.py

Producción (Gunicorn):
    gunicorn "run:app" --bind 0.0.0.0:5000 --workers 4
"""

import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "1") == "1"

    print(f"\n{'='*50}")
    print(f"  SOC Prediction API")
    print(f"  Servidor: http://{host}:{port}")
    print(f"  Health:   http://{host}:{port}/api/health")
    print(f"  Debug:    {debug}")
    print(f"{'='*50}\n")

    app.run(host=host, port=port, debug=debug)
