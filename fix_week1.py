import json
import os

base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

week1 = data[0]

# 1. Update markdown content
new_content = week1["contenido"].replace(
    "Python provee la función `open(ruta, modo)` para trabajar con archivos:",
    "Python provee la función `open(ruta, modo, encoding=\"utf-8\")` para trabajar con archivos:\n\n> [!NOTE]\n> Es altamente recomendado siempre usar `encoding=\"utf-8\"` al abrir archivos para evitar problemas de lectura/escritura con tildes (á, é, í) y caracteres especiales (ñ, emojis).\n"
)
new_content = new_content.replace(
    "with open(\"reporte.txt\", \"w\") as archivo:",
    "with open(\"reporte.txt\", \"w\", encoding=\"utf-8\") as archivo:"
)
new_content = new_content.replace(
    "with open(\"reporte.txt\", \"a\") as archivo:",
    "with open(\"reporte.txt\", \"a\", encoding=\"utf-8\") as archivo:"
)

week1["contenido"] = new_content

# 2. Update Q5 objective
q5 = week1["preguntas"][4]
q5["objetivo"] = q5["objetivo"].replace(
    "usar `open` en modo `'a'` (append) para escribir",
    "usar `open` en modo `'a'` (append) y asegurarte de agregar `encoding='utf-8'` para escribir"
)

# 3. Update Q5 test cases
import re
for test in q5["casos_prueba"]:
    # Using regex to insert encoding='utf-8' into open(...)
    # The pattern matches open('filename' or open('filename', 'w'
    # We replace open('file.txt') with open('file.txt', encoding='utf-8')
    # and open('file.txt', 'w') with open('file.txt', 'w', encoding='utf-8')
    input_str = test["input"]
    # Quick replace for the test cases we know
    input_str = input_str.replace("open('test.txt')", "open('test.txt', encoding='utf-8')")
    input_str = input_str.replace("open('test2.txt')", "open('test2.txt', encoding='utf-8')")
    input_str = input_str.replace("open('test3.txt')", "open('test3.txt', encoding='utf-8')")
    input_str = input_str.replace("open('test4.txt')", "open('test4.txt', encoding='utf-8')")
    input_str = input_str.replace("open('t5.txt')", "open('t5.txt', encoding='utf-8')")
    input_str = input_str.replace("open('t6.txt')", "open('t6.txt', encoding='utf-8')")
    input_str = input_str.replace("open('t7.txt', 'w')", "open('t7.txt', 'w', encoding='utf-8')")
    input_str = input_str.replace("open('t7.txt')", "open('t7.txt', encoding='utf-8')")
    input_str = input_str.replace("open('t8.txt')", "open('t8.txt', encoding='utf-8')")
    input_str = input_str.replace("open('t9.txt')", "open('t9.txt', encoding='utf-8')")
    test["input"] = input_str

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Semana 1 actualizada con encoding utf-8.")
