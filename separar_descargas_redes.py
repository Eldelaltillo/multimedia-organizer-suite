"""
===============================================================================
SCRIPT: tiktok.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Separa y aísla archivos descargados de redes sociales (TikTok, Instagram, etc.) 
  de las fotos/videos originales de la cámara.

  Funcionamiento:
  1. Recorre recursivamente una carpeta y sus subcarpetas ('os.walk').
  2. Evalúa si el nombre del archivo inicia con el formato 'YYYYMMDD_HHMMSS' 
     (expresión regular: '^\d{8}_\d{6}').
  3. Si un archivo NO cumple este patrón (ej. nombres aleatorios de TikTok), 
     se extrae de su subcarpeta y se mueve a la carpeta objetivo 'tiktok'.
  4. Permite revertir todos los archivos a sus subcarpetas originales si se 
     elige 'N' al finalizar.
===============================================================================
"""

import os
import shutil
import re

# Directorio principal que contiene las carpetas AA-MM
source_folder = r"I:\Users\Daniela\Pictures\Backup Celu Dani 16-09-24\Nueva carpeta\Vid no medio"

# Expresión regular para archivos con el formato YYYYMMDD_HHmmss
regex = re.compile(r'^\d{8}_\d{6}')

# Carpeta 'tiktok' en el directorio principal
tiktok_folder = os.path.join(source_folder, 'tiktok')
moved_files = []  # Lista para guardar archivos movidos y sus ubicaciones originales

# Crear un directorio si no existe
def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

# Recorre todas las carpetas en el directorio principal
for root, dirs, files in os.walk(source_folder):
    # Solo procesar las carpetas que tienen archivos
    for filename in files:
        # Verifica si el archivo cumple con el formato de fecha YYYYMMDD_HHmmss
        if not regex.match(filename):
            # Si no cumple, moverlo a la carpeta 'tiktok'
            ensure_dir(tiktok_folder)  # Crear carpeta 'tiktok' si no existe
            source_file = os.path.join(root, filename)
            target_file = os.path.join(tiktok_folder, filename)
            
            # Mover archivo a la carpeta 'tiktok' y guardar su ubicación original
            shutil.move(source_file, target_file)
            moved_files.append((source_file, target_file))
            print(f"Movido: {filename} -> {tiktok_folder}")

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
