import json

with open('/home/pedroroz/Proyectos/Proyecto_ODS/ML_Data/ODS.ipynb', 'r') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        if "Y_log" in source:
            print("----- CELL -----")
            print(source)

