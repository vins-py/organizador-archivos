from pathlib import Path
import shutil


CARPETA_A_ORGANIZAR = Path(".")

MODO_PRUEBA = False


tipos_archivos = {
    "PDFs": [".pdf"],
    "Excel": [".xlsx", ".xls", ".csv"],
    "Word": [".docx", ".doc"],
    "PowerPoint": [".pptx", ".ppt"],
    "Imagenes": [".jpg", ".jpeg", ".png", ".webp", ".gif"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav", ".m4a"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    "Textos": [".txt"],
}


def obtener_carpeta_destino(extension):
    for carpeta, extensiones in tipos_archivos.items():
        if extension in extensiones:
            return carpeta

    return "Otros"


def obtener_nombre_disponible(ruta_destino):
    if not ruta_destino.exists():
        return ruta_destino

    contador = 1

    while True:
        nuevo_nombre = f"{ruta_destino.stem} ({contador}){ruta_destino.suffix}"
        nueva_ruta = ruta_destino.with_name(nuevo_nombre)

        if not nueva_ruta.exists():
            return nueva_ruta

        contador = contador + 1


def organizar_archivos():
    archivos_movidos = 0
    archivos_omitidos = 0
    resumen = {}

    for archivo in CARPETA_A_ORGANIZAR.iterdir():

        if archivo.is_dir():
            continue

        if archivo.name == Path(__file__).name:
            continue

        extension = archivo.suffix.lower()

        if extension == "":
            carpeta_destino_nombre = "Sin_extension"
        else:
            carpeta_destino_nombre = obtener_carpeta_destino(extension)

        carpeta_destino = CARPETA_A_ORGANIZAR / carpeta_destino_nombre
        carpeta_destino.mkdir(exist_ok=True)

        ruta_final = carpeta_destino / archivo.name
        ruta_final = obtener_nombre_disponible(ruta_final)

        if MODO_PRUEBA:
            print(f"[PRUEBA] {archivo.name} se movería a {carpeta_destino_nombre}")
        else:
            shutil.move(str(archivo), str(ruta_final))
            print(f"{archivo.name} movido a {carpeta_destino_nombre}")

        archivos_movidos = archivos_movidos + 1

        if carpeta_destino_nombre in resumen:
            resumen[carpeta_destino_nombre] = resumen[carpeta_destino_nombre] + 1
        else:
            resumen[carpeta_destino_nombre] = 1

    print("----------------------")

    if MODO_PRUEBA:
        print("Modo prueba activado. No se movió ningún archivo.")
    else:
        print("Organización terminada.")

    print(f"Archivos procesados: {archivos_movidos}")
    print(f"Archivos omitidos: {archivos_omitidos}")

    print("----- RESUMEN -----")

    if resumen:
        for carpeta, cantidad in resumen.items():
            print(f"{carpeta}: {cantidad}")
    else:
        print("No había archivos nuevos para organizar.")


organizar_archivos()