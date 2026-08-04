"""
===============================================================================
SCRIPT: CambiarGuion.py
PROPÓSITO:
  Recorre recursivamente un directorio (y sus subcarpetas) para buscar archivos
  cuyo nombre tenga un guion '-' exactamente en el noveno carácter (índice 8).
  Reemplaza dicho guion por un guion bajo '_' y le ofrece al usuario la opción 
  de confirmar o revertir todos los cambios realizados al finalizar la ejecución.

FUNCIONAMIENTO PASO A PASO:
  1. Define la ruta origen (`source_folder`).
  2. Con `os.walk`, explora cada carpeta y subcarpeta.
  3. Revisa si el archivo mide más de 9 caracteres y si el noveno carácter es '-'.
  4. Si cumple la condición, genera el nuevo nombre reemplazando '-' por '_'.
  5. Renombra el archivo y registra el cambio (ruta anterior y nueva) en una lista.
  6. Al terminar, solicita confirmación por consola:
     - Si el usuario ingresa 'y' o 'Y', se conservan los cambios.
     - Cualquier otra respuesta revierte automáticamente todos los nombres a 
       su estado original.
===============================================================================
"""

import os

# Directorio raíz donde están los archivos
source_folder = r"G:\Users\Edward\Fotos\2021\09"
moved_files = []  # Lista para almacenar los cambios realizados

# Función para renombrar archivos en todas las carpetas y subcarpetas
def rename_files():
    for foldername, subfolders, filenames in os.walk(source_folder):
        for filename in filenames:
            file_path = os.path.join(foldername, filename)

            if os.path.isfile(file_path) and len(filename) > 9:
                # Verifica si el '-' está exactamente en la novena posición
                if filename[8] == '-':
                    # Reemplaza el '-' por '_'
                    new_filename = filename[:8] + '_' + filename[9:]
                    new_file_path = os.path.join(foldername, new_filename)

                    try:
                        # Renombrar el archivo
                        os.rename(file_path, new_file_path)
                        print(f"Renombrado: {filename} -> {new_filename}")
                        # Almacenar el cambio en la lista
                        moved_files.append((new_file_path, file_path))  # Guardar nuevo y original
                    except Exception as e:
                        print(f"Error al renombrar {file_path}: {e}")

# Ejecutar la función de renombrado
rename_files()

# Confirmar si se quieren mantener los cambios
confirm = input("¿Deseas mantener los cambios? (Y/N): ")

if confirm.lower() == 'y':
    print("Cambios confirmados y guardados.")
else:
    # Revertir cambios
    for new_path, original_path in moved_files:
        if os.path.exists(new_path):  # Solo revertir si el nuevo archivo existe
            os.rename(new_path, original_path)
            print(f"Revertido: {os.path.basename(new_path)} -> {os.path.basename(original_path)}")
    print("Todos los cambios han sido revertidos.")

print("Proceso completo.")
