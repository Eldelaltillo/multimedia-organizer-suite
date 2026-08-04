"""
===============================================================================
SCRIPT: organizarFotos&Videos.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Clasifica fotos y videos de forma ESTRICTA usando únicamente sus metadatos
  internos reales de grabación/captura.

  - FOTOS (JPG, PNG, HEIC, WEBP): Usa Pillow + pillow_heif para buscar la fecha
    en los metadatos EXIF (soporta formatos HEIC de Samsung/iPhone).
  - VIDEOS (MP4, MOV, AVI, MKV, 3GP): Usa la librería Hachoir para extraer 
    el metadato 'creation_date' (Medio creado).

  Diferencia con las versiones anteriores:
  1. Si un archivo NO tiene metadatos reales, NO usa la fecha de modificación
     del sistema; en su lugar, lo mueve a una carpeta llamada "desconocido".
  2. Es ideal para limpiar carpetas de backups donde las fechas del sistema se 
     alteraron al copiar o descargar los archivos.

SOBRE EL CÓDIGO COMENTADO AL INICIO:
  Es la versión antigua y simplificada del script que usaba únicamente la fecha 
  de modificación (`os.path.getmtime`). Se conserva al inicio del archivo como 
  respaldo/referencia previa.
===============================================================================
"""

# =============================================================================
# RESPALDO / VERSIÓN ANTERIOR (CÓDIGO COMENTADO)
# =============================================================================

# import os
# import shutil
# from datetime import datetime

# # Directorio donde están las fotos y videos
# source_folder = r"D:\Users\Edward\Fotos\2025"
# moved_files = []  # Lista para guardar archivos movidos y sus ubicaciones originales

# # Crear un directorio si no existe
# def ensure_dir(directory):
#     if not os.path.exists(directory):
#         os.makedirs(directory)

# # Función para organizar por mes
# def organize_by_month():
#     for filename in os.listdir(source_folder):
#         file_path = os.path.join(source_folder, filename)

#         if os.path.isfile(file_path):
#             # Obtener la fecha de modificación del archivo
#             modified_time = os.path.getmtime(file_path)
#             modified_date = datetime.fromtimestamp(modified_time)

#             # Formatear la fecha en AA-MM
#             folder_name = modified_date.strftime('%y-%m')
#             target_folder = os.path.join(source_folder, folder_name)
#             ensure_dir(target_folder)

#             # Mover el archivo a la carpeta correspondiente
#             shutil.move(file_path, os.path.join(target_folder, filename))
#             moved_files.append((file_path, os.path.join(target_folder, filename)))

# # Función para organizar por día
# def organize_by_day():
#     for filename in os.listdir(source_folder):
#         file_path = os.path.join(source_folder, filename)

#         if os.path.isfile(file_path):
#             # Obtener la fecha de modificación del archivo
#             modified_time = os.path.getmtime(file_path)
#             modified_date = datetime.fromtimestamp(modified_time)

#             # Formatear la fecha en AA-MM-DD
#             folder_name = modified_date.strftime('%y-%m-%d')
#             target_folder = os.path.join(source_folder, folder_name)
#             ensure_dir(target_folder)

#             # Mover el archivo a la carpeta correspondiente
#             shutil.move(file_path, os.path.join(target_folder, filename))
#             moved_files.append((file_path, os.path.join(target_folder, filename)))

# # Elegir cómo organizar: por mes o por día
# choice = input("¿Cómo deseas organizar los archivos? (mes/dia): ").lower()

# if choice == "mes":
#     organize_by_month()
#     print("Archivos organizados por mes.")
# elif choice == "dia":
#     organize_by_day()
#     print("Archivos organizados por día.")
# else:
#     print("Opción no válida.")
#     exit()

# # Confirmar si se quieren mantener los cambios
# confirm = input("¿Quieres mantener los cambios? (Y/N): ")

# if confirm.lower() == 'n':
#     # Revertir cambios
#     for original_path, moved_path in moved_files:
#         shutil.move(moved_path, original_path)
#         print(f"Revertido: {os.path.basename(moved_path)} -> {original_path}")
#     print("Todos los cambios han sido revertidos.")
# else:
#     print("Cambios confirmados y guardados.")

# print("Proceso completo.")

