"""
===============================================================================
SCRIPT: organizarFotos.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Clasifica y organiza fotografías y videos en subcarpetas basándose prioritariamente 
  en la FECHA REAL DE CAPTURA (metadatos EXIF 'DateTimeOriginal' de la cámara o celular).
  
  Diferencia con 'organizar_fotos.py':
  El script anterior usaba la fecha de modificación del archivo en Windows (la cual 
  puede cambiar si editas, mueves o descargas la foto). Este script abre la imagen 
  con Pillow (PIL) y lee la fecha exacta en la que se tomó la fotografía. Si la foto 
  no tiene metadatos EXIF (o es un video), recurre a la fecha de modificación.

  Opciones de organización:
  1. Por Mes: Crea carpetas con formato "AA-MM" (ej: "23-02").
  2. Por Día: Crea carpetas con formato "AA-MM-DD" (ej: "23-02-26").

FUNCIONAMIENTO PASO A PASO:
  1. Define el directorio raíz (`source_folder`).
  2. Pide al usuario elegir entre organizar por 'mes' o por 'dia'.
  3. Para cada archivo en la carpeta origen:
     - Intenta leer el metadato EXIF `DateTimeOriginal` usando Pillow.
     - Si falla o no existe, toma la fecha de modificación (`os.path.getmtime`).
     - Crea la subcarpeta correspondiente ("AA-MM" o "AA-MM-DD") si no existe.
     - Mueve el archivo y registra la ruta previa para permitir la reversión.
  4. Muestra la opción de confirmar o revertir ('Y/N') los movimientos realizados.
===============================================================================
"""

import os
import shutil
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS

# Directorio donde están las fotos y videos
source_folder = r"D:\Users\Edward\Fotos\23-02-26\Camera"
moved_files = []  # Lista para guardar archivos movidos y sus ubicaciones originales

# Crear un directorio si no existe
def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

# Obtener la fecha de captura de una imagen (si existe)
def get_capture_date(file_path):
    try:
        img = Image.open(file_path)
        exif_data = img._getexif()

        if exif_data:
            for tag, value in exif_data.items():
                tag_name = TAGS.get(tag, tag)
                if tag_name == 'DateTimeOriginal':
                    # Formato EXIF es 'YYYY:MM:DD HH:MM:SS'
                    return datetime.strptime(value, '%Y:%m:%d %H:%M:%S')
    except Exception as e:
        print(f"No se pudo leer la fecha de captura para {file_path}: {e}")

    # Si no tiene EXIF o falla, usamos la fecha de modificación
    modified_time = os.path.getmtime(file_path)
    return datetime.fromtimestamp(modified_time)

# Función para organizar por mes
def organize_by_month():
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        if os.path.isfile(file_path):
            # Obtener la fecha de captura o modificación
            capture_date = get_capture_date(file_path)

            # Formatear la fecha en AA-MM
            folder_name = capture_date.strftime('%y-%m')
            target_folder = os.path.join(source_folder, folder_name)
            ensure_dir(target_folder)

            # Mover el archivo a la carpeta correspondiente
            shutil.move(file_path, os.path.join(target_folder, filename))
            moved_files.append((file_path, os.path.join(target_folder, filename)))

# Función para organizar por día
def organize_by_day():
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        if os.path.isfile(file_path):
            # Obtener la fecha de captura o modificación
            capture_date = get_capture_date(file_path)

            # Formatear la fecha en AA-MM-DD
            folder_name = capture_date.strftime('%y-%m-%d')
            target_folder = os.path.join(source_folder, folder_name)
            ensure_dir(target_folder)

            # Mover el archivo a la carpeta correspondiente
            shutil.move(file_path, os.path.join(target_folder, filename))
            moved_files.append((file_path, os.path.join(target_folder, filename)))

# Elegir cómo organizar: por mes o por día
choice = input("¿Cómo deseas organizar los archivos? (mes/dia): ").lower()

if choice == "mes":
    organize_by_month()
    print("Archivos organizados por mes.")
elif choice == "dia":
    organize_by_day()
    print("Archivos organizados por día.")
else:
    print("Opción no válida.")
    exit()

# Confirmar si se quieren mantener los cambios
confirm = input("¿Quieres mantener los cambios? (Y/N): ")

if confirm.lower() == 'n':
    # Revertir cambios
    for original_path, moved_path in moved_files:
        shutil.move(moved_path, original_path)
        print(f"Revertido: {os.path.basename(moved_path)} -> {original_path}")
    print("Todos los cambios han sido revertidos.")
else:
    print("Cambios confirmados y guardados.")

print("Proceso completo.")