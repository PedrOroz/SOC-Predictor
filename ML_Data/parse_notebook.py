import json

with open('/home/pedroroz/Proyectos/Proyecto_ODS/ML_Data/ODS.ipynb', 'r') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        if "StandardScaler" in source or "joblib" in source or "fit" in source or "modelo_soc_final.joblib" in source or "XGBRegressor" in source:
            print("----- CELL -----")
            print(source)

