import os
import json
import sys

base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

set_semana9_v2 = {
    "titulo": "Semana 9: Interfaces Gráficas 1 (PyQt6)",
    "tipo": "Sets",
    "contenido": """
# Semana 9: Dando vida visual a tus programas (PyQt6)

Hasta ahora nuestros programas interactúan mediante texto negro en una consola. Con **PyQt6**, una de las librerías gráficas más poderosas del ecosistema Python, crearemos aplicaciones reales con ventanas, botones y colores.

---

## 1. El Loop de Eventos y el Modo de Evaluación
Una aplicación gráfica típica necesita estar viva "para siempre" esperando a que el usuario haga clic o mueva el mouse. Esto se logra creando una `QApplication` e iniciando un bucle infinito llamado Loop de Eventos usando `app.exec()`.

> [!WARNING]
> **Modo de Evaluación Arquitectónico (ATENCIÓN)**
> En esta plataforma (y en cualquier entorno de testing automatizado), si llamas a `app.exec()`, el programa se quedará en un bucle infinito bloqueando el servidor. Por eso, en los ejercicios de esta semana **NO DEBES** llamar a `app.exec()`. 
> 
> Tu objetivo será definir estrictamente **las clases** que heredan de PyQt6. El motor de BeyondQuest instanciará tu aplicación por detrás mágicamente y validará que la arquitectura (botones, layouts, señales) esté perfecta.

Para que las celdas de ejemplo que verás a continuación puedan ejecutarse en tu navegador sin lanzar errores ni quedarse pegadas, verás que usamos un pequeño truco: instanciamos `QApplication` pero no llamamos a `exec()`.

---

## 2. El Widget Base y Sistema de Coordenadas
En PyQt6, todo es un "Widget". Las etiquetas son widgets, los botones son widgets, y la ventana misma es un widget base. Para empezar, heredamos de `QWidget`.
Las coordenadas empiezan en la esquina superior izquierda `(0, 0)`.

![Sistema de Coordenadas](/contenidos_img/semana9/PyQt-coordinates.png)

```python
import sys
from PyQt6.QtWidgets import QApplication, QWidget

# TRUCO: Creamos la app en el fondo para que el código no dé error al ejecutarse
app = QApplication.instance() or QApplication(sys.argv)

class MiVentana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mi Primera App")
        self.setGeometry(100, 100, 400, 300) # x, y, ancho, alto

v = MiVentana()
print(f"Ventana creada con título: {v.windowTitle()}")
```

---

## 3. Componentes Internos y Layouts
Para poner cosas dentro de una ventana (como etiquetas `QLabel` o botones `QPushButton`), podríamos usar coordenadas exactas (ej. `x=50, y=100`). Pero esto es una pesadilla si el usuario agranda o achica la ventana.

Para eso usamos **Layouts** (Organizadores automáticos):
- `QVBoxLayout`: Apila los widgets verticalmente de arriba hacia abajo.
- `QHBoxLayout`: Apila los widgets horizontalmente de izquierda a derecha.

![Layouts en acción](/contenidos_img/semana9/expl-layouts.png)

```python
import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

app = QApplication.instance() or QApplication(sys.argv)

class MenuBox(QWidget):
    def __init__(self):
        super().__init__()
        
        # 1. Crear widgets (etiqueta y botón)
        self.etiqueta = QLabel("Bienvenido al Sistema")
        self.boton = QPushButton("Entrar")
        
        # 2. Crear Layout y agregarle los widgets
        layout = QVBoxLayout()
        layout.addWidget(self.etiqueta)
        layout.addWidget(self.boton)
        
        # 3. Asignar el layout a la ventana principal
        self.setLayout(layout)

menu = MenuBox()
print(f"Layout creado con {menu.layout().count()} elementos dentro.")
```

---

## 4. Eventos y Señales (Signals/Slots)
¿Cómo hacemos que el botón "Entrar" haga algo cuando le hacen clic? En PyQt6, los componentes emiten **Señales** (como un grito en el vacío) y nosotros las conectamos a **Slots** (que son simplemente funciones de Python que reaccionan a ese grito).

![Ventana con botón](/contenidos_img/semana9/PyQt-window-button.png)

```python
import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton

app = QApplication.instance() or QApplication(sys.argv)

class InterfazInteractiva(QWidget):
    def __init__(self):
        super().__init__()
        self.boton = QPushButton("¡Presióname!")
        
        # Conectamos la señal 'clicked' a nuestra función
        # OJO: pasamos el nombre de la función, sin los paréntesis ()
        self.boton.clicked.connect(self.imprimir_saludo)
        
    def imprimir_saludo(self):
        print("¡El botón fue presionado exitosamente!")

interfaz = InterfazInteractiva()
# Simulamos un click por código para probarlo:
interfaz.boton.click()
```

---

## 5. Arquitectura Front/Back (Desacoplamiento)
Para que un programa sea escalable y profesional, la interfaz gráfica (Frontend) nunca debe procesar cosas pesadas. No queremos que la pantalla se congele mientras calculas bases de datos.

Frontend y Backend se comunican mediante **Señales Personalizadas** (`pyqtSignal`). Para crear una señal, tu clase debe heredar obligatoriamente de `QObject`.

![Arquitectura Front/Back](/contenidos_img/semana9/gui-flowchart.png)

```python
import sys
from PyQt6.QtCore import QObject, pyqtSignal

class MiBackend(QObject):
    # Definimos la señal FUERA del __init__ (como atributo de clase)
    aviso_carga_lista = pyqtSignal(str)
    
    def cargar_datos(self):
        print("Backend procesando datos pesados...")
        # Al terminar, emitimos la señal y mandamos un string
        self.aviso_carga_lista.emit("Carga exitosa al 100%")

def receptor(mensaje):
    print(f"El Frontend escuchó el mensaje: {mensaje}")

back = MiBackend()
back.aviso_carga_lista.connect(receptor)
back.cargar_datos()
```
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Los Cimientos de la Ventana",
            "objetivo": "Importa `QWidget` de `PyQt6.QtWidgets`. Crea la clase `VentanaPrincipal` que herede de `QWidget`. En su constructor, llama obligatoriamente al `super().__init__()` y configura el título de la ventana como `'Dashboard'` usando el método `setWindowTitle`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt6.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); v = VentanaPrincipal(); print(v.windowTitle())",
                    "output": "Dashboard"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Apilando Elementos (Layouts)",
            "objetivo": "Importa `QWidget`, `QLabel` y `QVBoxLayout` de `PyQt6.QtWidgets`. Crea la clase `Formulario(QWidget)`. En su constructor, instancia un `QVBoxLayout`. Crea dos etiquetas (`QLabel`) con los textos `'Nombre:'` y `'Apellido:'`. Agrega ambas etiquetas al layout, y finalmente asigna el layout a la clase usando `self.setLayout()`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt6.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); f = Formulario(); print(f.layout().count())",
                    "output": "2"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Conectando los Cables (Eventos)",
            "objetivo": "Importa `QWidget` y `QPushButton` de `PyQt6.QtWidgets`. Crea la clase `PanelControl(QWidget)`. En el constructor, crea un botón `self.btn = QPushButton('Click')`. Crea también un método en la misma clase llamado `accion(self)` que imprima exactamente `'Boton presionado'`. Finalmente, en el `__init__`, **conecta** la señal `clicked` de tu botón al método `accion`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt6.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); p = PanelControl(); p.btn.click()",
                    "output": "Boton presionado"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Creando nuestro propio Backend",
            "objetivo": "Importa `QObject` y `pyqtSignal` desde `PyQt6.QtCore`. Crea una clase llamada `Procesador` que herede de `QObject`. \n1. Define una señal personalizada llamada `notificacion` como atributo de clase (fuera del `__init__`), que transmita un `str` (un string).\n2. Crea un método `ejecutar(self)` que emita tu señal pasando el string `'Terminado'`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt6.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); p = Procesador(); p.notificacion.connect(lambda txt: print(txt)); p.ejecutar()",
                    "output": "Terminado"
                }
            ]
        }
    ]
}

# Sobrescribir el set de la Semana 9 (índice 7)
if len(data) >= 8:
    data[7] = set_semana9_v2
else:
    data.append(set_semana9_v2)

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Semana 9 (v2 - PyQt6) sobrescrita.")

# Sync con Supabase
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
