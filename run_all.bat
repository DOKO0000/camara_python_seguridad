@echo off
REM Script de Lanzamiento Unificado: Inicia el cliente de Python y abre el visualizador web.

echo.
echo =========================================================
echo INICIANDO SISTEMA DE CAMARA Y CONTROL REMOTO
echo =========================================================

set /p SESSION_ID="Ingrese el ID ÚNICO de la Sesión (e.g., 'usuarioA_camara1'): "

REM 1. Ejecutar el Cliente de Camara de Python, pasando el ID de Sesión
echo [1/2] Iniciando camara_cliente.py para SESIÓN: %SESSION_ID% (ESPERANDO ORDEN)...
start "Cliente de Camara - Sesion %SESSION_ID%" python camara_cliente.py %SESSION_ID%

REM 2. Abrir el Visualizador Remoto HTML (La Interfaz de Control), pasando el ID de Sesión en la URL
echo [2/2] Abriendo visualizador_remoto.html en el navegador con ID: %SESSION_ID%...
start "" visualizador_remoto.html?session=%SESSION_ID%

echo.
echo Proceso de lanzamiento completado.
echo Use el boton "INICIAR" en el navegador para comenzar la transmision.
echo Presione Q en la ventana de Python o use el boton "DETENER" para finalizar.
echo.
pause