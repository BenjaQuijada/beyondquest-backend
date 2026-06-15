import os
import json
import sys

base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

# Leer JSON
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# === SET SEMANA 15 ===
set_semana15 = {
    "titulo": "Semana 15: Tópicos Avanzados",
    "tipo": "Sets",
    "contenido": """
# Semana 15: Herramientas de Nivel Profesional

Has superado los fundamentos. Para este cierre magistral veremos cuatro tópicos avanzados que utilizan los ingenieros de software y científicos de datos todos los días en la vida real.

---

## 1. Expresiones Regulares (Regex)
Las expresiones regulares son "patrones mágicos" que te permiten buscar, validar o extraer texto específico dentro de grandes cantidades de datos. En Python se utiliza el módulo nativo `re`.

```python
import re

texto = "Mi correo es usuario@mail.com y el tuyo admin@empresa.org"
# Buscamos el patrón: [letras/números] @ [letras/números] . [letras]
correos = re.findall(r"[\w\.-]+@[\w\.-]+\.\w+", texto)
print(correos) # ['usuario@mail.com', 'admin@empresa.org']
```
- `re.match()`: Revisa si el texto *comienza* cumpliendo el patrón.
- `re.search()`: Busca la primera aparición en cualquier parte del texto.
- `re.sub()`: Reemplaza las apariciones por otro texto.

---

## 2. Grafos y Representación
Un grafo es una estructura de datos matemática formada por **Nodos** (vértices) conectados por **Aristas** (caminos). Sirve para representar amistades en Facebook, rutas de Google Maps o conexiones de servidores.

La forma más común y rápida de representarlos en Python es mediante **Listas de Adyacencia** usando diccionarios:

```python
# Un diccionario donde la clave es el nodo y el valor es la lista de vecinos
grafo_amistades = {
    "Ana": ["Juan", "Pedro"],
    "Juan": ["Ana", "Maria"],
    "Pedro": ["Ana"],
    "Maria": ["Juan"]
}
print(f"Los amigos de Juan son: {grafo_amistades['Juan']}")
```

---

## 3. Algoritmos de Búsqueda (BFS y DFS)
Teniendo un grafo, necesitamos algoritmos para explorarlo.
1. **BFS (Búsqueda en Anchura):** Explora por "anillos". Primero los vecinos directos, luego los vecinos de los vecinos. Utiliza una **Cola (Queue)**. Útil para buscar el "camino más corto".
2. **DFS (Búsqueda en Profundidad):** Explora hasta el fondo de un camino antes de regresar. Utiliza una **Pila (Stack)** o recursión. Útil para resolver laberintos.

```python
# BFS Básico
from collections import deque
def bfs(grafo, inicio):
    visitados = []
    cola = deque([inicio])
    
    while cola:
        nodo = cola.popleft() # Sacamos el primero (Queue/BFS)
        if nodo not in visitados:
            visitados.append(nodo)
            cola.extend(grafo[nodo])
            
    return visitados
```

---

## 4. Ciencia de Datos: NumPy y Pandas
Python es el rey del análisis de datos. 
- **NumPy:** Permite manejar Arrays multidimensionales gigantescos. Es miles de veces más rápido que las listas de Python gracias al `Broadcasting` (matemática directa).
- **Pandas:** Permite manejar hojas de cálculo o tablas llamadas `DataFrames`.

```python
import numpy as np
import pandas as pd

# 1. NumPy Broadcasting (Multiplicar cada elemento sin ciclo for)
arreglo = np.array([1, 2, 3])
print(arreglo * 10) # Output: [10 20 30]

# 2. Pandas DataFrame (Tablas)
diccionario = {
    "Nombre": ["Ana", "Pedro", "Juan"],
    "Edad": [25, 30, 22]
}
df = pd.DataFrame(diccionario)
print(df) # Imprime una tabla alineada perfecta
```
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. El Vigilante de Emails",
            "objetivo": "Importa el módulo `re`. Escribe la función `validar_email(correo)`. Debe usar `re.match` o `re.search` con el patrón `r\"^[\w\.-]+@[\w\.-]+\.\w+$\"` para validar el correo entregado. Si es válido, la función debe retornar `True`, y si no, `False`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(validar_email('alumno@uc.cl'))",
                    "output": "True"
                },
                {
                    "input": "print(validar_email('alumnouc.cl'))",
                    "output": "False"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Trazando el Mapa (Grafos)",
            "objetivo": "Crea la función `crear_grafo()`. Dentro, crea y retorna un diccionario que represente un grafo de ciudades usando 'Listas de Adyacencia'. \nLas conexiones son:\n- `'Santiago'` conecta con `'Valparaiso'` y `'Rancagua'`.\n- `'Valparaiso'` conecta con `'Santiago'`.\n- `'Rancagua'` conecta con `'Santiago'`.\nUsa strings exactos y listas.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "g = crear_grafo(); print(sorted(g['Santiago']), sorted(g['Valparaiso']))",
                    "output": "['Rancagua', 'Valparaiso'] ['Santiago']"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Explorador de Laberintos (DFS)",
            "objetivo": "Escribe una función `dfs_iterativo(grafo, inicio)` que implemente el algoritmo de Búsqueda en Profundidad usando una lista como Pila (`pop()`). El grafo recibido es un diccionario de listas de adyacencia. Tu algoritmo debe devolver la lista de nodos `visitados` en el orden en que los descubre.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "grafo = {'A':['B','C'], 'B':['D'], 'C':[], 'D':[]}; res = dfs_iterativo(grafo, 'A'); print(res)",
                    "output": "['A', 'C', 'B', 'D']"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Multiplicación Masiva (NumPy)",
            "objetivo": "Importa `numpy as np`. Crea la función `potenciar_arreglo(lista_normal)`. Esta función debe convertir la lista nativa de Python que reciba en un `np.array`, elevar todos los elementos de ese array al **cuadrado** usando el operador `**` directamente sobre el array (magia del Broadcasting), y luego retornar ese nuevo array.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "res = potenciar_arreglo([1, 2, 3, 4]); print(res.tolist())",
                    "output": "[1, 4, 9, 16]"
                }
            ]
        },
        {
            "id": 5,
            "titulo": "5. El Contador de Datos (Pandas)",
            "objetivo": "Importa `pandas as pd`. Crea la función `crear_tabla(diccionario)`. La función recibirá un diccionario normal. Debes transformarlo en un `DataFrame` de Pandas y retornarlo directamente. Tu función no debe imprimir nada, solo retornar la tabla `df`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "res = crear_tabla({'x':[1,2], 'y':[3,4]}); print(res.shape)",
                    "output": "(2, 2)"
                }
            ]
        }
    ]
}

data.append(set_semana15)

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Semana 15 agregada.")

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
