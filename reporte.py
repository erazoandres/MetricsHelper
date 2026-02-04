import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import os
from datetime import datetime

# Leer los datos del archivo CSV
df = pd.read_csv('valores_yeferson_soler.csv', header=None, names=['retention1', 'retention2', 'retention3', 'fecha'])

# Eliminar el símbolo % y convertir a float
for col in ['retention1', 'retention2', 'retention3']:
	df[col] = df[col].str.replace('%', '').astype(float)

# Convertir la columna fecha a datetime
df['fecha'] = pd.to_datetime(df['fecha'])

# Agrupar por semana y calcular el promedio semanal
df['semana'] = df['fecha'].dt.to_period('W').apply(lambda r: r.start_time)
df_semana = df.groupby('semana')[['retention1', 'retention2', 'retention3']].mean().reset_index()


# Crear la figura y el eje con fondo negro
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(9, 5))
fig.patch.set_facecolor('black')
ax.set_facecolor('black')

# Graficar líneas semanales
colores = ['#1f77b4', '#ff7f0e', '#2ca02c']
labels = ['Retention 1', 'Retention 2', 'Retention 3']
for col, color, label in zip(['retention1', 'retention2', 'retention3'], colores, labels):
    ax.plot(df_semana['semana'], df_semana[col], color=color, linewidth=2.5, label=label)

# Mejorar etiquetas del eje X (menos fechas)
ax.xaxis.set_major_locator(mdates.AutoDateLocator(maxticks=10))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
plt.setp(ax.get_xticklabels(), rotation=30, ha='right', fontsize=10)


# Mejorar fuentes y diseño para fondo negro
ax.set_xlabel('Semana', fontsize=14, fontweight='bold', color='white')
ax.set_ylabel('Retención (%)', fontsize=14, fontweight='bold', color='white')
ax.set_title('Análisis de Retención Semanal', fontsize=18, fontweight='bold', color='white', pad=20)
ax.legend(fontsize=12, facecolor='black', edgecolor='white', labelcolor='white')
ax.grid(True, linestyle='--', alpha=0.5, color='gray')
ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')
fig.tight_layout(pad=2)

# Guardar el gráfico como imagen en carpeta pantallazos/reportes con nombre único
output_dir = os.path.join('pantallazos', 'reportes')
os.makedirs(output_dir, exist_ok=True)
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
output_path = os.path.join(output_dir, f'analisis_retencion_{timestamp}.png')
plt.savefig(output_path, dpi=150)
plt.show()