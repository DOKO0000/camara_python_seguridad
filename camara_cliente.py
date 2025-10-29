# camara_cliente.py (MODIFICADO)

# ... importaciones y constantes existentes ...

# Paths de datos y control - AHORA SERÁN TEMPLATES
FIREBASE_BASE_PATH = 'security_camera' # Nuevo base path
# (Eliminar FIREBASE_CAMERA_PATH y FIREBASE_CONTROL_PATH de las constantes)

# Variables globales para la sesión de grabación
current_session_folder = None
current_db_ref = None
global_session_id = None # Nueva variable global para el ID de sesión


# --- FIREBASE Y UTILIDADES ---

def setup_firebase(session_id): # Aceptar session_id como argumento
    """Configura y inicializa Firebase usando el session_id para crear paths únicos."""
    global current_db_ref, global_session_id
    
    # 1. Crear paths dinámicos
    camera_path = f"{FIREBASE_BASE_PATH}/{session_id}/snapshot"
    control_path = f"{FIREBASE_BASE_PATH}/{session_id}/control"
    
    global_session_id = session_id # Guardar el ID
    
    try:
        # ... (código de inicialización de credenciales y app) ...
        # [CÓDIGO EXISTENTE]
        cred = credentials.Certificate("serviceAccountKey.json")
        firebase_admin.initialize_app(cred, {'databaseURL': FIREBASE_RTDB_URL})
        print(f"Conexión a Firebase RTDB establecida con ID: {session_id}.")
        
        # 2. Inicializar el nodo de control en Firebase
        control_ref = db.reference(control_path)
        control_ref.update({'is_running': False, 'last_action': datetime.now().isoformat(), 'session_id': session_id})
        current_db_ref = db.reference(camera_path)
        return control_ref
    except Exception as e:
        print(f"Error al inicializar Firebase para {session_id}: {e}")
        return None

# ... (Las funciones send_snapshot_to_firebase, save_local_recording, compile_video_from_frames permanecen igual) ...

# --- FUNCIÓN PRINCIPAL DE LA CÁMARA ---

def start_camera_client(session_id): # Aceptar session_id en la principal
    global current_session_folder

    control_ref = setup_firebase(session_id) # Llamar con el ID de sesión
    # ... (el resto de la función es prácticamente igual) ...
    # [CÓDIGO EXISTENTE DE INICIALIZACIÓN DE CÁMARA]
    
# ... (el bucle while True permanece igual) ...
    
# ... (la limpieza final permanece igual) ...

if __name__ == '__main__':
    # Modificación para aceptar un argumento de línea de comandos para el ID de sesión
    if len(sys.argv) > 1:
        session_id = sys.argv[1]
    else:
        # Pide el ID de sesión si no se proporciona
        session_id = input("Ingrese un ID ÚNICO para la Sesión (e.g., 'usuarioA_camara1'): ")
        
    start_camera_client(session_id)