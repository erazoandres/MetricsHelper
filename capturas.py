from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os
from datetime import datetime
from PIL import Image, ImageGrab

# URL de la hoja de cálculo
url = "https://docs.google.com/spreadsheets/d/1ON22GGLWw41W_7i_El1GFtA9QMB7b5G692r2Grgnfiw/edit?gid=1839905253#gid=1839905253"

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
    
    # 5. Crear directorio de capturas con fecha (PRIMERO)
    screenshot_date = datetime.now().strftime("%Y-%m-%d")
    screenshot_dir = os.path.join("pantallazos", screenshot_date)
    if not os.path.exists(screenshot_dir):
        os.makedirs(screenshot_dir)
    
    # 6. Tomar pantallazo
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = os.path.join(screenshot_dir, f"captura_completa_{timestamp}.png")
    driver.save_screenshot(screenshot_path)
    
    # 8. Recortar la imagen con las coordenadas especificadas
    # Coordenadas: x=65, y=711, ancho=1345, alto=169
    img = Image.open(screenshot_path)
    cropped_img = img.crop((65, 711, 65 + 1345, 711 + 169))
    cropped_path = os.path.join(screenshot_dir, f"captura_recortada_{timestamp}.png")
    cropped_img.save(cropped_path)
    print(f"Imagen recortada guardada en: {cropped_path}")
    
    # 9. Guardar la imagen original completa
    print(f"Imagen original guardada en: {screenshot_path}")
    
    # 10. Capturar pantallazo de la barra de tareas
    # La barra de tareas está en la parte inferior (generalmente desde y=1080 en pantalla 1920x1080)
    taskbar_screenshot = ImageGrab.grab()
    taskbar_width, taskbar_height = taskbar_screenshot.size
    taskbar_y_start = taskbar_height - 40  # Últimos 40 píxeles (altura típica de barra de tareas)
    taskbar_cropped = taskbar_screenshot.crop((0, taskbar_y_start, taskbar_width, taskbar_height))
    taskbar_path = os.path.join(screenshot_dir, f"barra_tareas_{timestamp}.png")
    taskbar_cropped.save(taskbar_path)
    print(f"Pantallazo de barra de tareas guardado en: {taskbar_path}")
    
    # 11. Combinar imagen del navegador con la barra de tareas al borde inferior
    browser_img = Image.open(screenshot_path)
    taskbar_img = Image.open(taskbar_path)
    
    # Redimensionar barra de tareas si es necesario para que coincida con el ancho
    if taskbar_img.width != browser_img.width:
        taskbar_img = taskbar_img.resize((browser_img.width, taskbar_img.height))
    
    # Crear imagen combinada
    combined_height = browser_img.height + taskbar_img.height
    combined_img = Image.new('RGB', (browser_img.width, combined_height))
    combined_img.paste(browser_img, (0, 0))
    combined_img.paste(taskbar_img, (0, browser_img.height))
    
    combined_path = os.path.join(screenshot_dir, f"captura_final_{timestamp}.png")
    combined_img.save(combined_path)
    print(f"Imagen combinada guardada en: {combined_path}")
    
    # Eliminar las imágenes originales que1 ya no son necesarias
    os.remove(screenshot_path)
    os.remove(taskbar_path)
    print("Imágenes originales eliminadas después de combinar.")
    
    time.sleep(1)
    
finally:
    driver.quit()




