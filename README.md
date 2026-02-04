# Autopantallazos

Este proyecto automatiza la captura de pantallazos y la generación de reportes a partir de datos en CSV.

## Estructura del proyecto
- `capturas.py`: Script principal para capturas.
- `obtener_datos.py`: Obtención y procesamiento de datos.
- `reporte.py`: Generación de reportes.
- `valores_yeferson_soler.csv`: Archivo de datos de ejemplo.
- Carpeta `pantallazos/`: Almacena capturas y reportes generados.

## Instalación

1. Instala los requerimientos:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Ejecuta los scripts según la funcionalidad que necesites. Por ejemplo:

```bash
python capturas.py
```

Asegúrate de tener los archivos y carpetas necesarias en la estructura indicada.

---

## Guía para configurar tu clave SSH en GitHub

1. **Genera una nueva clave SSH:**
   ```bash
   ssh-keygen -t ed25519 -C "tu_email@ejemplo.com"
   ```
   Presiona Enter para aceptar la ubicación por defecto y asigna una contraseña si lo deseas.

2. **Agrega la clave SSH al agente:**
   ```bash
   eval $(ssh-agent -s)
   ssh-add ~/.ssh/id_ed25519
   ```

3. **Copia la clave pública:**
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```
   Copia el contenido que aparece.

4. **Agrega la clave a GitHub:**
   - Ve a GitHub > Settings > SSH and GPG keys > New SSH key.
   - Pega la clave copiada y guarda.

5. **Prueba la conexión:**
   ```bash
   ssh -T git@github.com
   ```
