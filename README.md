# 📸 Multimedia Organizer Suite (Python)

Una colección de scripts en Python diseñados para limpiar, estandarizar, corregir metadatos y organizar colecciones masivas de fotografías y videos de respaldos personales o discos externos.

---

## 🚀 Características Principales

- **Organización por Metadatos Reales:** Lectura de datos EXIF (fotos) y cabeceras de medios vía `Hachoir` / `Pillow` (videos) evitando depender de la fecha del sistema.
- **Sistemas de Reversión Segura (`Y/N`):** Registro de cambios en memoria para permitir deshacer operaciones de renombrado o movimiento en un solo paso.
- **Manejo Inteligente de Conflictos:** Evita sobrescribir archivos duplicados aislándolos en carpetas de resguardo (`copia/` o `desconocido/`).
- **Filtrado por Expresiones Regulares:** Separación de descargas de redes sociales (TikTok, WhatsApp) de las tomas originales de la cámara.

---

## 📁 Índice de Scripts

| # | Nombre del Script | Descripción / Caso de Uso |
| :-: | :--- | :--- |
| **1** | `reemplazar_guion_posicion_9.py` | Estandariza nombres cambiando `-` por `_` en el noveno carácter del archivo. |
| **2** | `replicar_estructura_disco_externo.py` | Clona el árbol de carpetas de la PC en un disco externo y organiza archivos sueltos. |
| **3** | `limpiar_sufijo_vid.py` | Elimina el sufijo `_VID` al final de videos `.mp4` y gestiona duplicados en `copia/`. |
| **4** | `organizar_por_fecha_sistema.py` | Clasifica archivos en carpetas por mes (`AA-MM`) o día (`AA-MM-DD`) usando la fecha de modificación (`mtime`). |
| **5** | `organizar_fotos_exif.py` | Clasifica por fecha EXIF real (usa la fecha del sistema como alternativa si no hay EXIF). |
| **6** | `organizar_multimedia_estricto.py` | Clasificación estricta usando únicamente metadatos reales; si falla, mueve a la carpeta `desconocido/`. |
| **7** | `renombrar_por_fecha_milisegundos.py` | Renombra a `YYYYMMDD_HHMMSSms` leyendo milisegundos precisos para evitar colisiones en ráfagas. |
| **8** | `limpiar_prefijos_camara.py` | Remueve los prefijos estándar de Android (`IMG_` y `VID_`) al inicio de los nombres. |
| **9** | `temp_corregir_desfase_reloj_fotos2014.py` | Aplica un `timedelta` a los nombres cuando el reloj de la cámara estuvo mal configurado. |
| **10** | `separar_descargas_redes.py` | Mueve a la carpeta `tiktok/` los archivos que no cumplen el patrón de cámara `YYYYMMDD_HHMMSS`. |

---

## 🛠️ Requisitos e Instalación

### Prerrequisitos
Asegúrate de tener instalado **Python 3.8+**.

### Dependencias
Algunos scripts utilizan librerías externas para la lectura de metadatos avanzados (`HEIC`, `EXIF` y contenedores de video). Puedes instalarlas ejecutando:

```bash
pip install Pillow pillow-heif hachoir

```

*(Opcional: Si utilizas comprobación de integridad de video, se requiere tener instalada la herramienta de sistema `ffmpeg`).*

---

## 💻 Uso General

1. Abre el script que deseas ejecutar y edita la variable `source_folder` (o la ruta de origen según corresponda) con la ruta de tu carpeta:
```python
source_folder = r"D:\TusFotos\RutaDeEjemplo"

```


2. Ejecuta el script desde tu terminal:
```bash
python renombrar_por_fecha_milisegundos.py

```


3. Revisa la vista previa o los logs en pantalla y responde al prompt interactivo al finalizar (`Y` para confirmar, `N` para revertir).

---

## 🛡️ Licencia

Este proyecto está bajo la Licencia MIT. Siéntete libre de modificarlo y adaptar los scripts a tus propias necesidades de respaldo.

```

```