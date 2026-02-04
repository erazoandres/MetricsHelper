
cd /d "%~dp0"
start "capturas" /min /b pythonw capturas.py
start "obtener_datos" /min /b pythonw obtener_datos.py
start "reporte" /min /b pythonw reporte.py
