"""
===============================================================================
SCRIPT: renombrar_por_fecha.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Renombra fotos y videos al formato estandarizado: 
  'YYYYMMDD_HHMMSSms.ext' (AñoMesDía_HoraMinutoSegundoMilisegundos).

  - FOTOS (JPG, JPEG, PNG): Extrae la fecha real de captura y los milisegundos 
    exactos desde la etiqueta EXIF 'SubsecTimeOriginal' (útil para ráfagas).
  - VIDEOS (MP4, MOV, AVI): Extrae la fecha de creación del medio mediante 
    Hachoir, ajusta la zona horaria (-5 horas para hora local) y calcula los 
    milisegundos.
  - CONTROL DE CONFLICTOS: Si dos archivos terminan generando el mismo nombre, 
    mueve el duplicado a una carpeta 'Archivos saltados' para evitar sobreescribir.
  - RESPALDO DE SEGURIDAD: Permite revertir todos los nombres si respondes 'N' 
    al finalizar.

SOBRE EL CÓDIGO COMENTADO AL INICIO:
  Es una versión previa que en lugar de leer milisegundos reales EXIF, extraía 
  los últimos 3 dígitos del nombre original del archivo (ej. DJI_001.MP4 -> 001) 
  para mantener el número de secuencia de origen.
===============================================================================
"""

# =============================================================================
# RESPALDO / VERSIÓN ANTERIOR (CÓDIGO COMENTADO)
# =============================================================================
# import os
# import shutil  # Importar shutil para mover archivos
# from datetime import datetime, timedelta
# from PIL import Image
# from PIL.ExifTags import TAGS
# from hachoir.parser import createParser
# from hachoir.metadata import extractMetadata
# import re

# # Directorio donde están los archivos
# source_folder = r"G:\Users\Edward\Fotos\2022\09- AndresCepeda DuaLipa y Cordillera\09 Andres Cepeda"
# skipped_folder = os.path.join(source_folder, "Archivos saltados")

# # Función para crear una carpeta si no existe
# def ensure_dir(directory):
#     if not os.path.exists(directory):
#         os.makedirs(directory)

# # Crear la carpeta "Archivos saltados"
# ensure_dir(skipped_folder)

# # Función para obtener la fecha de captura de una imagen desde los metadatos EXIF
# def get_image_capture_date(image_path):
#     try:
#         image = Image.open(image_path)
#         exif_data = image._getexif()
#         if exif_data:
#             for tag, value in exif_data.items():
#                 decoded = TAGS.get(tag, tag)
#                 if decoded == "DateTimeOriginal":  # Buscar la fecha de captura
#                     # Formato original: 'YYYY:MM:DD HH:MM:SS'
#                     return datetime.strptime(value, '%Y:%m:%d %H:%M:%S')
#     except Exception as e:
#         print(f"No se pudo obtener la fecha de captura de {image_path}: {e}")
#     return None

# # Función para obtener la fecha "Medio Creado" de un video y restar 5 horas
# def get_video_creation_date(file_path):
#     try:
#         parser = createParser(file_path)
#         with parser:
#             metadata = extractMetadata(parser)
#             if metadata and metadata.has("creation_date"):
#                 creation_date = metadata.get("creation_date")
#                 # Restar 5 horas manualmente
#                 return creation_date - timedelta(hours=5)
#     except Exception as e:
#         print(f"No se pudo obtener la fecha de creación del medio de {file_path}: {e}")
#     return None

# # Función para extraer los últimos 3 dígitos del nombre original (si existen)
# def extract_last_digits(filename):
#     match = re.search(r'(\d{3})\.', filename)  # Busca 3 dígitos antes de la extensión
#     if match:
#         return match.group(1)
#     return "000"  # Valor por defecto si no hay dígitos adicionales

# # Diccionario para almacenar los cambios realizados
# original_names = {}

# # Recorre los archivos en la carpeta
# for filename in os.listdir(source_folder):
#     file_path = os.path.join(source_folder, filename)

#     # Verifica si es un archivo (ignora carpetas)
#     if os.path.isfile(file_path):
#         # Inicializar la fecha de renombrado como None
#         rename_date = None

#         # Obtener la extensión del archivo
#         file_extension = os.path.splitext(filename)[1].lower()

#         # Si es una imagen (ej. .jpg, .jpeg, .png), obtener la fecha de captura
#         if file_extension in ['.jpg', '.jpeg', '.png']:
#             rename_date = get_image_capture_date(file_path)
        
#         # Si es un video (ej. .mp4, .mov, .avi), obtener la fecha de creación del medio
#         elif file_extension in ['.mp4', '.mov', '.avi']:
#             rename_date = get_video_creation_date(file_path)
        
#         # Si no se pudo obtener una fecha, usar la fecha de modificación como respaldo
#         if rename_date is None:
#             rename_date = datetime.fromtimestamp(os.path.getmtime(file_path))

#         # Extraer los últimos 3 dígitos del nombre original (si existen)
#         last_digits = extract_last_digits(filename)

#         # Formatear la fecha en YYYYMMDD_HHmmssXXX
#         new_filename = rename_date.strftime(f'%Y%m%d_%H%M%S{last_digits}') + file_extension
#         new_file_path = os.path.join(source_folder, new_filename)

