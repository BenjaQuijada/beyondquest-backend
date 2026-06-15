import os
import shutil
import json
import sys

# Paths
base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
img_src_dir = os.path.join(base_dir, "contenidos", "semana-06-excepciones_iterables_e_iteradores", "img")
frontend_public_dir = os.path.join(base_dir, "beyondquest-frontend", "public", "contenidos_img", "semana6")
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

# 1. Copiar imágenes
print("Copiando imágenes para semana 6...")
os.makedirs(frontend_public_dir, exist_ok=True)
for filename in os.listdir(img_src_dir):
    src_file = os.path.join(img_src_dir, filename)
    dst_file = os.path.join(frontend_public_dir, filename)
    if os.path.isfile(src_file):
        shutil.copy2(src_file, dst_file)

# 2. Leer JSON
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

nuevo_set = {
    "titulo": "Semana 6: Excepciones e Iterables",
    "tipo": "Sets",
    "contenido": """
# Semana 6: Errores, Generadores y Nodos

Cuando los programas crecen, suceden cosas inesperadas. Aprenderemos a manejar esos errores elegantemente, a optimizar la memoria con iteradores y a construir nuestras propias estructuras de datos desde cero.

---

## 1. Excepciones: Cuando las cosas salen mal
Un error de sintaxis ocurre cuando escribes mal el código. Una **excepción** ocurre durante la ejecución (en tiempo de ejecución) cuando algo lógicamente imposible sucede (ej. dividir por cero, abrir un archivo que no existe).

![Jerarquía de Excepciones](/contenidos_img/semana6/jerarquia-excepciones.png)

Python nos permite atrapar estos errores con el bloque `try-except`, evitando que nuestro programa "crashee".

```python
try:
    resultado = 10 / 0
except ZeroDivisionError:
    resultado = "No se puede dividir por cero"
print(resultado)
```

### El Flujo Completo: `try`, `except`, `else`, `finally`
- `try`: Intenta ejecutar este bloque.
- `except`: Si ocurre un error, haz esto.
- `else`: Si **NO** hubo error, haz esto.
- `finally`: Pase lo que pase (haya error o no), **siempre** ejecuta esto al final.

---

## 2. Levantando Excepciones (`raise`)
Tú también puedes (y debes) provocar errores intencionales cuando el usuario de tu código hace algo indebido.

```python
def registrar_edad(edad):
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
    return "Edad registrada"

# registrar_edad(-5) # Esto lanzará un Error en rojo
```

---

## 3. Iterables y Generadores
Un **Iterable** es cualquier objeto sobre el que puedes hacer un ciclo `for` (como listas, strings o diccionarios).
Sin embargo, las listas guardan todos sus datos en la memoria RAM. ¿Qué pasa si tienes una lista de 1 billón de números? Tu computador colapsa.

Para eso existen los **Generadores**. Usan la palabra clave `yield` en lugar de `return`. Un generador produce **un valor a la vez**, pausando su ejecución, ahorrando muchísima memoria.

```python
def generador_infinito():
    numero = 0
    while True:
        yield numero
        numero += 1

gen = generador_infinito()
print(next(gen)) # 0
print(next(gen)) # 1
# y así hasta el infinito sin colapsar la RAM
```

---

## 4. Listas Ligadas (Linked Lists)
En Python, una lista normal `[]` guarda los elementos ordenados en bloques continuos de memoria. En una **Lista Ligada**, los elementos pueden estar en cualquier parte de la memoria, porque cada elemento (llamado **Nodo**) tiene dos cosas:
1. Su valor.
2. Un "puntero" (referencia) al siguiente nodo.

![Estructura de un Nodo](/contenidos_img/semana6/node.png)

![Lista Ligada Completa](/contenidos_img/semana6/linkedlist.png)

Para construir una, solo necesitamos definir la clase Nodo y enlazarlos manualmente:
```python
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None

nodo1 = Nodo(10)
nodo2 = Nodo(20)
nodo1.siguiente = nodo2 # ¡Enlazados!
```
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Atrápalo si puedes",
            "objetivo": "Crea una función `dividir_seguro(a, b)`. Debes usar un bloque `try...except`. Si ocurre un `ZeroDivisionError`, la función debe retornar el string `'Error: División por cero'`. Si ocurre un `TypeError` (al intentar dividir letras, por ejemplo), debe retornar `'Error: Tipos inválidos'`. Si no hay error, retorna el resultado de la división.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(dividir_seguro(10, 2))",
                    "output": "5.0"
                },
                {
                    "input": "print(dividir_seguro(10, 0))",
                    "output": "Error: División por cero"
                },
                {
                    "input": "print(dividir_seguro(10, 'a'))",
                    "output": "Error: Tipos inválidos"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Lanzando Excepciones (raise)",
            "objetivo": "Crea una función `procesar_pago(monto)`. Si el `monto` es menor o igual a 0, debes levantar (**raise**) un `ValueError` con el mensaje exacto `'Monto inválido'`. Si es mayor a 0, retorna `'Pago procesado'`. (Deja que el error bloquee el programa, no uses try/except aquí).",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(procesar_pago(5000))",
                    "output": "Pago procesado"
                },
                {
                    "input": "try: procesar_pago(-100)\nexcept ValueError as e: print(e)",
                    "output": "Monto inválido"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Cosechando Memoria con yield",
            "objetivo": "Crea una función generadora llamada `pares_hasta(limite)`. Debe usar un ciclo y la palabra clave `yield` para producir todos los números pares **menores o iguales** al límite. Luego, crea un ciclo for (fuera de la función) que imprima cada número del generador si el límite es 6.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "for n in pares_hasta(6): print(n)",
                    "output": "0\\n2\\n4\\n6"
                },
                {
                    "input": "print(type(pares_hasta(10)).__name__)",
                    "output": "generator"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Creando Nodos",
            "objetivo": "Crea la clase `Nodo`. Su constructor debe recibir un `valor` y asignar `self.valor = valor` y `self.siguiente = None`. Luego, crea una función `enlazar_nodos()` que instancie tres nodos (con valores 1, 2 y 3 respectivamente), los enlace secuencialmente (el 1 apunta al 2, el 2 apunta al 3), y retorne el nodo número 1.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "cabeza = enlazar_nodos(); print(cabeza.valor, cabeza.siguiente.valor, cabeza.siguiente.siguiente.valor)",
                    "output": "1 2 3"
                }
            ]
        }
    ]
}

# Add or replace week 6
if len(data) >= 5:
    data[4] = nuevo_set
else:
    data.append(nuevo_set)

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Semana 6 creada.")

# 3. Ejecutar sync
print("Sincronizando con Supabase...")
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
