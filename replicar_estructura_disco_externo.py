"""
===============================================================================
SCRIPT: estructura.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Sirve para organizar un disco externo desordenado copiando únicamente la 
  ESTRUCTURA DE CARPETAS que tienes en tu PC, sin tener que volver a copiar 
  todos los archivos desde la computadora.

  EJEMPLO PRÁCTICO:
  - En tu PC tienes las fotos ordenadas así: 
      "Fotos/2024/Vacaciones/foto1.jpg"
  - En tu disco externo tienes esa misma "foto1.jpg" pero regada en la raíz o 
    en una carpeta desordenada.
  
  Lo que hace el script es:
  1. Crear la carpeta "Fotos/2024/Vacaciones/" en el disco externo.
  2. Buscar "foto1.jpg" dentro del disco externo y MOVERLA a esa nueva carpeta.

FUNCIONAMIENTO PASO A PASO:
  1. Recorre la carpeta bien organizada de tu PC (`source_directory`).
  2. Replica (hace un espejo de) todas las carpetas y subcarpetas vacías 
     en el disco externo (`current_backup_directory`).
  3. Para cada archivo del modelo ordenado, busca dónde está metido dentro 
     del disco externo y lo mueve internamente a su carpeta correspondiente.
===============================================================================
"""

import os
import shutil

def organizar_archivos(source_structure, current_backup_structure):
    for foldername, subfolders, filenames in os.walk(source_structure):
        # Obtener la ruta relativa desde la carpeta fuente
        relative_path = os.path.relpath(foldername, source_structure)
        # Crear la misma estructura en el disco duro externo
        target_folder = os.path.join(current_backup_structure, relative_path)
        os.makedirs(target_folder, exist_ok=True)

        for filename in filenames:
            source_file = os.path.join(foldername, filename)
            target_file = os.path.join(target_folder, filename)

            # Verificar si el archivo ya existe en la ubicación de destino
            if os.path.exists(target_file):
                print(f"El archivo ya existe en: {target_file}. Se omitirá.")
            else:
                # Buscar el archivo en la ubicación actual del disco duro externo
                for root, dirs, files in os.walk(current_backup_structure):
                    if filename in files:
                        current_file_path = os.path.join(root, filename)
                        shutil.move(current_file_path, target_file)
                        print(f"Movido: {current_file_path} a {target_file}")
                        break  # Salir del bucle una vez movido el archivo

# Cambia estas rutas según tus necesidades
source_directory = r"D:\Users\Daniela\Pictures\Backup Celu Dani 16-09-24"  # Estructura de tu PC
current_backup_directory = r"I:\Fotos Dani"  # Ubicación actual en el disco

organizar_archivos(source_directory, current_backup_directory)
