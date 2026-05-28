# Simulador de Distribuciones de Probabilidad

Este es un entorno virtual desarrollado en Python para simular y analizar variables aleatorias usando distintos modelos de distribución de probabilidad (tanto discretos como continuos). El simulador permite generar datos empíricos, graficarlos y compararlos directamente con los modelos matemáticos teóricos para comprobar de manera práctica la Ley de los Grandes Números.

### Distribuciones incluidas:
* **Discretas:** Bernoulli, Binomial, Geométrica.
* **Continuas:** Uniforme, Normal, Exponencial.

---

## Requisitos previos

Para poder ejecutar este proyecto, necesitas tener instalado lo siguiente en tu sistema:
* **Python 3.8** o superior.
* **Git** (para poder descargar el código desde la terminal).

Las librerías específicas que utiliza el programa son:
* `numpy`
* `matplotlib`
* `tkinter` (Suele venir preinstalado con Python en Windows, pero en Linux/Ubuntu requiere instalación manual).

---

## Descarga e Instalación

Sigue estos pasos en tu terminal para descargar el código y prepararlo para funcionar.

**1. Descargar el código**
Abre tu terminal, ubícate en la carpeta donde quieras guardar el proyecto (por ejemplo, `Documentos`) y ejecuta:
```bash
git clone [https://github.com/TU_USUARIO/simulador-distribuciones.git](https://github.com/TU_USUARIO/simulador-distribuciones.git)
```
Esto creará una nueva carpeta llamada `simulador-distribuciones` con todos los archivos adentro.

**2. Entrar a la carpeta del proyecto**
Es indispensable que ejecutes los siguientes comandos estando **dentro** de la carpeta que se acaba de crear. Entra con el comando:
```bash
cd simulador-distribuciones
```

**3. Crear y activar un entorno virtual (Recomendado)**
Para no afectar otras instalaciones de Python en tu computadora, crea un entorno virtual dentro de la carpeta del proyecto. 

* **Si usas Linux (Ubuntu):**
```bash
python3 -m venv venv
source venv/bin/activate
```

* **Si usas Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```
*(Sabrás que funcionó si al inicio de tu línea de comandos aparece la palabra `(venv)`).*

**4. Instalar las dependencias**
Asegúrate de seguir dentro de la carpeta `simulador-distribuciones` y de tener el entorno activado. Luego instala las librerías necesarias ejecutando:
```bash
pip install -r requirements.txt
```
*(Nota: Si no creaste un archivo requirements.txt, simplemente instala las dependencias de forma manual corriendo: `pip install numpy matplotlib`).*

**5. Instalar Tkinter (Solo para usuarios de Linux/Ubuntu)**
Si al intentar correr el programa en Linux te sale un error diciendo "No module named tkinter", abre una terminal nueva e instala el paquete del sistema con:
```bash
sudo apt update
sudo apt install python3-tk
```

---

## ¿Cómo correr el programa?

Cada vez que quieras abrir el simulador, asegúrate de que tu terminal esté ubicada exactamente en la carpeta `simulador-distribuciones` (donde se encuentra tu archivo principal de Python). 

Si tu archivo principal se llama `main.py`, córrelo así:

* **En Linux:**
```bash
python3 main.py
```

* **En Windows:**
```cmd
python main.py
```

Al dar "Enter", se abrirá automáticamente la ventana de la interfaz gráfica del simulador y estará listo para usarse.
