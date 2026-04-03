from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By 
from selenium import webdriver
import time
from pathlib import Path

def save_full_screenshot(browser, BASE_DIR, screenshot_name):
    # Asegurarse de que la carpeta exista
    historical_dir = Path(f"{BASE_DIR}") / "historical_images"
    historical_dir.mkdir(parents=True, exist_ok=True)
    
    screenshot_path = historical_dir / screenshot_name

    try:
        browser.save_screenshot(str(screenshot_path))
        print(f"Screenshot guardada en: {screenshot_path}")
    except Exception as ex:
        print("Error al guardar el screenshot del paso 1")
        print(str(ex))
        
def scroll_to_element(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
    time.sleep(2)

def main():

    base_dir = "./"  # Directorio base para guardar las capturas de pantalla
    # Configurar opciones para el navegador Chrome
    options = Options()
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-notifications")
    options.add_argument("--enable-logging")
    options.add_argument("--v=1")
    options.add_argument("--headless")  # Ejecutar en modo headless (sin abrir una ventana del navegador)

    # Inicializar el controlador de Chrome con las opciones configuradas
    driver = webdriver.Chrome(options=options)

    # Navegar a la página de inicio de sesión (Abre un navegador Chrome y accede a la URL de inicio de sesión)
    driver.get("http://localhost:5173/auth/login")

    time.sleep(2) # esperar a que cargue por completo la pagina

    # captura 1
    screenshot_name = "captura 1.png"
    save_full_screenshot(driver, base_dir, screenshot_name)

    # busca el campo de correo electrónico y contraseña, ingresa las credenciales y haz clic en el botón de inicio de sesión
    email_field = driver.find_element(By.ID, "email")
    scroll_to_element(driver, email_field)  
    email_field.send_keys("mauriciotorti1@gmail.com")

    # captura 2
    screenshot_name = "captura 2.png"
    save_full_screenshot(driver, base_dir, screenshot_name)

    password_field = driver.find_element(By.ID, "password")
    scroll_to_element(driver, password_field)
    password_field.send_keys("123456789!")

    # captura 3
    screenshot_name = "captura 3.png"
    save_full_screenshot(driver, base_dir, screenshot_name)

    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    scroll_to_element(driver, login_button)
    login_button.click()

    # captura 4
    screenshot_name = "captura 4.png"
    save_full_screenshot(driver, base_dir, screenshot_name)

    try:
        # Esperar a que la página de inicio se cargue después del inicio de sesión
        time.sleep(2) # Ajusta el tiempo según sea necesario

        # captura 5
        screenshot_name = "captura 5.png"
        save_full_screenshot(driver, base_dir, screenshot_name)

        # Verificar si el usuario ha sido redirigido a la página de inicio
        if driver.current_url == "http://localhost:5173/dashboard":
            print("Inicio de sesión exitoso. Redirigido a la página de inicio.")
        else:
            print("Error: No se redirigió a la página de inicio después del inicio de sesión.")
    except Exception as e:
        # captura 6
        screenshot_name = "captura 6.png"
        save_full_screenshot(driver, base_dir, screenshot_name)
        
        print(f"Error durante la verificación del inicio de sesión: {e}")
    finally:
        driver.quit()



if __name__ == "__main__":
    main()


