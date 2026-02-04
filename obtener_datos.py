import requests
import csv
import io
from datetime import datetime
import os

os.system("cls")

sheet_id = "1ON22GGLWw41W_7i_El1GFtA9QMB7b5G692r2Grgnfiw"
gid = "1839905253"

csv_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&gid={gid}"

response = requests.get(csv_url)

if response.status_code == 200:
    contenido = response.content.decode("utf-8")
    reader = csv.reader(io.StringIO(contenido))

    filas_filtradas = []
    fecha_hoy = datetime.now().strftime("%Y-%m-%d")

    for fila in reader:
        # Asegurarse de que tenga suficientes columnas
        if len(fila) > 10:
            columna_c = fila[2].lower()   # Columna C

            # Buscar "soler" en la columna C
            if "soler" in columna_c:
                g = fila[6]   # G
                i = fila[8]   # I
                k = fila[10]  # K

                if g and i and k:
                    filas_filtradas.append([g, i, k, fecha_hoy])

    archivo = "valores_yeferson_soler.csv"
    existentes = []

    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            existentes = list(csv.reader(f))

    nuevas_filas = []
    for fila in filas_filtradas:
        if fila not in existentes:
            nuevas_filas.append(fila)

    if nuevas_filas:
        with open(archivo, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(nuevas_filas)

