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
    
    # 6. Tomar pantallazo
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




