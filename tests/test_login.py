from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# 1. Abrir el navegador
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install())) 

# Caso 0
# 2. Ir a la URL https://the-internet.herokuapp.com/login
driver.get("https://the-internet.herokuapp.com/login")  

# 3. Realizar las acciones
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
# 4. Verificar
assert "secure" in driver.current_url
driver.get("https://the-internet.herokuapp.com/secure")

# Caso 1: Sad Path
driver.get("https://the-internet.herokuapp.com/login")
driver.find_element(By.ID, "username").send_keys("invalid_user")
driver.find_element(By.ID, "password").send_keys("invalid_password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
assert "secure" not in driver.current_url

#caso2: Limpiar campo username
# Caso 2
driver.get("https://the-internet.herokuapp.com/login")
campo = driver.find_element(By.ID, "username")
campo.clear()
campo.send_keys("tomsmith")
print("Valor del campo:", campo.get_attribute("value"))
assert campo.get_attribute("value") == "tomsmith"

#caso3: Verificar titulo
driver.get("https://the-internet.herokuapp.com/login")
assert "The Internet" in driver.title

# 5. Cerrar el navegador
driver.quit()