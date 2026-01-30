import requests
import csv
import io
from datetime import datetime
import os

# ID de la hoja y GID de la pestaña
sheet_id = "1ReqI4-Cqhwgxw-srFFnUHmFtEn--UFePgFNMowArEis"
gid = "102146275"

# URL de exportación directa a CSV
csv_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&gid={gid}"

response = requests.get(csv_url)
if response.status_code == 200:
    contenido = response.content.decode('utf-8')
    reader = csv.reader(io.StringIO(contenido))
    filas_filtradas = []
    fecha_hoy = datetime.now().strftime('%Y-%m-%d')
    for fila in reader:
        for i, celda in enumerate(fila):
            if 'yeferson soler' in celda.lower():
                # Tomar los 3 valores siguientes al nombre
                valores = fila[i+1:i+4]
                if len(valores) == 3:
                    valores.append(fecha_hoy)
                    filas_filtradas.append(valores)
    # Leer el archivo existente si existe
    archivo = "valores_yeferson_soler.csv"
    existentes = []
    if os.path.exists(archivo):
        with open(archivo, "r", encoding='utf-8') as f:
            existentes = list(csv.reader(f))
    # Solo agregar si no existe una fila con misma fecha y mismos valores de retención
    nuevas_filas = []
    for fila in filas_filtradas:
        existe = any(fila == existente for existente in existentes)
        if not existe:
            nuevas_filas.append(fila)
    if nuevas_filas:
        with open(archivo, "a", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(nuevas_filas)
        print(f"{len(nuevas_filas)} fila(s) nueva(s) agregada(s) a {archivo}")
    else:
        print("No se agregaron filas porque ya existen con la misma fecha y valores de retención.")
else:
    print(f"Error al descargar los datos: {response.status_code}")