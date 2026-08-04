"""
===============================================================================
SCRIPT: renombrar_videos.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Limpia los nombres de fotos y videos eliminando los prefijos estándar de Android 
  ('VID_' y 'IMG_').

  - Transforma 'IMG_20220915_120000.jpg' -> '20220915_120000.jpg'
  - Transforma 'VID_20220915_120000.mp4' -> '20220915_120000.mp4'
  
  Manejo de duplicados:
  Si ya existe un archivo con el nuevo nombre, el archivo en conflicto se mueve
  a una subcarpeta llamada 'copia' para evitar sobrescribir información.

  Sistema de seguridad:
  Guarda un historial de cambios en memoria para permitir revertir la operación
  si eliges 'N' al finalizar la ejecución.
===============================================================================
"""

import os
import shutil

# Directorio donde están los videos e imágenes
source_folder = r"D:\Users\Edward\Fotos\2022\09- AndresCepeda DuaLipa y Cordillera\09 Andres Cepeda"
copy_folder = os.path.join(source_folder, "copia")

# Crear la carpeta 'copia' si no existe
if not os.path.exists(copy_folder):
    os.makedirs(copy_folder)

# Diccionario para guardar el historial de cambios y poder revertir
renamed_history = {}
moved_history = {}

# Recorre los archivos en la carpeta
for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    # Verifica si es un archivo (ignora carpetas)
    if os.path.isfile(file_path):
        new_filename = None

        # Remover prefijos 'VID_' o 'IMG_'
        if filename.startswith("VID_"):
            new_filename = filename.replace("VID_", "", 1)
        elif filename.startswith("IMG_"):
            new_filename = filename.replace("IMG_", "", 1)
        else:
            # Si no tiene esos prefijos, se omite
            continue

        new_file_path = os.path.join(source_folder, new_filename)

        try:
            # Intentar renombrar el archivo en el mismo lugar
            os.rename(file_path, new_file_path)
            renamed_history[new_file_path] = file_path
            print(f"Renombrado: {filename} -> {new_filename}")

        except FileExistsError:
            # Si el archivo destino ya existe, mover a la carpeta 'copia'
            copy_file_path = os.path.join(copy_folder, new_filename)
            shutil.move(file_path, copy_file_path)
            moved_history[copy_file_path] = file_path
            print(f"Conflicto con {filename}. Movido a 'copia' como {new_filename}")

# --- Sistema de confirmación / Reversión ---
if renamed_history or moved_history:
    confirmation = input("\n¿Deseas mantener los cambios? (Y/N): ").strip().upper()
    
    if confirmation == "N":
        print("\nRevirtiendo cambios...")
        
        # Revertir archivos renombrados
        for new_path, orig_path in renamed_history.items():
            if os.path.exists(new_path):
                os.rename(new_path, orig_path)
                
        # Revertir archivos movidos a 'copia'
        for copy_path, orig_path in moved_history.items():
            if os.path.exists(copy_path):
                shutil.move(copy_path, orig_path)
                
        print("Todos los cambios han sido revertidos exitosamente.")
    else:
        print("Cambios confirmados. Proceso finalizado.")
else:
    print("No se encontraron archivos con prefijos 'VID_' o 'IMG_' para procesar.")