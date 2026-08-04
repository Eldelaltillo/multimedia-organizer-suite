"""
===============================================================================
SCRIPT: organizar_fotos.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Clasifica y agrupa automáticamente archivos (fotos y videos) en carpetas 
  basándose en su fecha de última modificación (`mtime`).

  Opciones de organización:
  1. Por Mes: Crea subcarpetas con formato "AA-MM" (ej: "22-09" para Septiembre 2022) 
     y mueve allí los archivos.
  2. Por Día: Crea subcarpetas con formato "AA-MM-DD" (ej: "22-09-18") y clasifica 
     los archivos por su fecha exactas de captura/creación.

FUNCIONAMIENTO PASO A PASO:
  1. Define el directorio origen (`source_folder`).
  2. Pregunta al usuario por consola la modalidad deseada ('mes' o 'dia').
  3. Lee los archivos que están en la raíz de la carpeta (no entra a subcarpetas):
     - Lee la fecha de modificación del archivo (`os.path.getmtime`).
     - Genera el nombre de carpeta destino según la opción elegida.
     - Crea la subcarpeta si aún no existe.
     - Mueve el archivo y registra la ruta original y la nueva.
  4. Muestra un selector de confirmación:
     - Si el usuario responde 'N' o 'n', revierte el movimiento devolviendo 
       todos los archivos a la raíz de la carpeta origen.
===============================================================================
"""

import os
import shutil
from datetime import datetime

# Directorio donde están las fotos y videos
source_folder = r"G:\Users\Edward\Fotos\2022\09- AndresCepeda DuaLipa y Cordillera\09 Andres Cepeda"
moved_files = []  # Lista para guardar archivos movidos y sus ubicaciones originales

# Crear un directorio si no existe
def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

# Función para organizar por mes
def organize_by_month():
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        if os.path.isfile(file_path):
            # Obtener la fecha de modificación del archivo
            modified_time = os.path.getmtime(file_path)
            modified_date = datetime.fromtimestamp(modified_time)

            # Formatear la fecha en AA-MM
            folder_name = modified_date.strftime('%y-%m')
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
            # Obtener la fecha de modificación del archivo
            modified_time = os.path.getmtime(file_path)
            modified_date = datetime.fromtimestamp(modified_time)

            # Formatear la fecha en AA-MM-DD
            folder_name = modified_date.strftime('%y-%m-%d')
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
