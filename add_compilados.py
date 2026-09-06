import json
import os

base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# 1. Modificar Interrogacion 1 para tener saltos de línea (el último elemento en data, o búscalo por título)
for d in data:
    if d["titulo"] == "Interrogación 1":
        d["contenido"] = d["contenido"].replace(
            "1. **Semana 1:** Programación Orientada a Objetos Básica y Manejo de Archivos (`encoding='utf-8'`).\n2. **Semana 2:** Entorno de Trabajo (Se evalúa tu capacidad de resolver problemas de forma autónoma).\n3. **Semana 3:** Estructuras de Datos Avanzadas (Sets, Diccionarios, Tuplas, `*args`, `**kwargs`).\n4. **Semana 4:** Programación Orientada a Objetos Avanzada (Herencia, Polimorfismo, Clases Abstractas y Propiedades).\n5. **Semana 5:** Excepciones, Manejo de Errores e Iterables (Generadores con `yield`).",
            "1. **Semana 1:** Programación Orientada a Objetos Básica y Manejo de Archivos (`encoding='utf-8'`).\n\n2. **Semana 2:** Entorno de Trabajo (Se evalúa tu capacidad de resolver problemas de forma autónoma).\n\n3. **Semana 3:** Estructuras de Datos Avanzadas (Sets, Diccionarios, Tuplas, `*args`, `**kwargs`).\n\n4. **Semana 4:** Programación Orientada a Objetos Avanzada (Herencia, Polimorfismo, Clases Abstractas y Propiedades).\n\n5. **Semana 5:** Excepciones, Manejo de Errores e Iterables (Generadores con `yield`)."
        )
        break

# COMPILADOS

compilado1 = {
    "titulo": "Compilado: OOP Básica y Archivos (Semana 1)",
    "tipo": "Compilados",
    "contenido": "# Compilado de Ejercicios: OOP Básica y Archivos\n\nEste es un compilado de entrenamiento enfocado exclusivamente en los conceptos de la Semana 1. Aquí podrás practicar intensivamente la creación de clases, atributos, métodos y el manejo de archivos de texto seguro utilizando `encoding='utf-8'`.",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Creación de Clase",
            "objetivo": "Crea una clase `Planeta`. Su constructor debe recibir y asignar los atributos de instancia `nombre` y `gravedad`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "p = Planeta('Marte', 3.7); print(p.nombre, p.gravedad)", "output": "Marte 3.7"}
            ]
        },
        {
            "id": 2,
            "titulo": "2. Métodos de Instancia",
            "objetivo": "Agrega a la clase `Planeta` un método de instancia llamado `rotar(self)` que retorne el string `'Girando'`. Recuerda que necesitas incluir el `__init__` con `nombre` y `gravedad` de la pregunta anterior.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "p = Planeta('Tierra', 9.8); print(p.rotar())", "output": "Girando"}
            ]
        },
        {
            "id": 3,
            "titulo": "3. Variable de Clase",
            "objetivo": "Crea la clase `Galaxia`. Añade una variable de clase `planetas_descubiertos = 0`. En el `__init__`, cada vez que se instancie una Galaxia, aumenta esa variable de clase en 1.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "Galaxia.planetas_descubiertos = 0; g1=Galaxia(); g2=Galaxia(); print(Galaxia.planetas_descubiertos)", "output": "2"}
            ]
        },
        {
            "id": 4,
            "titulo": "4. Encapsulamiento Básico",
            "objetivo": "Crea la clase `CajaFuerte`. En su constructor inicializa un atributo protegido `self._secreto = '123'`. Crea un método `obtener_secreto(self)` que retorne el valor de `_secreto`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "c = CajaFuerte(); print(c.obtener_secreto())", "output": "123"}
            ]
        },
        {
            "id": 5,
            "titulo": "5. Lector Universal (utf-8)",
            "objetivo": "Crea una función `leer_archivo(ruta)`. Debe usar `open` en modo lectura (`'r'`) con `encoding='utf-8'`. La función debe retornar el contenido completo del archivo usando `.read()`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "import os; open('temp_c1.txt', 'w', encoding='utf-8').write('Línea\\nÉxito'); print(leer_archivo('temp_c1.txt')); os.remove('temp_c1.txt')", "output": "Línea\nÉxito"}
            ]
        }
    ]
}

