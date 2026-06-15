import os
import shutil
import json
import sys

# Paths
base_dir = r"c:\Users\Quijada\OneDrive - Universidad Católica de Chile\Escritorio\BeyondQuest"
frontend_public_dir9 = os.path.join(base_dir, "beyondquest-frontend", "public", "contenidos_img", "semana9")
img_src_dir9 = os.path.join(base_dir, "contenidos", "semana-09-interfaces_graficas_1", "img")
backend_dir = os.path.join(base_dir, "beyondquest-backend")
json_path = os.path.join(backend_dir, "evaluaciones.json")

# 1. Copiar imágenes Semana 9
print("Copiando imágenes para semana 9...")
os.makedirs(frontend_public_dir9, exist_ok=True)
if os.path.isdir(img_src_dir9):
    for filename in os.listdir(img_src_dir9):
        src_file = os.path.join(img_src_dir9, filename)
        dst_file = os.path.join(frontend_public_dir9, filename)
        if os.path.isfile(src_file):
            shutil.copy2(src_file, dst_file)

# 2. Leer JSON
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# === SET SEMANA 9 ===
set_semana9 = {
    "titulo": "Semana 9: Interfaces Gráficas 1 (PyQt5)",
    "tipo": "Sets",
    "contenido": """
# Semana 9: Dando vida visual a tus programas (PyQt5)

Hasta ahora nuestros programas interactúan mediante texto negro en una consola. Con PyQt5, crearemos aplicaciones reales con ventanas, botones y colores. 

> [!WARNING]
> **Modo de Evaluación Arquitectónico**
> En esta plataforma **NO DEBES** crear la `QApplication` ni llamar a `app.exec_()`. Nosotros lo haremos por detrás para testear tu código. Tu objetivo es definir estrictamente **las clases** que heredan de PyQt5, respetando la programación orientada a objetos.

---

## 1. El Widget Base y Sistema de Coordenadas
En PyQt, todo es un "Widget". Las etiquetas son widgets, los botones son widgets, y la ventana misma es un widget base. Para empezar, heredamos de `QWidget`.
Las coordenadas empiezan en la esquina superior izquierda `(0, 0)`.

![Sistema de Coordenadas](/contenidos_img/semana9/PyQt-coordinates.png)

```python
from PyQt5.QtWidgets import QWidget

class MiVentana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mi Primera App")
        self.setGeometry(100, 100, 400, 300) # x, y, ancho, alto
```

---

## 2. Componentes Internos y Layouts
Para poner cosas dentro de una ventana (como etiquetas `QLabel` o botones `QPushButton`), podríamos usar `setGeometry` para posicionarlos por coordenadas exactas, pero eso es terrible si el usuario achica la ventana.

Para eso usamos **Layouts** (Organizadores):
- `QVBoxLayout`: Apila los widgets verticalmente.
- `QHBoxLayout`: Apila los widgets horizontalmente.

![Layouts en acción](/contenidos_img/semana9/expl-layouts.png)

```python
from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout

class MenuBox(QWidget):
    def __init__(self):
        super().__init__()
        
        # 1. Crear widgets
        self.etiqueta = QLabel("Bienvenido")
        self.boton = QPushButton("Entrar")
        
        # 2. Crear Layout y agregarle los widgets
        layout = QVBoxLayout()
        layout.addWidget(self.etiqueta)
        layout.addWidget(self.boton)
        
        # 3. Asignar el layout a la ventana
        self.setLayout(layout)
```

---

## 3. Eventos y Señales (Signals/Slots)
¿Cómo hacemos que un botón funcione cuando le hacen click? En PyQt, los componentes emiten **Señales** y nosotros las conectamos a **Slots** (funciones).

![Ventana con botón](/contenidos_img/semana9/PyQt-window-button.png)

```python
class Interfaz(QWidget):
    def __init__(self):
        super().__init__()
        self.boton = QPushButton("Saludar")
        
        # Conectamos la señal 'clicked' a nuestro método
        # OJO: pasamos el nombre de la función, sin los paréntesis ()
        self.boton.clicked.connect(self.imprimir_saludo)
        
    def imprimir_saludo(self):
        print("¡Hola mundo!")
```

---

## 4. Señales Personalizadas y Arquitectura Front/Back
Para que un programa sea ordenado, la interfaz (Frontend) no debe mezclar cálculos pesados o conexiones a base de datos (Backend). Se comunican mediante Señales Personalizadas (`pyqtSignal`).

Para crear una señal personalizada, la clase debe heredar obligatoriamente de `QObject` (o un derivado como `QWidget`).

![Arquitectura Front/Back](/contenidos_img/semana9/gui-flowchart.png)

```python
from PyQt5.QtCore import QObject, pyqtSignal

class MiBackend(QObject):
    # Definimos la señal FUERA del __init__
    aviso_carga_lista = pyqtSignal(str)
    
    def cargar_datos(self):
        # ... simula una carga ...
        self.aviso_carga_lista.emit("Carga exitosa")
```
""",
    "preguntas": [
        {
            "id": 1,
            "titulo": "1. Los Cimientos de la Ventana",
            "objetivo": "Importa `QWidget` de `PyQt5.QtWidgets`. Crea la clase `VentanaPrincipal` que herede de `QWidget`. En su constructor, llama obligatoriamente al `super().__init__()` y configura el título de la ventana como `'Dashboard'` usando el método `setWindowTitle`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt5.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); v = VentanaPrincipal(); print(v.windowTitle())",
                    "output": "Dashboard"
                }
            ]
        },
        {
            "id": 2,
            "titulo": "2. Apilando Elementos (Layouts)",
            "objetivo": "Importa `QWidget`, `QLabel` y `QVBoxLayout` de `PyQt5.QtWidgets`. Crea la clase `Formulario(QWidget)`. En su constructor, instancia un `QVBoxLayout`. Crea dos etiquetas (`QLabel`) con los textos `'Nombre:'` y `'Apellido:'`. Agrega ambas etiquetas al layout, y finalmente asigna el layout a la clase usando `self.setLayout()`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt5.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); f = Formulario(); print(f.layout().count())",
                    "output": "2"
                }
            ]
        },
        {
            "id": 3,
            "titulo": "3. Conectando los Cables (Eventos)",
            "objetivo": "Importa `QWidget` y `QPushButton`. Crea la clase `PanelControl(QWidget)`. En el constructor, crea un botón `self.btn = QPushButton('Click')`. Crea también un método en la misma clase llamado `accion(self)` que imprima exactamente `'Boton presionado'`. Finalmente, en el `__init__`, **conecta** la señal `clicked` de tu botón al método `accion`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt5.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); p = PanelControl(); p.btn.click()",
                    "output": "Boton presionado"
                }
            ]
        },
        {
            "id": 4,
            "titulo": "4. Creando nuestro propio Backend",
            "objetivo": "Importa `QObject` y `pyqtSignal` desde `PyQt5.QtCore`. Crea una clase llamada `Procesador` que herede de `QObject`. \n1. Define una señal personalizada llamada `notificacion` como atributo de clase (fuera del `__init__`), que transmita un `str` (un string).\n2. Crea un método `ejecutar(self)` que simplemente emita tu señal pasando el string `'Terminado'`.",
            "nombre_archivo": "main.py",
            "soporte": [],
            "casos_prueba": [
                {
                    "input": "from PyQt5.QtWidgets import QApplication; app = QApplication.instance() or QApplication([]); p = Procesador(); p.notificacion.connect(lambda txt: print(txt)); p.ejecutar()",
                    "output": "Terminado"
                }
            ]
        }
    ]
}


if len(data) >= 8:
    data[7] = set_semana9
else:
    data.append(set_semana9)


with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Semana 9 agregada.")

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
