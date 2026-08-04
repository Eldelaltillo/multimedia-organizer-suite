"""
===============================================================================
SCRIPT: TempCambiarNombreFotos2014.py

¿PARA QUÉ SIRVE ESTE SCRIPT? (CASO DE USO):
  Corrige nombres de archivos desfasados en el tiempo debido a errores de reloj 
  en la cámara/teléfono (ej. batería agotada o fecha desconfigurada).

  Funcionamiento:
  1. Lee el nombre del archivo asumiendo el formato 'YYYYMMDD_HHMMSS'.
  2. Le suma un tiempo específico usando 'timedelta' (días, horas, minutos, segundos).
  3. Muestra una VISTA PREVIA antes de ejecutar cualquier cambio.
  4. Ofrece un mecanismo instantáneo para deshacer la operación si el resultado 
     no es el deseado.

  Ejemplo:
  Nombre con desfase: '20140101_100000.jpg' + (197d 22h 36m 51s)
  Nombre corregido:   '20140718_083651.jpg'
===============================================================================
"""

import os
from datetime import datetime, timedelta

# 1. Configuración de la ruta
folder_path = r'D:\Users\Edward\Fotos\2015\Mod\Prueba' 

# 2. Definir el nuevo desfase calculado (Diferencia: 197 días, 22h, 36m, 51s)
# Usamos '+' porque el nombre del archivo está atrasado
time_offset = timedelta(days=197, hours=22, minutes=36, seconds=51)

def rename_photos():
    if not os.path.exists(folder_path):
        print(f"Error: La ruta '{folder_path}' no existe.")
        return

    archivos_a_renombrar = []
    
    print("--- VISTA PREVIA DE CAMBIOS (NUEVO DESFASE) ---")
    for filename in os.listdir(folder_path):
        name_part, extension = os.path.splitext(filename)
        
        try:
            current_time = datetime.strptime(name_part, "%Y%m%d_%H%M%S")
            # AQUÍ SUMAMOS el desfase para llegar a la fecha real de 2015
            real_time = current_time + time_offset
            
            new_name = real_time.strftime("%Y%m%d_%H%M%S") + extension
            archivos_a_renombrar.append((filename, new_name))
            print(f"SE CAMBIARÁ: {filename}  -->  {new_name}")
            
        except ValueError:
            continue 

    if not archivos_a_renombrar:
        print("No se encontraron archivos válidos.")
        return

    print("\n" + "="*40)
    confirmacion = input(f"¿Aplicar estos {len(archivos_a_renombrar)} cambios? (Y/N): ").strip().upper()

    if confirmacion == 'Y':
        for viejo, nuevo in archivos_a_renombrar:
            os.rename(os.path.join(folder_path, viejo), os.path.join(folder_path, nuevo))
        print("\n¡Listo! Nombres corregidos.")
        
        deshacer = input("\n¿Quieres deshacer los cambios? (Y/N): ").strip().upper()
        if deshacer == 'Y':
            for viejo, nuevo in archivos_a_renombrar:
                os.rename(os.path.join(folder_path, nuevo), os.path.join(folder_path, viejo))
            print("Revertido.")
    else:
        print("\nOperación cancelada.")

if __name__ == "__main__":
    rename_photos()