import joblib
import numpy as np
import pandas as pd

# 1. Cargar el modelo
data = joblib.load('/home/pedroroz/Proyectos/Proyecto_ODS/ML_Data/modelo_soc_final.joblib')
model = data['modelo']
scaler = data['escalador']
columns = data['columnas_x']

print("=== COLUMNAS DEL MODELO ===")
print(columns)
print(f"\nTotal columnas: {len(columns)}")

# 2. Cargar el dataset
df = pd.read_csv('/home/pedroroz/Proyectos/Proyecto_ODS/ML_Data/SOC_estimates_LatinAmerica.csv')
print("\n=== COLUMNAS DEL CSV ===")
print(df.columns.tolist())
print(f"\n=== ESTADÍSTICAS DE soil_organic_carbon_stocks ===")
print(df['soil_organic_carbon_stocks'].describe())

print(f"\n=== ESTADÍSTICAS DE bulk_density ===")
print(df['bulk_density'].describe())

print(f"\n=== ESTADÍSTICAS DE latitude ===")
print(df['latitude'].describe())

print(f"\n=== ESTADÍSTICAS DE longitude ===")
print(df['longitude'].describe())

# 3. Verificar la media y std del scaler
print(f"\n=== SCALER: mean_ (primeros 5) ===")
print(scaler.mean_[:5])
print(f"\n=== SCALER: scale_ (primeros 5) ===")
print(scaler.scale_[:5])

# 4. Simular una predicción con un punto real del dataset
row = df.iloc[0]
print(f"\n=== PUNTO DE PRUEBA ===")
print(f"País: {row['country']}, lat: {row['latitude']}, lon: {row['longitude']}")
print(f"bulk_density: {row['bulk_density']}")
print(f"SOC real: {row['soil_organic_carbon_stocks']}")

# Construir features como lo haría el enrichment_service
df_encoded = pd.get_dummies(df, columns=['country'])
country_cols_in_model = [c for c in columns if c.startswith('country_')]

feature_values = []
for col in columns:
    if col == 'latitude':
        feature_values.append(row['latitude'])
    elif col == 'longitude':
        feature_values.append(row['longitude'])
    elif col == 'bulk_density':
        feature_values.append(row['bulk_density'])
    elif col.startswith('country_'):
        country_name = col.replace('country_', '')
        feature_values.append(1.0 if country_name == row['country'] else 0.0)
    else:
        feature_values.append(0.0)

feature_array = np.array(feature_values).reshape(1, -1)
print(f"\n=== FEATURE VECTOR (raw, primeros 5) ===")
print(feature_array[0][:5])

# 5. Escalar
scaled = scaler.transform(feature_array)
print(f"\n=== SCALED FEATURES (primeros 5) ===")
print(scaled[0][:5])

# 6. Predecir
raw_pred = model.predict(scaled)
print(f"\n=== RAW PREDICTION (log-space) ===")
print(f"raw_pred[0] = {raw_pred[0]}")

# 7. Invertir log
soc_expm1 = float(np.expm1(raw_pred[0]))
print(f"\n=== AFTER expm1 (original scale) ===")
print(f"soc_expm1 = {soc_expm1}")
print(f"SOC real = {row['soil_organic_carbon_stocks']}")

# 8. Verificar la Y_log (como se entreno)
Y = df['soil_organic_carbon_stocks']
Y_log = np.log1p(Y)
print(f"\n=== ESTADÍSTICAS DE Y_log (lo que predice el modelo) ===")
print(Y_log.describe())
print(f"\n=== Rango de Y original ===")
print(f"min={Y.min()}, max={Y.max()}, mean={Y.mean()}")

# 9. Ahora simular exactamente lo que hace el backend
# Con el MISMO punto, que pasaría si NO usamos expm1
print(f"\n=== SIN expm1 (como estaba antes) ===")
print(f"raw = {raw_pred[0]} --> Nivel: {'bajo' if raw_pred[0] < 10 else 'medio' if raw_pred[0] < 30 else 'alto'}")
print(f"\n=== CON expm1 (como está ahora) ===")
print(f"expm1 = {soc_expm1} --> Nivel: {'bajo' if soc_expm1 < 10 else 'medio' if soc_expm1 < 30 else 'alto'}")
