"""
===============================================================================
SCRIPT: finalVid.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Limpia los nombres de archivos de video `.mp4` quitando la sufijo "_VID" 
  del final de sus nombres (por ejemplo, convierte "20240916_120000_VID.mp4" 
  en "20240916_120000.mp4").

  Manejo inteligente de duplicados:
  Si al quitar "_VID" el nuevo nombre ya existe en la misma carpeta (evitando 
  sobrescribir un archivo previo), no da error: en su lugar, mueve el video 
  a una carpeta llamada "copia" y le añade un contador numérico 
  (ej. "20240916_120000_copia_1.mp4").

FUNCIONAMIENTO PASO A PASO:
  1. Define la ruta origen (`source_folder`) y crea una carpeta "copia" dentro de ella.
  2. Recorre recursivamente todas las carpetas y subcarpetas buscando archivos `.mp4`.
  3. Si un archivo termina en `_VID.mp4`:
     - Intenta renombrarlo quitando el `_VID`.
     - Si no hay conflicto, registra el cambio en una lista para posible reversión.
     - Si se produce un `FileExistsError` (el nombre ya existía), lo mueve a la 
       carpeta "copia" asignándole un sufijo enumerado único (`_copia_1`, `_copia_2`, etc.).
  4. Al finalizar, pide confirmación por consola:
     - Si el usuario responde 'N' o 'n', revierte el renombrado de los archivos que 
       se modificaron en su ubicación original (nota: los movidos a "copia" no 
       se revierten automáticamente en este bloque).
===============================================================================
"""

import os
import shutil

# Directorio raíz donde están los archivos .mp4
source_folder = r"D:\Users\Daniela\Pictures\Backup Celu Dani 16-09-24"
copy_folder = os.path.join(source_folder, "copia")  # Carpeta para archivos duplicados
moved_files = []  # Lista para registrar los cambios hechos

# Crear carpeta "copia" si no existe
if not os.path.exists(copy_folder):
    os.makedirs(copy_folder)

# Función para renombrar archivos en todas las carpetas y subcarpetas
def rename_files():
    for foldername, subfolders, filenames in os.walk(source_folder):
        for filename in filenames:
            if filename.endswith(".mp4"):
                file_path = os.path.join(foldername, filename)

                # Si el archivo tiene "_VID" al final del nombre (antes de la extensión)
                if filename.endswith("_VID.mp4"):
                    new_filename = filename.replace("_VID.mp4", ".mp4")
                    new_file_path = os.path.join(foldername, new_filename)

                    try:
                        # Renombrar archivo
                        os.rename(file_path, new_file_path)
                        print(f"Renombrado: {filename} -> {new_filename}")
                        moved_files.append((file_path, new_file_path))

                    except FileExistsError:
                        # Si ya existe un archivo con el mismo nombre, mover a "copia"
                        copy_file_path = os.path.join(copy_folder, new_filename)
                        unique_copy_file_path = copy_file_path

                        # Asegurarse de que el archivo no colisione con otro en la carpeta "copia"
                        counter = 1
                        while os.path.exists(unique_copy_file_path):
                            unique_copy_file_path = os.path.join(copy_folder, f"{new_filename.split('.')[0]}_copia_{counter}.mp4")
                            counter += 1

                        # Mover el archivo duplicado a la carpeta "copia" con un nuevo nombre
                        shutil.move(file_path, unique_copy_file_path)
                        print(f"Archivo duplicado: {filename} movido a {unique_copy_file_path}")

# Confirmar si se quieren mantener los cambios
def confirm_changes():
    confirm = input("¿Quieres mantener los cambios? (Y/N): ").lower()

    if confirm == 'n':
        # Revertir cambios
        for original_path, new_path in moved_files:
            shutil.move(new_path, original_path)
            print(f"Revertido: {os.path.basename(new_path)} -> {original_path}")
        print("Todos los cambios han sido revertidos.")
    else:
        print("Cambios confirmados y guardados.")

# Llamada a la función principal
rename_files()
confirm_changes()

print("Proceso completo.")
