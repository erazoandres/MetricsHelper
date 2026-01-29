from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os
from datetime import datetime
from PIL import Image

# URL de la hoja de cálculo
url = "https://docs.google.com/spreadsheets/d/1ReqI4-Cqhwgxw-srFFnUHmFtEn--UFePgFNMowArEis/edit?gid=102146275#gid=102146275"

# Configurar opciones del navegador
options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(options=options)

try:
    # 1. Navegar a la URL
    driver.get(url)
    time.sleep(6)
    
    # 2. Enviar Ctrl+F para abrir búsqueda
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.CONTROL + "f")
    time.sleep(2)
    
    # 3. Encontrar el input del buscador de Ctrl+F y escribir en él
    try:
        # Buscar específicamente el input con aria-label que contiene "Search" o es el del buscador
        search_input = driver.find_element(By.XPATH, "//input[@aria-label='Search in spreadsheet']")
        search_input.send_keys("soler")
        time.sleep(2)
    except:
        try:
            # Alternativa: buscar por role
            search_input = driver.find_element(By.XPATH, "//input[@role='searchbox']")
            search_input.send_keys("soler")
            time.sleep(2)
        except:
            # Si nada funciona, intenta el último input creado (que debería ser el de Ctrl+F)
            inputs = driver.find_elements(By.TAG_NAME, "input")
            if inputs:
                search_input = inputs[-1]
                search_input.send_keys("soler")
                time.sleep(2)
    
    # 4. Presionar Enter
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ENTER)
    time.sleep(3)
    
    # 5. Crear directorio de capturas (PRIMERO)
    screenshot_dir = "pantallazos"
    if not os.path.exists(screenshot_dir):
        os.makedirs(screenshot_dir)
    
    # 6. Capturar datos de las columnas 2, 3, 4 (B, C, D)
    try:
        time.sleep(2)  # Esperar a que se cargue completamente
        
        # Usar JavaScript para extraer los datos de la tabla
        script = """
        var datos = [];
        
        // Buscar todos los elementos con atributo data-value (celdas de Google Sheets)
        var celdas = document.querySelectorAll('[data-value]');
        console.log('Celdas encontradas:', celdas.length);
        
        // Alternativa 1: Usar aria-rowindex y aria-colindex
        var filas = document.querySelectorAll('[role="row"]');
        console.log('Filas con role row:', filas.length);
        
        // Buscar específicamente en la tabla de resultados
        var table = document.querySelector('[role="grid"]');
        if (table) {
            var rows = table.querySelectorAll('[role="row"]');
            console.log('Filas en grid:', rows.length);
            
            rows.forEach(function(row, rowIdx) {
                var cells = row.querySelectorAll('[role="gridcell"]');
                
                if (cells.length >= 4) {
                    var col2 = cells[1]?.textContent?.trim() || '';
                    var col3 = cells[2]?.textContent?.trim() || '';
                    var col4 = cells[3]?.textContent?.trim() || '';
                    
                    if (col2 || col3 || col4) {
                        datos.push({
                            col2: col2,
                            col3: col3,
                            col4: col4
                        });
                        console.log('Fila ' + rowIdx + ':', col2, col3, col4);
                    }
                }
            });
        }
        
        // Si no encontró datos, intentar con span.s1, span.s2, etc (formato de Google Sheets)
        if (datos.length === 0) {
            console.log('Intentando con selectores alternativos...');
            var cellsText = document.querySelectorAll('span[class^="s"]');
            console.log('Spans encontrados:', cellsText.length);
        }
        
        console.log('Datos finales:', JSON.stringify(datos));
        return {
            datos: datos,
            totalFilas: filas.length,
            debug: 'Captura completada'
        };
        """
        
        # Ejecutar JavaScript
        resultado = driver.execute_script(script)
        datos = resultado.get('datos', [])
        
        print(f"Debug - Total de filas: {resultado.get('totalFilas', 0)}")
        print(f"Datos capturados: {len(datos)} registros")
        
        # Guardar datos en archivo .txt (FUERA de pantallazos)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        datos_path = f"datos_soler_{timestamp}.txt"
        
        with open(datos_path, 'w', encoding='utf-8') as f:
            f.write("DATOS CAPTURADOS DE LA BÚSQUEDA: soler\n")
            f.write("=" * 80 + "\n\n")
            
            if len(datos) == 0:
                f.write("⚠️ No se encontraron datos en las columnas 2, 3, 4\n")
                f.write("Debug info:\n")
                f.write(f"  Total de filas encontradas: {resultado.get('totalFilas', 0)}\n")
                f.write(f"  {resultado.get('debug', '')}\n")
            else:
                for i, dato in enumerate(datos, 1):
                    f.write(f"Registro {i}:\n")
                    f.write(f"  Columna 2: {dato.get('col2', '')}\n")
                    f.write(f"  Columna 3: {dato.get('col3', '')}\n")
                    f.write(f"  Columna 4: {dato.get('col4', '')}\n")
                    f.write("-" * 80 + "\n\n")
        
        print(f"Archivo guardado en: {datos_path}")
        print(f"Total de registros: {len(datos)}")
        
    except Exception as e:
        print(f"Error al capturar datos: {e}")
        import traceback
        traceback.print_exc()
    
    # 7. Tomar pantallazo
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = os.path.join(screenshot_dir, f"soler_search_{timestamp}.png")
    driver.save_screenshot(screenshot_path)
    
    # 8. Recortar la imagen con las coordenadas especificadas
    # Coordenadas: x=65, y=711, ancho=1345, alto=169
    img = Image.open(screenshot_path)
    cropped_img = img.crop((65, 711, 65 + 1345, 711 + 169))
    cropped_path = os.path.join(screenshot_dir, f"soler_search_cropped_{timestamp}.png")
    cropped_img.save(cropped_path)
    print(f"Imagen recortada guardada en: {cropped_path}")
    
    # 9. Eliminar la imagen grande original
    os.remove(screenshot_path)
    print(f"Imagen original eliminada: {screenshot_path}")
    
    time.sleep(1)
    
finally:
    driver.quit()




