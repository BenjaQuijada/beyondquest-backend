import os
import json
import sys

base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

# Leer JSON
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# The affected weeks are:
# Semana 8 (Threading) -> data[6]
# Semana 9 (PyQt6) -> data[7]
# Semana 15 (Pandas/Numpy) -> data[8]

indices_a_arreglar = [6, 7, 8]

for idx in indices_a_arreglar:
    if idx < len(data):
        # Change ```python to ```py to bypass the InteractiveCodeCell in App.js
        # This will render them as beautiful static code blocks instead of crashing Pyodide
        data[idx]['contenido'] = data[idx]['contenido'].replace("```python\n", "```py\n")

# Escribir
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Celdas ejecutables convertidas a estáticas en semanas 8, 9 y 15.")

sys.path.insert(0, backend_dir)
os.chdir(backend_dir)
import database

if not database.supabase:
    print("No hay supabase.")
else:
    response = database.supabase.table('user_data').select('user_id').execute()
    users = response.data
    evals_str = json.dumps(data, ensure_ascii=False)
    for u in users:
        database.supabase.table('user_data').update({'evaluaciones': evals_str}).eq('user_id', u['user_id']).execute()
    print(f"Sincronizados {len(users)} usuarios.")
