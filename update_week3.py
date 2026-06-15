import json

path = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest\beyondquest-backend\evaluaciones.json"

with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

nuevo_set = {
    "titulo": "Semana 3: Estructuras de Datos Avanzadas",
    "tipo": "Sets",
    "contenido": """
# Semana 3: Estructuras de Datos y Manejo de Información

En programación, organizar la información es tan importante como procesarla. Esta semana profundizaremos en las estructuras de datos que Python nos ofrece para resolver problemas complejos de forma elegante.

---

## 1. Tuplas y *Namedtuples*
Las tuplas son colecciones **inmutables** y ordenadas. Una vez creadas, no pueden ser modificadas. Son más rápidas y seguras que las listas.

**Desempaquetado y Operador `*`:**
Podemos asignar los valores de una tupla a variables individuales en una sola línea.
```python
datos = ("Ana", 25, "Ingeniera", "Santiago")
nombre, edad, *resto = datos

print(nombre) # Ana
print(resto) # ['Ingeniera', 'Santiago']
```

***Namedtuples* (Tuplas Nombradas):**
A veces, recordar el índice de un dato es confuso. Las `namedtuple` nos permiten acceder a los elementos por nombre, como si fueran objetos, pero manteniendo la inmutabilidad.
```python
from collections import namedtuple

# Creamos el 'molde'
Punto = namedtuple("Punto", ["x", "y"])

# Instanciamos
p1 = Punto(10, 20)
print(p1.x) # 10
```

---

## 2. Pilas (*Stacks*) y Colas (*Queues*)
Dependiendo de cómo llega la información, a veces necesitamos procesarla en distinto orden.

***Stacks* (LIFO - Last In, First Out):**
El último en entrar es el primero en salir (como una pila de platos). En Python, usamos listas normales con `append()` para agregar y `pop()` para sacar el último.
```python
pila = []
pila.append("Tarea 1")
pila.append("Tarea 2")
print(pila.pop()) # Saca \"Tarea 2\"
```

**Colas (FIFO - First In, First Out):**
El primero en llegar es el primero en ser atendido (como una fila en el banco). Para esto, las listas son ineficientes. Usamos `deque` de la librería `collections`.
```python
from collections import deque

cola = deque()
cola.append("Cliente 1")
cola.append("Cliente 2")
print(cola.popleft()) # Saca \"Cliente 1\"
```

---

## 3. Diccionarios y *Defaultdicts*
Los diccionarios almacenan pares de `clave: valor`. Son extremadamente rápidos para buscar datos.

**Diccionarios por comprensión:**
Puedes crear diccionarios de forma dinámica y compacta:
```python
cuadrados = {x: x**2 for x in range(1, 4)}
print(cuadrados) # {1: 1, 2: 4, 3: 9}
```

***Defaultdict*:**
Si intentas acceder a una clave que no existe en un dict normal, obtienes un `KeyError`. Un `defaultdict` (de `collections`) asigna un valor por defecto automáticamente si la clave no existe.
```python
from collections import defaultdict

# El valor por defecto será un int (0)
conteo = defaultdict(int)
conteo["manzanas"] += 1 # No lanza error, inicia en 0 y suma 1
print(conteo["manzanas"]) # 1
```

---

## 4. Sets (Conjuntos)
Los *sets* son colecciones sin orden y sin elementos duplicados. Son ideales para operaciones matemáticas de conjuntos.

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B) # Unión: {1, 2, 3, 4, 5, 6}
print(A & B) # Intersección: {3, 4}
print(A - B) # Diferencia (Están en A pero no en B): {1, 2}
print(A ^ B) # Diferencia Simétrica (No están compartidos): {1, 2, 5, 6}
```

---

## 5. Parámetros variables: `*args` y `**kwargs`
¿Qué pasa si quieres crear una función, pero no sabes cuántos parámetros te van a pasar?

`*args` (Argumentos Posicionales): Empaqueta los argumentos extra en una **tupla**.
```python
def sumar_todos(*args):
    # args es una tupla con todos los valores
    return sum(args)

print(sumar_todos(1, 2, 3, 4)) # 10
```

`**kwargs` (Keyword Arguments): Empaqueta los argumentos con nombre en un **diccionario**.
```python
def mostrar_info(**kwargs):
    # kwargs es un diccionario
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

mostrar_info(nombre="Ana", rol="Admin")
```
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. El poder de Namedtuples",
            "objetivo": "Importa `namedtuple` desde `collections`. Crea una namedtuple llamada `Nave` con los campos `'nombre'` y `'modelo'`. Luego, crea una función `crear_flota()` que retorne una instancia de esta tupla con los valores `'Apolo'` y `'Explorador'` respectivamente.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "n = crear_flota(); print(n.nombre, n.modelo, type(n).__name__)",
                    "output": "Apolo Explorador Nave"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Orden de Llegada (Colas)",
            "objetivo": "Crea una función llamada `atender_fila(clientes)`. El parámetro `clientes` será una lista normal de nombres. Dentro de la función, convierte esa lista en un `deque` (no olvides importarlo de `collections`). Simula atender al primer cliente usando el método adecuado y retorna el nombre del cliente atendido.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(atender_fila(['Juan', 'Ana', 'Pedro']))",
                    "output": "Juan"
                },
                {
                    "input": "print(atender_fila(['Zoe']))",
                    "output": "Zoe"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Conteo a Prueba de Fallos (Defaultdict)",
            "objetivo": "Importa `defaultdict` de `collections`. Crea una función `contar_letras(palabra)` que reciba un string. Usando un `defaultdict(int)`, cuenta cuántas veces aparece cada letra en la palabra. Retorna el diccionario (o defaultdict) resultante.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "res = contar_letras('banana'); print(res['a'], res['n'], res['b'])",
                    "output": "3 2 1"
                },
                {
                    "input": "res = contar_letras('xyz'); print(res['x'], res['z'], res['w'])",
                    "output": "1 1 0"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Operaciones de Conjuntos",
            "objetivo": "Crea una función llamada `analizar_permisos(grupo_a, grupo_b)`. Recibirás dos listas de permisos. Conviértelas a `set`. La función debe retornar una tupla con dos elementos: (1) un set con los permisos que tienen **ambos** grupos (intersección), y (2) un set con los permisos que **solo tiene el grupo A** (diferencia).",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "inter, diff = analizar_permisos(['leer', 'escribir'], ['leer', 'borrar']); print(sorted(list(inter)), sorted(list(diff)))",
                    "output": "['leer'] ['escribir']"
                },
                {
                    "input": "inter, diff = analizar_permisos(['admin'], ['user']); print(sorted(list(inter)), sorted(list(diff)))",
                    "output": "[] ['admin']"
                }
            ]
        },
        {
            "id": 5,
            "titulo": "5. Argumentos Flexibles (*args)",
            "objetivo": "Crea una función llamada `multiplicar_todos(*args)`. Esta función debe recibir cualquier cantidad de números como parámetros posicionales. Si no recibe argumentos, debe retornar `1`. Si recibe argumentos, debe multiplicarlos todos entre sí y retornar el resultado final.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(multiplicar_todos(2, 3, 4))",
                    "output": "24"
                },
                {
                    "input": "print(multiplicar_todos(5, 5))",
                    "output": "25"
                },
                {
                    "input": "print(multiplicar_todos(10))",
                    "output": "10"
                },
                {
                    "input": "print(multiplicar_todos())",
                    "output": "1"
                }
            ]
        }
    ]
}

# Update the third element (index 2)
if len(data) >= 3:
    data[2] = nuevo_set
else:
    data.append(nuevo_set)

with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Week 3 fully rewritten with all topics covered.")
