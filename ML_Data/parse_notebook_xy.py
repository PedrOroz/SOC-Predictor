import json

with open('/home/pedroroz/Proyectos/Proyecto_ODS/ML_Data/ODS.ipynb', 'r') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        if "X =" in source or "X=" in source or "Y =" in source or "Y=" in source or "train_test_split" in source:
            print("----- CELL -----")
            print(source)