# =============================================================================
# CÓDIGO ACTIVO (VERSIÓN AVANZADA Y ESTRICTA)
# =============================================================================

import os 
import shutil
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS
from pillow_heif import register_heif_opener
from hachoir.parser import createParser
from hachoir.metadata import extractMetadata
from hachoir.core import config as hachoir_config

# Silenciar errores de hachoir y registrar HEIC (Samsung)
hachoir_config.quiet = True
register_heif_opener()

source_folder = r"D:\Users\Edward\Fotos\2010"
moved_files = []

def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

def get_video_media_created(file_path):
    """Obtiene exclusivamente el metadato 'Medio creado' de videos."""
    try:
        parser = createParser(file_path)
        if not parser:
            return None
        with parser:
            metadata = extractMetadata(parser)
            if metadata and metadata.has('creation_date'):
                return metadata.get('creation_date')
    except:
        return None
    return None

def get_photo_capture_date(file_path):
    """Obtiene exclusivamente la 'Fecha de captura' de fotos (JPG, HEIC, PNG)."""
    try:
        with Image.open(file_path) as img:
            # Extraer todos los metadatos EXIF posibles
            exif_data = img.getexif()
            if not exif_data:
                # Caso especial para algunos HEIC y JPGs con metadatos protegidos
                exif_data = img._getexif()
            
            if exif_data:
                # Buscamos en todas las etiquetas conocidas como 'Fecha de captura'
                # 36867: DateTimeOriginal (La estándar)
                # 36868: DateTimeDigitized
                # 306: DateTime
                for tag_id in [36867, 36868, 306]:
                    if tag_id in exif_data:
                        date_str = exif_data[tag_id]
                        if isinstance(date_str, str):
                            # Limpieza profunda de la cadena de texto
                            date_str = date_str.strip().replace('\x00', '')
                            try:
                                return datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
                            except:
                                continue
            
            # Si no encontró en las etiquetas estándar, buscar en el diccionario extendido
            if hasattr(img, 'info') and 'exif' in img.info:
                # Esto ayuda con fotos editadas o de cámaras específicas
                info = img._getexif()
                if info:
                    for tag, value in info.items():
                        decoded = TAGS.get(tag, tag)
                        if decoded in ['DateTimeOriginal', 'DateTimeDigitized']:
                            try:
                                return datetime.strptime(value.strip().replace('\x00', ''), '%Y:%m:%d %H:%M:%S')
                            except: continue
    except:
        pass
    return None

def organize_files(mode):
    # Lista de archivos en la carpeta raíz
    files = [f for f in os.listdir(source_folder) if os.path.isfile(os.path.join(source_folder, f))]
    
    for filename in files:
        file_path = os.path.join(source_folder, filename)
        ext = os.path.splitext(filename)[1].lower()
        
        real_date = None
        
        # Clasificación estricta
        if ext in ['.jpg', '.jpeg', '.png', '.heic', '.webp']:
            real_date = get_photo_capture_date(file_path)
        elif ext in ['.mp4', '.mov', '.avi', '.mkv', '.3gp']:
            real_date = get_video_media_created(file_path)

        # SI NO HAY FECHA DE CAPTURA O MEDIO CREADO -> DESCONOCIDO
        if real_date and 1990 < real_date.year < 2100:
            if mode == "mes":
                folder_name = real_date.strftime('%y-%m')
            else:
                folder_name = real_date.strftime('%y-%m-%d')
        else:
            folder_name = "desconocido"

        target_folder = os.path.join(source_folder, folder_name)
        ensure_dir(target_folder)
        
        dest_path = os.path.join(target_folder, filename)
        shutil.move(file_path, dest_path)
        moved_files.append((file_path, dest_path))

# --- Ejecución ---
print("Iniciando organización estricta por metadatos...")
choice = input("¿Organizar por (mes/dia)?: ").lower().strip()

if choice in ["mes", "dia"]:
    organize_files(choice)
    print(f"\nProceso terminado. Archivos movidos: {len(moved_files)}")
    
    confirm = input("¿Deseas mantener los cambios? (Y/N): ").lower().strip()
    if confirm == 'n':
        for orig, moved in moved_files:
            if os.path.exists(moved):
                shutil.move(moved, orig)
        print("Cambios revertidos.")
    else:
        print("Cambios confirmados.")
else:
    print("Opción inválida.")