import json
import os
import sys

base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

# Leer JSON
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# === INTERROGACIÓN 1 ===
interrogacion1 = {
    "titulo": "Interrogación 1",
    "tipo": "Interrogaciones",
    "contenido": """
# Interrogación 1: Prueba de Fuego 🚀

Has completado con éxito la primera etapa del entrenamiento. Esta Interrogación evaluará todos los conocimientos adquiridos desde la Semana 1 hasta la Semana 5.

## Temas Evaluados:
1. **Semana 1:** Programación Orientada a Objetos Básica y Manejo de Archivos (`encoding='utf-8'`).
2. **Semana 2:** Entorno de Trabajo (Se evalúa tu capacidad de resolver problemas de forma autónoma).
3. **Semana 3:** Estructuras de Datos Avanzadas (Sets, Diccionarios, Tuplas, `*args`, `**kwargs`).
4. **Semana 4:** Programación Orientada a Objetos Avanzada (Herencia, Polimorfismo, Clases Abstractas y Propiedades).
5. **Semana 5:** Excepciones, Manejo de Errores e Iterables (Generadores con `yield`).

> [!WARNING]
> Recuerda que en estas evaluaciones el código se prueba de manera estricta. Lee detalladamente los objetivos de cada pregunta, los nombres de las clases y funciones solicitadas, y asegúrate de cumplir con los retornos esperados.

¡Mucho éxito, cadete! Tienes todo lo necesario para superar esta prueba.
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Bitácora Segura (Archivos)",
            "objetivo": "Crea una función llamada `guardar_registro(archivo, texto)`. La función debe abrir el archivo usando la ruta proporcionada en el argumento `archivo` en modo `'a'` (append) y asegurarse de utilizar obligatoriamente `encoding='utf-8'`. Luego, debe escribir el `texto` dentro del archivo y cerrarlo correctamente (recomendado usar `with open(...)`).",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "import os; guardar_registro('test_i1.txt', 'Registro Épico'); print(open('test_i1.txt', encoding='utf-8').read().strip()); os.remove('test_i1.txt')",
                    "output": "Registro Épico"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Separador Analítico (*args y Sets)",
            "objetivo": "Crea la función `agrupar(*args)`. La función recibirá una cantidad indefinida de números enteros. Debes separar estos números en pares e impares, y eliminar cualquier número duplicado utilizando `set`. La función debe retornar una **tupla** que contenga exactamente dos conjuntos: `(set_pares, set_impares)`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "p, i = agrupar(1, 2, 2, 3, 4, 5, 5); print(sorted(list(p)), sorted(list(i)))",
                    "output": "[2, 4] [1, 3, 5]"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Arquitectura Robusta (OOP Avanzado)",
            "objetivo": "Importa `ABC` y `abstractmethod` del módulo `abc`. Crea una clase abstracta `Vehiculo(ABC)` con un método abstracto llamado `moverse(self)`. Luego, crea una subclase llamada `Nave` que herede de `Vehiculo`. \n1. Sobrescribe el método `moverse` para que retorne el string `'Volando'`.\n2. Crea una propiedad usando el decorador `@property` llamada `velocidad` que retorne el número entero `100`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "n = Nave(); print(n.moverse(), n.velocidad)",
                    "output": "Volando 100"
                },
                {
                    "input": "from abc import ABC; print(issubclass(Vehiculo, ABC) and issubclass(Nave, Vehiculo))",
                    "output": "True"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Escudos Arriba (Excepciones)",
            "objetivo": "Primero, define una excepción personalizada vacía llamada `RangoInvalidoError` que herede de `Exception`. Luego, crea una función `acceder_dato(lista, indice)` que intente retornar el elemento de la lista en la posición `indice`. Utiliza un bloque `try-except` para atrapar específicamente un `IndexError`. Si ocurre el error, utiliza la palabra clave `raise` para lanzar tu propia excepción `RangoInvalidoError`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "print(acceder_dato(['A', 'B'], 0))",
                    "output": "A"
                },
                {
                    "input": "try: acceder_dato([], 5)\nexcept Exception as e: print(type(e).__name__)",
                    "output": "RangoInvalidoError"
                }
            ]
        },
        {
            "id": 5,
            "titulo": "5. Ahorrando Memoria (Generadores)",
            "objetivo": "Crea una función generadora llamada `filtrar_textos(iterable)`. Esta función recibirá una lista con múltiples tipos de datos (números, booleanos, strings, etc). Usando un ciclo y la palabra clave `yield`, la función debe producir (emitir) únicamente los elementos que sean de tipo `str` (string). *Pista: puedes usar `type(elemento) == str` o `isinstance(elemento, str)`*.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "gen = filtrar_textos([1, 'Alfa', True, 'Beta', 3.14]); print(list(gen))",
                    "output": "['Alfa', 'Beta']"
                },
                {
                    "input": "print(type(filtrar_textos([])).__name__)",
                    "output": "generator"
                }
            ]
        }
    ]
}

data.append(interrogacion1)

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Interrogación 1 añadida correctamente.")
