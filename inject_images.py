import os
import shutil
import json
import sys

# Paths
base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
img_src_dir = os.path.join(base_dir, "contenidos", "semana-04-oop_avanzado", "img")
frontend_public_dir = os.path.join(base_dir, "beyondquest-frontend", "public", "contenidos_img", "semana4")
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

# 1. Copiar imágenes
print("Creando carpeta en el frontend y copiando imágenes...")
os.makedirs(frontend_public_dir, exist_ok=True)
for filename in os.listdir(img_src_dir):
    src_file = os.path.join(img_src_dir, filename)
    dst_file = os.path.join(frontend_public_dir, filename)
    if os.path.isfile(src_file):
        shutil.copy2(src_file, dst_file)
print("Imágenes copiadas exitosamente.")

# 2. Actualizar evaluaciones.json
print("Actualizando evaluaciones.json...")
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Week 4 is data[3]
w4 = data[3]

# Insert image for Multiherencia
old_multiherencia_text = "--- \n\n## 3. Multiherencia y MRO"
new_multiherencia_text = "--- \n\n## 3. Multiherencia y MRO\n\n![Diagrama Multiherencia](/contenidos_img/semana4/diagrama_multiherencia.jpeg)\n"
w4['contenido'] = w4['contenido'].replace(old_multiherencia_text, new_multiherencia_text)

# Insert image for Diagrama de Clases
old_uml_text = "6. Diagrama de Clases (UML)\nAntes de programar toda esta complejidad, es vital **diseñar**. El Diagrama de Clases UML es un estándar visual para planificar tu arquitectura. Define cajas con 3 secciones: Nombre de la clase, Atributos y Métodos. Luego se conectan con flechas para indicar herencia o composición. ¡Recuerda siempre diagramar antes de teclear!"

new_uml_text = "6. Diagrama de Clases (UML)\nAntes de programar toda esta complejidad, es vital **diseñar**. El Diagrama de Clases UML es un estándar visual para planificar tu arquitectura. Define cajas con 3 secciones: Nombre de la clase, Atributos y Métodos. Luego se conectan con flechas para indicar herencia o composición. ¡Recuerda siempre diagramar antes de teclear!\n\n![Ejemplo de Diagrama UML](/contenidos_img/semana4/UML_class_ejemplo.png)"

w4['contenido'] = w4['contenido'].replace(old_uml_text, new_uml_text)

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)
print("evaluaciones.json actualizado.")

# 3. Ejecutar sync
print("Sincronizando con Supabase...")
sys.path.insert(0, backend_dir)
# Change cwd to backend so database.py finds the .env correctly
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
    print(f"Sincronizados {len(users)} usuarios en Supabase.")
