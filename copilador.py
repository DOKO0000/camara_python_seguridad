# -*- coding: utf-8 -*-
import cv2
import os
import argparse
import sys

# --- CONFIGURACIÓN Y CONSTANTES ---
# Carpeta principal donde se encuentran las grabaciones
LOCAL_RECORDING_FOLDER = 'grabaciones_camara'
# FPS utilizado para la grabación local en camara_cliente.py
LOCAL_VIDEO_FPS = 20.0 

def compile_video_from_frames(session_folder, fps):
    """Compila todas las imágenes JPG de una carpeta en un archivo de video AVI."""
    
    # Normalizar la ruta para asegurar que funcione con barras invertidas (\) y normales (/)
    session_folder = os.path.normpath(session_folder)
    
    # 1. Validación de la Carpeta
    if not session_folder or not os.path.isdir(session_folder):
        print(f"ERROR: La ruta '{session_folder}' no es una carpeta válida o no existe.")
        return

    print(f"\n===================================================")
    print(f" INICIANDO COMPILACIÓN: {os.path.basename(session_folder)}")
    print(f"===================================================")
    
    # 2. Encontrar y ordenar las imágenes
    # Filtramos por .jpg y .jpeg (ignorando mayúsculas/minúsculas)
    images = [img for img in os.listdir(session_folder) if img.lower().endswith((".jpg", ".jpeg"))]
    images.sort() # Ordenar por nombre (que contiene el timestamp)
    
    if not images:
        print(f"Advertencia: No se encontraron imágenes JPG/JPEG en '{session_folder}' para crear el video.")
        input("Presiona ENTER para salir...")
        return

    # 3. Obtener dimensiones del primer frame
    first_frame_path = os.path.join(session_folder, images[0])
    frame = cv2.imread(first_frame_path)
    if frame is None:
        print(f"ERROR: No se pudo leer el primer frame en: {first_frame_path}. Revisa si la imagen está corrupta.")
        input("Presiona ENTER para salir...")
        return
        
    height, width, _ = frame.shape
    size = (width, height)
    
    # 4. Configurar el VideoWriter
    # El video se guarda en la carpeta contenedora de la sesión (por ejemplo, grabaciones_camara)
    parent_dir = os.path.dirname(session_folder)
    video_filename = os.path.basename(session_folder) + '.avi'
    video_path = os.path.join(parent_dir, video_filename)
    
    # Codec: 'MJPG' (Motion JPEG) es ampliamente compatible con AVI
    out = cv2.VideoWriter(video_path, cv2.VideoWriter_fourcc(*'MJPG'), fps, size)
    
    # 5. Escribir frames en el video
    print(f"Frames a procesar: {len(images)}")
    for i, image_name in enumerate(images):
        img_path = os.path.join(session_folder, image_name)
        frame = cv2.imread(img_path)
        if frame is not None:
            out.write(frame)
        else:
            print(f"\nAdvertencia: No se pudo leer el frame {image_name}. Se omitirá.")
        
        # Mostrar progreso
        sys.stdout.write(f"\rProgreso: {i+1}/{len(images)} frames procesados...")
        sys.stdout.flush()

    # 6. Liberar recursos y confirmar
    out.release()
    print(f"\n✅ Compilación finalizada con éxito.")
    print(f"🎞️ Video guardado en: {video_path}")
    print(f"Frames procesados: {len(images)} | FPS: {fps}")

def main():
    """Maneja la entrada, ya sea por línea de comandos o por input manual."""
    
    parser = argparse.ArgumentParser(
        description="Compilador de videos para frames JPG. Funciona con Drag-and-Drop o input manual.",
        epilog="Instrucción: Arrastra y suelta la carpeta de frames (e.g., '20251023_011214') sobre este script."
    )
    # El argumento "folder" es posicional, ideal para drag-and-drop
    parser.add_argument(
        "folder", 
        type=str, 
        nargs='?', # Hace que el argumento sea opcional
        default=None,
        help="Ruta COMPLETA de la carpeta de frames a compilar."
    )
    
    args = parser.parse_args()
    
    target_folder = args.folder

    # Si no se pasó ninguna ruta (por ejemplo, si se hizo doble clic en el .py)
    if not target_folder:
        print("================================================================")
        print("  MODO MANUAL: COMPILADOR DE VIDEO (DRAG & DROP)")
        print("================================================================")
        print("Instrucciones:")
        print("1. Abre la carpeta 'grabaciones_camara'.")
        print("2. Haz clic en la carpeta de la sesión (ej: '20251023_011214').")
        print("3. Cópia la ruta COMPLETA de esa carpeta (desde la barra de direcciones de Windows).")
        print("4. Pégala a continuación y presiona ENTER.")
        
        target_folder = input("\nPegar la ruta de la carpeta de frames aquí: ")
        # Eliminar comillas si Windows las añade al arrastrar
        target_folder = target_folder.strip().strip('"')

    if target_folder:
        compile_video_from_frames(target_folder, LOCAL_VIDEO_FPS)
    else:
        print("No se proporcionó ninguna ruta. Saliendo.")

    # Pausar para que el usuario pueda ver el resultado si se ejecutó con doble clic
    if not args.folder:
        input("\nProceso terminado. Presiona ENTER para cerrar.")


if __name__ == '__main__':
    main()