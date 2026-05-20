# 🌍 SOC Predictor — Predicción de Carbono Orgánico del Suelo

> Proyecto académico alineado con el **ODS 13: Acción por el Clima**

Sistema web completo para predecir el Carbono Orgánico del Suelo (SOC) en Latinoamérica. El usuario selecciona una ubicación en un mapa interactivo y recibe una predicción basada en Machine Learning.

---

## 📐 Arquitectura

```
Usuario → React + Leaflet → Flask API → Feature Enrichment (KDTree) → XGBoost Model → MySQL → JSON Response
```

| Capa | Tecnología |
|------|-----------|
| Frontend | React, Vite, Leaflet, Vanilla CSS |
| Backend | Flask, SQLAlchemy, Marshmallow |
| ML Model | XGBoost + StandardScaler (joblib) |
| Base de Datos | MySQL 8.0 |
| Enrichment | KDTree (scipy) |
| Contenedores | Docker, docker-compose |

---

## 🚀 Ejecución Local

### Prerrequisitos

- Python 3.11+
- Node.js 18+
- MySQL 8.0 corriendo en localhost:3306

### 1. Base de datos

```sql
CREATE DATABASE IF NOT EXISTS soc_prediction
CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Backend

```bash
cd backend

# Crear y activar entorno virtual
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tu password de MySQL

# Ejecutar
python run.py
```

El backend estará disponible en `http://localhost:5000`

### 3. Frontend

```bash
cd frontend

# Instalar dependencias
npm install

# Ejecutar
npm run dev
```

El frontend estará disponible en `http://localhost:5173`

### 4. Docker (alternativa)

```bash
# Levantar todo con Docker Compose
docker-compose up -d
```

- Frontend: http://localhost:3000
- Backend: http://localhost:5000
- MySQL: localhost:3306

---

## 📡 API Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/predict?lat=...&lon=...` | Predicción de SOC |
| GET | `/api/points` | Puntos del dataset (40% muestreado) |
| POST | `/api/consultas` | Registrar consulta de uso |
| GET | `/api/predictions` | Historial de predicciones |
| GET | `/api/stats` | Estadísticas del sistema |

### Respuesta del endpoint de predicción

```json
{
  "latitud": -15.67,
  "longitud": -47.78,
  "bulk_density": 0.47,
  "soc_estimado": 24.5,
  "nivel_soc": "medio",
  "error_estimado": 1.61,
  "mensaje": "Predicción realizada exitosamente..."
}
```

---

## 🗂 Estructura del Proyecto

```
Proyecto_ODS/
├── frontend/                  # React + Vite
│   ├── src/
│   │   ├── components/        # Header, MapView, PredictionPanel, ProjectInfo
│   │   ├── hooks/             # usePrediction, useDatasetPoints
│   │   ├── services/          # api.js (comunicación con Flask)
│   │   ├── App.jsx            # Layout principal
│   │   └── index.css          # Design system
│   ├── Dockerfile
│   └── package.json
│
├── backend/                   # Flask
│   ├── app/
│   │   ├── __init__.py        # App factory
│   │   ├── config.py          # Configuración por entorno
│   │   ├── extensions.py      # SQLAlchemy, Marshmallow
│   │   ├── api/
│   │   │   ├── routes.py      # Endpoints REST
│   │   │   └── schemas.py     # Validación Marshmallow
│   │   ├── services/
│   │   │   ├── enrichment_service.py  # KDTree + Feature Engineering
│   │   │   └── prediction_service.py  # XGBoost + Scaler
│   │   ├── models/            # ORM (Prediction, Consulta, DatasetPoint)
│   │   ├── repositories/      # Capa de acceso a datos
│   │   └── utils/             # Error handlers
│   ├── run.py                 # Entry point
│   ├── requirements.txt
│   └── Dockerfile
│
├── ML_Data/                   # Modelo y dataset
│   ├── modelo_soc_final.joblib
│   ├── SOC_estimates_LatinAmerica.csv
│   └── ODS.ipynb
│
├── docker-compose.yml
└── README.md
```

---

## 🏠 Arquitectura Local

| Componente | Tecnología |
|-----------|------------|
| Backend | Flask dev server (python run.py) |
| Frontend | Vite dev server (npm run dev) |
| Base de datos | MySQL 8.0 local |
| Modelo ML | Archivo local (joblib) |
| Config | .env |

El proyecto sigue principios de:
- **Stateless**: Sin sesiones en el servidor
- **12-Factor App**: Config por variables de entorno
- **Containerizado**: Dockerfiles listos para ejecución local con Docker Compose
- **Desacoplado**: Frontend/Backend/DB independientes

---

## 📊 Dataset

- **Fuente**: WoSIS / ISRIC
- **Puntos**: 11,268
- **Países**: 20 países de Latinoamérica
- **Variables**: latitud, longitud, country, soil_organic_carbon, bulk_density, coarse_fragments, soc_stocks, socs_mean_error

---

## 🤖 Modelo de ML

- **Algoritmo**: XGBoost Regressor
- **Features**: latitud, longitud, bulk_density + 19 variables one-hot de país
- **Preprocesamiento**: StandardScaler
- **Serialización**: joblib

---

## 📜 Licencia

Proyecto académico universitario — ODS 13: Acción por el Clima.
