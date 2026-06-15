import json
import os

path = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest\beyondquest-backend\evaluaciones.json"

with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

nuevo_set = {
    "titulo": "Semana 3: Estructuras de Datos",
    "tipo": "Sets",
    "contenido": """
# Semana 3: Organizando la Información (Estructuras de Datos)

En la programación real no trabajamos con un solo número o un solo texto, trabajamos con miles de datos al mismo tiempo. Para manejar esta información de forma eficiente, Python nos ofrece cuatro estructuras de datos principales. Cada una tiene su propósito.

---

## 1. Listas (`list`)
Las listas son como cajas donde puedes guardar datos en un orden específico. Son **mutables**, lo que significa que puedes agregar, quitar o cambiar los elementos una vez creada la lista.

```python
# Creando una lista
usuarios = ["Ana", "Pedro", "Juan"]

# Agregando un elemento al final
usuarios.append("Maria")

# Modificando el primer elemento (índice 0)
usuarios[0] = "Ana Maria"

print(usuarios) # Output: ['Ana Maria', 'Pedro', 'Juan', 'Maria']
```

## 2. Tuplas (`tuple`)
Las tuplas son idénticas a las listas, con una gran diferencia: son **inmutables**. Una vez que creas una tupla, no puedes agregar, quitar ni modificar sus elementos. Se usan para datos que no deberían cambiar nunca, como coordenadas o configuraciones fijas.

```python
# Creando una tupla (usamos paréntesis en lugar de corchetes)
coordenadas_oficina = (-33.45, -70.66)

# Si intentas hacer esto, Python lanzará un error:
# coordenadas_oficina[0] = -33.00

# Lo que sí puedes hacer es \"desempaquetar\" los valores:
latitud, longitud = coordenadas_oficina
print(f"Lat: {latitud}, Lon: {longitud}")
```

## 3. Diccionarios (`dict`)
Los diccionarios no guardan los datos en orden numérico (0, 1, 2...). En su lugar, usan un sistema de **clave-valor**. Son ideales cuando quieres buscar información a partir de un nombre o un ID.

```python
# Creando un diccionario
configuracion = {
    "tema": "oscuro",
    "idioma": "es",
    "notificaciones": True
}

# Accediendo a un valor usando su clave
print(configuracion["idioma"]) # Output: es

# Agregando una nueva clave o modificando una existente
configuracion["volumen"] = 80
configuracion["tema"] = "claro"
```

## 4. Sets (Conjuntos) (`set`)
Los sets son colecciones **sin orden** y **sin elementos duplicados**. Son extremadamente rápidos para buscar si un elemento existe dentro de ellos y para hacer operaciones matemáticas de conjuntos (unión, intersección).

```python
# Creando un set
etiquetas = {"urgente", "bug", "frontend", "bug"}

# Como no permite duplicados, el segundo \"bug\" desaparece
print(etiquetas) # Output: {'urgente', 'frontend', 'bug'}

# Podemos agregar y eliminar
etiquetas.add("backend")
etiquetas.remove("urgente")
```

Una de las utilidades más comunes de un set es eliminar duplicados de una lista:
```python
numeros_repetidos = [1, 2, 2, 3, 4, 4, 4, 5]
numeros_unicos = list(set(numeros_repetidos))
print(numeros_unicos) # Output: [1, 2, 3, 4, 5]
```
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Modificando Listas",
            "objetivo": "Crea una función llamada `actualizar_inventario(inventario, nuevo_item)`. La función recibirá una lista `inventario` y un string `nuevo_item`. Debes agregar el `nuevo_item` al final de la lista y luego retornar la lista modificada.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(actualizar_inventario(['Manzana', 'Pera'], 'Plátano'))",
                    "output": "['Manzana', 'Pera', 'Plátano']"
                },
                {
                    "input": "print(actualizar_inventario([], 'Laptop'))",
                    "output": "['Laptop']"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Desempaquetando Tuplas",
            "objetivo": "Crea una función llamada `formatear_coordenada(coordenada)`. Recibirá una tupla con dos números `(x, y)`. La función debe retornar un string exactamente con este formato: `'X: [x], Y: [y]'`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(formatear_coordenada((10, 20)))",
                    "output": "X: 10, Y: 20"
                },
                {
                    "input": "print(formatear_coordenada((-5.5, 3.14)))",
                    "output": "X: -5.5, Y: 3.14"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Actualizando Diccionarios",
            "objetivo": "Crea una función `cambiar_contrasena(usuario, nueva_clave)`. Recibirás un diccionario `usuario` que ya tiene una clave `'password'`. Tu función debe cambiar el valor de `'password'` por la `nueva_clave` y luego retornar el diccionario entero.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(cambiar_contrasena({'nombre': 'Ana', 'password': '123'}, 'admin123'))",
                    "output": "{'nombre': 'Ana', 'password': 'admin123'}"
                },
                {
                    "input": "print(cambiar_contrasena({'password': ''}, 'secreta'))",
                    "output": "{'password': 'secreta'}"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Eliminando Duplicados con Sets",
            "objetivo": "Crea una función llamada `limpiar_duplicados(lista)`. Recibirá una lista con varios elementos repetidos. Usando un Set, elimina los duplicados y retorna la colección convertida nuevamente en una lista ordenada. Puedes usar la función integrada `sorted()` para devolver la lista ordenada.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(limpiar_duplicados([5, 1, 2, 2, 3, 5, 4, 1]))",
                    "output": "[1, 2, 3, 4, 5]"
                },
                {
                    "input": "print(limpiar_duplicados(['c', 'a', 'b', 'a', 'c']))",
                    "output": "['a', 'b', 'c']"
                }
            ]
        }
    ]
}

# Add week 3 if it doesn't exist
if len(data) == 2:
    data.append(nuevo_set)
else:
    data[2] = nuevo_set

with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)
