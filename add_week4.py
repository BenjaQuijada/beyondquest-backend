import json

path = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest\beyondquest-backend\evaluaciones.json"

with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

nuevo_set = {
    "titulo": "Semana 4: OOP Avanzado",
    "tipo": "Sets",
    "contenido": """
# Semana 4: Programación Orientada a Objetos Avanzada

Ya sabes crear clases básicas. Ahora veremos las herramientas avanzadas que diferencian a un código funcional de una arquitectura robusta y escalable.

---

## 1. Herencia y `super()`
La **herencia** permite que una clase "Hija" reciba todos los atributos y métodos de una clase "Padre". Esto evita repetir código.
Si la clase Hija necesita su propio `__init__`, usamos `super()` para no olvidar inicializar lo que requiere el Padre.

```python
class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre
        self.empresa = "TechCorp"

class Desarrollador(Empleado):
    def __init__(self, nombre, lenguaje):
        # Llamamos al __init__ del Padre
        super().__init__(nombre)
        self.lenguaje = lenguaje

dev = Desarrollador("Ana", "Python")
print(dev.nombre, dev.empresa, dev.lenguaje) # Ana TechCorp Python
```

---

## 2. Polimorfismo, *Duck Typing* y Métodos Mágicos
El **polimorfismo** significa "muchas formas". Diferentes clases pueden tener un método con el mismo nombre pero comportamiento distinto.
En Python, esto se complementa con el **Duck Typing** ("Si camina como pato y hace cuac como pato, es un pato"): a Python no le importa de qué clase exacta es un objeto, solo le importa si tiene los métodos necesarios.

Además, Python permite el **Overloading de Operadores** mediante **Métodos Mágicos** (aquellos que empiezan y terminan con `__`).
- `__str__(self)`: Define cómo se imprime el objeto para el usuario.
- `__add__(self, otro)`: Define qué pasa si usas el símbolo `+` entre dos objetos.

```python
class Billete:
    def __init__(self, valor):
        self.valor = valor
        
    def __add__(self, otro_billete):
        return self.valor + otro_billete.valor
        
    def __str__(self):
        return f"Billete de ${self.valor}"

b1 = Billete(10)
b2 = Billete(20)
print(b1) # Billete de $10
print(b1 + b2) # 30
```

---

## 3. Multiherencia y MRO
A diferencia de otros lenguajes, Python permite que una clase tenga múltiples clases Padres.

```python
class Volador:
    def volar(self): return "Volando"

class Nadador:
    def nadar(self): return "Nadando"

class Pato(Volador, Nadador):
    pass

donald = Pato()
print(donald.volar(), donald.nadar())
```
**Precaución:** Si ambos padres tienen un método con el mismo nombre, Python usa el **MRO (Method Resolution Order)** para decidir a quién llamar primero (busca de izquierda a derecha en los paréntesis).

---

## 4. Clases Abstractas (`ABC`)
Las clases abstractas son "plantillas incompletas". Sirven como base, pero **no pueden ser instanciadas directamente**. Obligan a sus clases Hijas a implementar ciertos métodos usando el decorador `@abstractmethod`.

```python
from abc import ABC, abstractmethod

class Enemigo(ABC):
    @abstractmethod
    def atacar(self):
        pass # Obligamos a que cada enemigo defina cómo ataca

class Goblin(Enemigo):
    def atacar(self):
        return "Golpe con garrote"

# e = Enemigo() # ¡Esto daría ERROR!
g = Goblin() # Esto funciona perfecto
```

---

## 5. Decoradores y `@property`
Un decorador es una función que envuelve a otra función para modificar su comportamiento sin alterar su código interno (ej. `@abstractmethod`).
El decorador más usado en OOP es `@property`. Permite acceder a un método como si fuera un atributo, ocultando la complejidad (ideal para getters y setters).

```python
class Cuenta:
    def __init__(self, saldo_inicial):
        self._saldo = saldo_inicial
        
    @property
    def saldo(self):
        # Actúa como un \"getter\"
        return self._saldo
        
    @saldo.setter
    def saldo(self, nuevo_saldo):
        # Actúa como un \"setter\" con validación
        if nuevo_saldo < 0:
            print("El saldo no puede ser negativo")
        else:
            self._saldo = nuevo_saldo

c = Cuenta(100)
print(c.saldo) # 100 (Sin paréntesis)
c.saldo = 200  # Usa el setter
c.saldo = -50  # Lanza validación
```

---

## 6. Diagrama de Clases (UML)
Antes de programar toda esta complejidad, es vital **diseñar**. El Diagrama de Clases UML es un estándar visual para planificar tu arquitectura. Define cajas con 3 secciones: Nombre de la clase, Atributos y Métodos. Luego se conectan con flechas para indicar herencia o composición. ¡Recuerda siempre diagramar antes de teclear!
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Aplicando Herencia y super()",
            "objetivo": "Crea una clase `Vehiculo` con un `__init__` que reciba y asigne `marca`. Luego crea una clase `Auto` que herede de `Vehiculo`. Su `__init__` debe recibir `marca` y `ruedas`. Debes usar `super().__init__(marca)` para delegar la marca, y luego asignar `self.ruedas`. Finalmente, crea una función `probar_herencia()` que retorne una instancia de `Auto('Toyota', 4)`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "a = probar_herencia(); print(a.marca, a.ruedas)",
                    "output": "Toyota 4"
                },
                {
                    "input": "a = probar_herencia(); print(issubclass(Auto, Vehiculo))",
                    "output": "True"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Métodos Mágicos (__add__ y __str__)",
            "objetivo": "Crea una clase `Punto`. Su `__init__` recibe `x` e `y`. \n1. Define `__str__` para que retorne `'Punto(x, y)'` (ej. `'Punto(1, 2)'`).\n2. Define `__add__` para que sume las `x` y las `y` de dos Puntos, y **retorne un nuevo objeto Punto** con esos valores sumados.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "p1 = Punto(1, 2); p2 = Punto(3, 4); p3 = p1 + p2; print(p3.x, p3.y)",
                    "output": "4 6"
                },
                {
                    "input": "print(str(Punto(10, 20)))",
                    "output": "Punto(10, 20)"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Resolviendo Multiherencia",
            "objetivo": "Crea las clases `Guerrero` (con un método `atacar()` que retorne `'Ataque físico'`) y `Mago` (con un método `hechizo()` que retorne `'Bola de fuego'`). Luego crea la clase `Paladin` que herede de ambas (Guerrero, Mago) usando multiherencia. La clase `Paladin` no necesita métodos propios (usa `pass`).",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "p = Paladin(); print(p.atacar())",
                    "output": "Ataque físico"
                },
                {
                    "input": "p = Paladin(); print(p.hechizo())",
                    "output": "Bola de fuego"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Imponiendo Reglas con ABC",
            "objetivo": "Importa `ABC` y `abstractmethod` de la librería `abc`. Crea la clase abstracta `Figura(ABC)` con el método abstracto `area(self)`. Luego crea la clase `Cuadrado` que herede de `Figura`. El `__init__` de Cuadrado recibe `lado`. Implementa el método `area` en Cuadrado para que retorne `lado * lado`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "c = Cuadrado(4); print(c.area())",
                    "output": "16"
                },
                {
                    "input": "print(issubclass(Cuadrado, Figura))",
                    "output": "True"
                }
            ]
        },
        {
            "id": 5,
            "titulo": "5. Propiedades Elegantes (@property)",
            "objetivo": "Crea la clase `Termometro`. En el `__init__`, asigna `self._temperatura = 0`. \n1. Usa `@property` sobre un método `temperatura(self)` que retorne `self._temperatura`.\n2. Usa `@temperatura.setter` sobre un método `temperatura(self, valor)` que modifique el valor, **solo si el valor es mayor a -273**. Si es menor o igual, asigna exactamente `-273`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "t = Termometro(); t.temperatura = 25; print(t.temperatura)",
                    "output": "25"
                },
                {
                    "input": "t = Termometro(); t.temperatura = -300; print(t.temperatura)",
                    "output": "-273"
                }
            ]
        }
    ]
}

if len(data) >= 4:
    data[3] = nuevo_set
else:
    data.append(nuevo_set)

with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Week 4 completely added.")