#         # Verificar si el archivo con el nuevo nombre ya existe
#         if os.path.exists(new_file_path):
#             print(f"Archivo {new_filename} ya existe, se mueve a 'Archivos saltados'.")
#             # Mover archivo a la carpeta "Archivos saltados"
#             shutil.move(file_path, os.path.join(skipped_folder, filename))
#             continue

#         # Almacenar el cambio en el diccionario
#         original_names[new_file_path] = file_path

#         # Renombrar el archivo
#         os.rename(file_path, new_file_path)
#         print(f"Renombrado: {filename} -> {new_filename}")

# # Confirmación del usuario
# confirmation = input("¿Deseas mantener los cambios? (Y/N): ")

# if confirmation.upper() == "N":
#     # Revertir los cambios si se elige N
#     for new_file, original_file in original_names.items():
#         os.rename(new_file, original_file)
#         print(f"Revertido: {new_file} -> {original_file}")
#     print("Los cambios han sido revertidos.")
# else:
#     print("Cambios confirmados. El programa se cierra.")

# print("Proceso completo.")

# El siguiente codigo es para fotos o videos que se tengan que cambiar el nombre dependiendo de su fecha de captura, pero este deja que los videos tengan 3 ceros al final del nombre

import os
import shutil
from datetime import datetime, timedelta
from PIL import Image
from PIL.ExifTags import TAGS
from hachoir.parser import createParser
from hachoir.metadata import extractMetadata
import re

# Directorio de trabajo
source_folder = r"D:\Users\Edward\Fotos\DRONE-20260213T015557Z-1-001\DRONE"
skipped_folder = os.path.join(source_folder, "Archivos saltados")

def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

ensure_dir(skipped_folder)

def get_image_capture_date_with_ms(image_path):
    """Extrae fecha, hora y milisegundos de los metadatos EXIF."""
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()
        dt_obj = None
        subsec = "000"

        if exif_data:
            for tag, value in exif_data.items():
                decoded = TAGS.get(tag, tag)
                if decoded == "DateTimeOriginal":
                    dt_obj = datetime.strptime(value, '%Y:%m:%d %H:%M:%S')
                elif decoded == "SubsecTimeOriginal": # Aquí están los milisegundos
                    subsec = str(value).ljust(3, '0')[:3] # Asegura 3 dígitos
        
        if dt_obj:
            return dt_obj, subsec
    except Exception as e:
        print(f"Error en metadatos de {image_path}: {e}")
    return None, None

def get_video_creation_date(file_path):
    try:
        parser = createParser(file_path)
        with parser:
            metadata = extractMetadata(parser)
            if metadata and metadata.has("creation_date"):
                creation_date = metadata.get("creation_date")
                # El objeto metadata.get("creation_date") de hachoir a veces ya trae microsegundos
                return creation_date - timedelta(hours=5)
    except Exception as e:
        print(f"Error en video {file_path}: {e}")
    return None

def extract_last_digits(filename):
    # Busca 3 dígitos al final del nombre antes de la extensión
    match = re.search(r'(\d{3})\.[^.]+$', filename)
    if match:
        return match.group(1)
    return "000"

original_names = {}

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)
    if os.path.isfile(file_path) and not filename.startswith('.'):
        file_extension = os.path.splitext(filename)[1].lower()
        rename_date = None
        ms_part = "000"

        # PROCESO PARA IMÁGENES
        if file_extension in ['.jpg', '.jpeg', '.png']:
            dt, ms = get_image_capture_date_with_ms(file_path)
            if dt:
                rename_date = dt
                ms_part = ms
        
        # PROCESO PARA VIDEOS
        elif file_extension in ['.mp4', '.mov', '.avi']:
            rename_date = get_video_creation_date(file_path)
            if rename_date:
                # Extraemos milisegundos si el objeto datetime los tiene, si no, usa 000
                ms_part = str(rename_date.microsecond // 1000).zfill(3)
        
        # RESPALDO: Si fallan metadatos, usar fecha de archivo + dígitos del nombre original
        if rename_date is None:
            rename_date = datetime.fromtimestamp(os.path.getmtime(file_path))
            ms_part = extract_last_digits(filename)

        # Construcción del nuevo nombre: YYYYMMDD_HHMMSSms
        new_filename = f"{rename_date.strftime('%Y%m%d_%H%M%S')}{ms_part}{file_extension}"
        new_file_path = os.path.join(source_folder, new_filename)

        if os.path.exists(new_file_path) and new_file_path != file_path:
            print(f"Conflicto: {new_filename} ya existe. Saltando...")
            shutil.move(file_path, os.path.join(skipped_folder, filename))
            continue

        original_names[new_file_path] = file_path
        os.rename(file_path, new_file_path)
        print(f"OK: {filename} -> {new_filename}")

# --- Sistema de confirmación ---
confirmation = input("\n¿Deseas mantener los cambios? (Y/N): ")
if confirmation.upper() == "N":
    for new_file, original_file in original_names.items():
        os.rename(new_file, original_file)
    print("Cambios revertidos.")
else:
    print("Proceso finalizado con éxito.")