compilado2 = {
    "titulo": "Compilado: Estructuras de Datos (Semana 3)",
    "tipo": "Compilados",
    "contenido": "# Compilado de Ejercicios: Estructuras de Datos\n\nEste compilado pone a prueba tu dominio sobre Listas, Tuplas, Diccionarios, Sets y el desempaquetamiento con `*args` y `**kwargs` vistos en la Semana 3.",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Jugando con Listas",
            "objetivo": "Crea la función `invertir_cortar(lista)`. Debe recibir una lista, invertir su orden y luego retornar la lista invertida pero sin su último elemento.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "print(invertir_cortar([1, 2, 3, 4]))", "output": "[4, 3, 2]"}
            ]
        },
        {
            "id": 2,
            "titulo": "2. Tuplas inmutables",
            "objetivo": "Crea la función `coordenadas()`. Debe retornar exactamente una tupla con los números `10, 20, 30`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "res = coordenadas(); print(type(res).__name__, res)", "output": "tuple (10, 20, 30)"}
            ]
        },
        {
            "id": 3,
            "titulo": "3. Diccionarios Frecuentes",
            "objetivo": "Crea la función `contar_letras(palabra)`. Debe retornar un diccionario donde cada llave sea una letra de la palabra y su valor sea la cantidad de veces que aparece.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "print(contar_letras('banana'))", "output": "{'b': 1, 'a': 3, 'n': 2}"}
            ]
        },
        {
            "id": 4,
            "titulo": "4. Intersección de Sets",
            "objetivo": "Crea la función `elementos_comunes(l1, l2)`. Debe recibir dos listas, convertirlas a Sets y retornar un nuevo Set con los elementos que existan en ambas listas simultáneamente.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "res = elementos_comunes([1,2,3], [2,3,4]); print(sorted(list(res)))", "output": "[2, 3]"}
            ]
        },
        {
            "id": 5,
            "titulo": "5. Args Numéricos",
            "objetivo": "Crea la función `sumar_todo(*args)`. Usando `*args`, recibe una cantidad ilimitada de números y retorna la suma de todos ellos usando la función nativa `sum()`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "print(sumar_todo(5, 10, 15))", "output": "30"}
            ]
        }
    ]
}

compilado3 = {
    "titulo": "Compilado: OOP Avanzado (Semana 4)",
    "tipo": "Compilados",
    "contenido": "# Compilado de Ejercicios: OOP Avanzado\n\nPrepárate para usar todo el potencial de la Programación Orientada a Objetos: Herencia, Polimorfismo, Clases Abstractas y el decorador `@property` (Semana 4).",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Herencia Simple",
            "objetivo": "Crea una clase `Animal` con un método `respirar(self)` que retorne `'Sniff'`. Luego crea una subclase `Perro` que herede de `Animal` y añade un método `ladrar(self)` que retorne `'Guau'`. No uses constructores.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "p = Perro(); print(p.respirar(), p.ladrar())", "output": "Sniff Guau"}
            ]
        },
        {
            "id": 2,
            "titulo": "2. Herencia e Inicialización (super)",
            "objetivo": "Crea `Guerrero` con `__init__(self, nombre)`. Crea `Paladin` que herede de `Guerrero`, su `__init__(self, nombre, luz)` debe usar `super().__init__(nombre)` para inicializar el nombre y luego asignar el atributo de instancia `luz`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "p = Paladin('Arthur', 100); print(p.nombre, p.luz)", "output": "Arthur 100"}
            ]
        },
        {
            "id": 3,
            "titulo": "3. Clases Abstractas (ABC)",
            "objetivo": "Importa `ABC` y `abstractmethod` de `abc`. Crea la clase abstracta `Figura(ABC)` con un método abstracto `area(self)`. Si lo hiciste bien, no se podrá instanciar la clase Figura.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "try: Figura()\nexcept TypeError: print('Bloqueado')", "output": "Bloqueado"}
            ]
        },
        {
            "id": 4,
            "titulo": "4. Decorador @property",
            "objetivo": "Crea la clase `Termometro`. Su `__init__` define `self.celsius = 0`. Añade un método `fahrenheit(self)` y decóralo con `@property`. Este método debe calcular y retornar la temperatura en Fahrenheit: `(self.celsius * 9/5) + 32`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "t = Termometro(); t.celsius = 100; print(t.fahrenheit)", "output": "212.0"}
            ]
        },
        {
            "id": 5,
            "titulo": "5. Polimorfismo Funcional",
            "objetivo": "Imagina que existen muchas clases distintas que tienen un método `encender()`. Crea una función `activar_todo(lista_objetos)`. Esta función debe iterar sobre la lista y llamar al método `encender()` de cada objeto, retornando una lista con todos los resultados obtenidos.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "class A:\n def encender(self): return 'A'\nclass B:\n def encender(self): return 'B'\nprint(activar_todo([A(), B()]))", "output": "['A', 'B']"}
            ]
        }
    ]
}

