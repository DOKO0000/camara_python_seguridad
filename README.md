📄 README.md - Guía de Inicio
Aquí tienes un archivo README completo que explica cómo configurar y usar el sistema con el soporte multi-sesión:

# 📖 Guía de Uso del Sistema de Cámara Remota (Multi-Sesión)
Este sistema permite la transmisión y grabación de video en tiempo real desde una cámara local, controlada de forma remota a través de una interfaz web con Firebase Realtime Database. Soporta múltiples sesiones de cámara concurrentes usando un ID de sesión único.

## ⚙️ Requisitos Previos
Asegúrate de tener instalado lo siguiente:

Python 3.x

Librerías de Python:

Bash

pip install opencv-python firebase-admin
Cuenta de Firebase: Necesitas un proyecto de Firebase con Realtime Database activada.

Archivo serviceAccountKey.json: Este archivo debe estar en la carpeta raíz del proyecto y contener las credenciales de tu proyecto de Firebase.

## 🚀 Cómo Iniciar el Sistema (Multi-Sesión)
Para usar una sesión de cámara única, sigue estos pasos:

1. Iniciar el Cliente de Cámara y el Visualizador Web
Ejecuta el script unificado:

Bash

run_all.bat
El script te pedirá que ingreses un ID ÚNICO de Sesión.

Ejemplo: Ingresa Camara_Sala_1 o Laptop_Usuario_B.

Acción 1 (Cliente Python): El script iniciará camara_cliente.py y le pasará el ID de sesión. El cliente se conectará a Firebase usando las rutas security_camera/[TU_ID]/snapshot y security_camera/[TU_ID]/control.

Acción 2 (Visualizador Web): El script abrirá automáticamente visualizador_remoto.html en tu navegador, añadiendo el ID de sesión a la URL: visualizador_remoto.html?session=[TU_ID].

2. Controlar la Transmisión
En el navegador, verás la interfaz de control. Inicialmente, la cámara estará en estado "INACTIVO: Esperando orden de inicio...".

Presiona el botón ▶️ INICIAR GRABACIÓN Y STREAM.

Esto cambia el estado en Firebase a is_running: true.

El cliente de Python leerá este estado y comenzará a transmitir los frames a Firebase y a guardarlos localmente en la carpeta grabaciones_camara/[timestamp].

Presiona el botón 🔴 DETENER TRANSMISIÓN para detener la transmisión y la grabación.

El cliente de Python detiene la captura y, lo más importante, compila automáticamente todos los frames guardados en un archivo .avi dentro de la carpeta grabaciones_camara/.

3. Iniciar Múltiples Sesiones
Para que otra persona vea su propia cámara o para tener múltiples cámaras operativas:

Repite el Paso 1 en una computadora diferente (con otra cámara conectada).

¡Es crucial ingresar un ID de Sesión DIFERENTE! (e.g., Camara_Cocina_2).

Cada cliente de Python y cada visualizador web operarán de forma completamente independiente, usando su propio espacio dentro de la base de datos de Firebase.

## 🖼️ Post-Procesamiento (Compilación de Video)
Si la grabación se detiene (ya sea por el botón o por presionar Q), el cliente Python compila automáticamente el video.

Si necesitas compilar un video de una carpeta de frames más tarde:

Ejecuta el script copilador.py.

El script te guiará para que arrastres y sueltes la carpeta de frames (por ejemplo, grabaciones_camara/20251023_011214) sobre el script, o para que pegues la ruta de la carpeta.

copilador.py procesará las imágenes y generará un archivo .avi en la carpeta principal grabaciones_camara.

¿Te gustaría que te ayude con la implementación exacta de los cambios en los archivos de Python y HTML, o tienes alguna otra pregunta sobre el sistema?




LIMITES_DE_UNA_IA
