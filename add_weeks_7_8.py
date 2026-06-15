import os
import shutil
import json
import sys

# Paths
base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
frontend_public_dir7 = os.path.join(base_dir, "beyondquest-frontend", "public", "contenidos_img", "semana7")
img_src_dir7 = os.path.join(base_dir, "contenidos", "semana-07-programacion_funcional", "img")
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

# 1. Copiar imágenes Semana 7
print("Copiando imágenes para semana 7...")
os.makedirs(frontend_public_dir7, exist_ok=True)
if os.path.isdir(img_src_dir7):
    for filename in os.listdir(img_src_dir7):
        src_file = os.path.join(img_src_dir7, filename)
        dst_file = os.path.join(frontend_public_dir7, filename)
        if os.path.isfile(src_file):
            shutil.copy2(src_file, dst_file)

# 2. Leer JSON
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# === SET SEMANA 7 ===
set_semana7 = {
    "titulo": "Semana 7: Programación Funcional",
    "tipo": "Sets",
    "contenido": """
# Semana 7: El Paradigma Funcional

La programación funcional es un estilo de programación donde evaluamos expresiones en lugar de ejecutar comandos. Nos enfocamos en *qué* queremos hacer, delegando el *cómo* a funciones internas de Python.

---

## 1. Funciones Puras e Inmutabilidad
Una función pura es aquella que **siempre** retorna el mismo resultado para los mismos argumentos, y **no modifica** el estado externo (sin efectos secundarios o *side-effects*). En este paradigma, preferimos no modificar listas existentes, sino crear listas nuevas.

![Pureza de Funciones](/contenidos_img/semana7/pureza.png)

---

## 2. Map, Filter y Funciones Lambda
Son las estrellas de la programación funcional. Para usarlas eficientemente, nos apoyamos en funciones anónimas (`lambda`), que son funciones de una sola línea.

`map(funcion, iterable)`: Transforma cada elemento aplicando la función.
![Funcionamiento de Map](/contenidos_img/semana7/map.png)

```python
numeros = [1, 2, 3, 4]
# Usamos lambda x: x * 10
multiplicados = list(map(lambda x: x * 10, numeros))
print(multiplicados) # [10, 20, 30, 40]
```

`filter(funcion, iterable)`: Conserva solo los elementos donde la función retorne `True`.
```python
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(pares) # [2, 4]
```

---

## 3. Reduce
Requiere importarse desde `functools`. A diferencia de map que retorna múltiples valores, `reduce` toma dos valores, los combina, toma el resultado, lo combina con el siguiente, y "reduce" todo a un **único valor final**.

![Funcionamiento de Reduce](/contenidos_img/semana7/reduce.png)

```python
from functools import reduce

# Suma acumulativa
suma_total = reduce(lambda acumulador, valor: acumulador + valor, numeros)
print(suma_total) # 10
```

---

## 4. Funciones Útiles sobre Iterables
Python trae utilidades nativas súper rápidas:
- `zip(listaA, listaB)`: Une elementos uno a uno como el cierre de un pantalón, creando tuplas `(a, b)`.
- `enumerate(lista)`: Te da acceso automático al índice y al valor de un ciclo for `for indice, valor in enumerate(lista):`.
- `all(iterable)`: Retorna True solo si **TODOS** los elementos son verdaderos.
- `any(iterable)`: Retorna True si **AL MENOS UN** elemento es verdadero.
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Filtrando lo indeseado",
            "objetivo": "Crea una función `obtener_impares(numeros)`. Usando `filter` y una función `lambda`, retorna una **lista** con los números que NO sean divisibles por 2 (impares).",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(obtener_impares([1, 2, 3, 4, 5]))",
                    "output": "[1, 3, 5]"
                },
                {
                    "input": "print(obtener_impares([2, 4, 6]))",
                    "output": "[]"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Mapeando la realidad",
            "objetivo": "Crea una función `cuadrados(numeros)`. Usando `map` y una `lambda`, retorna una **lista** donde cada número haya sido elevado a la potencia de 2.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(cuadrados([2, 4, 5]))",
                    "output": "[4, 16, 25]"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Reduciendo a lo esencial",
            "objetivo": "Crea una función `multiplicar_todo(numeros)`. Importa `reduce` desde `functools`. Usa `reduce` y una `lambda` para multiplicar todos los elementos de la lista consecutivamente. Retorna el número final.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(multiplicar_todo([2, 3, 4]))",
                    "output": "24"
                },
                {
                    "input": "print(multiplicar_todo([10, 5]))",
                    "output": "50"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. El poder del Zip",
            "objetivo": "Crea una función `crear_diccionario(claves, valores)`. Usa la función `zip` para emparejar ambas listas, y convierte el resultado directamente a un diccionario usando `dict()`. Retorna el diccionario.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(crear_diccionario(['a', 'b'], [1, 2]))",
                    "output": "{'a': 1, 'b': 2}"
                }
            ]
        },
        {
            "id": 5,
            "titulo": "5. Todo o Nada",
            "objetivo": "Crea una función `todos_positivos(numeros)`. Usa la función nativa `all()` junto con una comprensión de generadores (o un map) para verificar si **todos** los elementos de la lista son estrictamente mayores a cero. Retorna True o False.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(todos_positivos([1, 5, 8]))",
                    "output": "True"
                },
                {
                    "input": "print(todos_positivos([2, -1, 4]))",
                    "output": "False"
                }
            ]
        }
    ]
}


# === SET SEMANA 8 ===
set_semana8 = {
    "titulo": "Semana 8: Threading y Concurrencia",
    "tipo": "Sets",
    "contenido": """
# Semana 8: Threading (Hilos de Ejecución)

A veces necesitas que tu programa haga varias cosas al mismo tiempo (ej. descargar un archivo en el fondo mientras el usuario interactúa con la interfaz). Para esto usamos **Threading**.

---

## 1. Concurrencia básica: `Thread`
Por defecto, el código de Python corre en un único "hilo" principal (`MainThread`). Si una línea demora mucho, bloquea todo lo que viene después.
Con el módulo `threading`, podemos lanzar misiones secundarias.

```python
import threading
import time

def mision():
    time.sleep(2)
    print("Misión cumplida")

# 1. Crear el hilo, indicando la función como 'target' (SIN paréntesis)
hilo = threading.Thread(target=mision)

# 2. Iniciar el hilo
hilo.start()

print("El programa principal continúa...")
# Output:
# El programa principal continúa...
# (2 segundos después)
# Misión cumplida
```

Si la función requiere argumentos, se los pasamos en la tupla `args=()`.
`threading.Thread(target=saludar, args=("Ana",))`

---

## 2. Esperando a los hilos: `join()`
Si el hilo principal (`MainThread`) termina, y necesitas que espere obligatoriamente a que un hilo secundario termine antes de cerrar el programa o continuar, usamos `join()`.

```python
hilo.start()
hilo.join() # El hilo principal se pausa aquí hasta que 'hilo' acabe.
print("Esto se imprimirá después de la misión")
```

---

## 3. Condiciones de Carrera y el `Lock`
¿Qué pasa si dos hilos intentan modificar la misma variable al mismo tiempo? (ej. restar saldo bancario). Se produce una "Condición de Carrera" y los datos se corrompen.
Para evitarlo, usamos un **candado** (`Lock`). Cuando un hilo toma el candado, ningún otro hilo puede entrar a esa sección de código hasta que el primero lo suelte.

```python
candado = threading.Lock()
saldo = 100

def retirar(monto):
    global saldo
    with candado: # Toma el candado automáticamente y lo suelta al terminar
        nuevo_saldo = saldo - monto
        time.sleep(0.1) # Simulamos latencia
        saldo = nuevo_saldo
```

---

## 4. Señales: `Event`
A veces un hilo necesita esperar a que *ocurra algo* en el hilo principal antes de actuar. Para eso sirven las señales (`Event`).

```python
bandera = threading.Event()

def corredor():
    print("Esperando la señal...")
    bandera.wait() # Se pausa hasta que bandera sea True
    print("¡Corriendo!")

# En el hilo principal:
# bandera.set() # Cambia a True y destraba al hilo pausado
```
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Lanzando un Hilo",
            "objetivo": "Crea una función llamada `lanzar_tarea()`. Adentro, importa el módulo `threading`. Crea un hilo que tenga como `target` a la función `print` y pásale como `args` la tupla `('Ejecutando en hilo', )`. Inicia el hilo usando `start()`. No es necesario que retornes nada.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "lanzar_tarea()",
                    "output": "Ejecutando en hilo"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Esperando a los rezagados",
            "objetivo": "Crea una función `ejecutar_y_esperar()`. Instancia un hilo `h` apuntando a cualquier función simple (ej. una lambda que haga un `print('X')`, o usa una función local vacía). Inicia el hilo con `h.start()` y luego fuérzalo a esperar con `h.join()`. Finalmente imprime `'Completado'`. El output final debe ser estrictamente `'Completado'` en su última línea.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "ejecutar_y_esperar()",
                    "output": "Completado"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Protegiendo la Bóveda con Lock",
            "objetivo": "Declara una variable global `contador = 0` y un `candado = threading.Lock()`. Crea una función `incrementar_seguro()`. Esta función debe adquirir el candado (usando `with candado:` o `.acquire()`/.`release()`), sumarle `1` al `contador`, y luego liberar el candado. Si se llama varias veces a la función, el contador debe subir sin corromperse.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "import threading\ncontador=0\ncandado=threading.Lock()\ndef incrementar_seguro():\n    global contador\n    with candado: contador+=1\nincrementar_seguro(); incrementar_seguro(); print(contador)",
                    "output": "2"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Luz Verde (Events)",
            "objetivo": "Importa `threading`. Crea una variable global `luz_verde = threading.Event()`. Crea una función `esperar_senal()` que invoque `luz_verde.wait()` y luego imprima `'Avanzando'`. Fuera de la función, el sistema de evaluación va a configurar el evento para comprobar tu código.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "import threading; luz_verde = threading.Event()\ndef esperar_senal():\n    luz_verde.wait(); print('Avanzando')\nt=threading.Thread(target=esperar_senal); t.start(); luz_verde.set(); t.join()",
                    "output": "Avanzando"
                }
            ]
        }
    ]
}


# Actualizar el JSON
# En caso de que ya existan iterables o haya menos
# Asegurarnos de que estén en los índices correctos:
# 0: Semana 1, 1: Semana 2, 2: Semana 3, 3: Semana 4, 4: Semana 6
if len(data) >= 6:
    data[5] = set_semana7
else:
    data.append(set_semana7)
    
if len(data) >= 7:
    data[6] = set_semana8
else:
    data.append(set_semana8)

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Semana 7 y 8 agregadas.")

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