compilado4 = {
    "titulo": "Compilado: Excepciones e Iteradores (Semana 5)",
    "tipo": "Compilados",
    "contenido": "# Compilado de Ejercicios: Excepciones e Iteradores\n\nDomina el manejo de fallos y la creación de secuencias eficientes a través de `try-except`, `raise`, excepciones personalizadas y generadores con `yield` (Semana 5).",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Atrapando el ValueError",
            "objetivo": "Crea la función `convertir_entero(texto)`. Intenta transformar `texto` a `int()`. Si tiene éxito, retorna el entero. Si falla con `ValueError`, atrápalo usando `try-except` y retorna `'Error de formato'`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "print(convertir_entero('10'), convertir_entero('hola'))", "output": "10 Error de formato"}
            ]
        },
        {
            "id": 2,
            "titulo": "2. Levantando Excepciones (raise)",
            "objetivo": "Crea la función `comprobar_positivo(numero)`. Si el número es menor a 0, levanta un `ValueError` con el mensaje exacto `'Negativo'`. Si es positivo o 0, retorna `'Aprobado'`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "try: comprobar_positivo(-5)\nexcept ValueError as e: print(e)", "output": "Negativo"}
            ]
        },
        {
            "id": 3,
            "titulo": "3. Mi Propio Error",
            "objetivo": "Crea una clase vacía `SaldoInsuficienteError` que herede de `Exception`. Luego, crea una función `retirar(saldo, monto)`. Si `monto` es mayor a `saldo`, lanza tu `SaldoInsuficienteError`. Si no, retorna `saldo - monto`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "try: retirar(10, 20)\nexcept Exception as e: print(type(e).__name__)", "output": "SaldoInsuficienteError"}
            ]
        },
        {
            "id": 4,
            "titulo": "4. Generador Básico (yield)",
            "objetivo": "Crea la función generadora `conteo_regresivo(n)`. Usando un ciclo `while` y la palabra `yield`, debe entregar los números desde `n` hasta `1` de forma descendente.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "print(list(conteo_regresivo(3)))", "output": "[3, 2, 1]"}
            ]
        },
        {
            "id": 5,
            "titulo": "5. Generador Infinito Controlado",
            "objetivo": "Crea un generador infinito `generar_pares()`. Debe iniciar en 2 e ir emitiendo con `yield` todos los números pares (2, 4, 6...).",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {"input": "g = generar_pares(); print(next(g), next(g), next(g))", "output": "2 4 6"}
            ]
        }
    ]
}

data.extend([compilado1, compilado2, compilado3, compilado4])

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Modificaciones realizadas y compilados inyectados.")
