import json
import os

path = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest\beyondquest-backend\evaluaciones.json"

with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

w2 = data[1]
w2['contenido'] = w2['contenido'].replace(
    "# main.py\nimport armamento\n\nprint(armamento.disparar()) # Llama a la función del módulo",
    "# Preparamos el archivo armamento.py para que el ejemplo funcione\nwith open(\"armamento.py\", \"w\", encoding=\"utf-8\") as f:\n    f.write(\"def disparar():\\n    return '¡Pium Pium!'\")\n\n# main.py\nimport armamento\n\nprint(armamento.disparar()) # Llama a la función del módulo"
)

w2['contenido'] = w2['contenido'].replace(
    "from armamento import disparar\n\nprint(disparar()) # Ahora no necesitas escribir 'armamento.'",
    "# Preparamos el archivo armamento.py para que el ejemplo funcione\nwith open(\"armamento.py\", \"w\", encoding=\"utf-8\") as f:\n    f.write(\"def disparar():\\n    return '¡Pium Pium!'\")\n\nfrom armamento import disparar\n\nprint(disparar()) # Ahora no necesitas escribir 'armamento.'"
)

with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("evaluaciones.json updated successfully.")
