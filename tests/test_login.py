from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# 1. Abrir el navegador
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install())) 

# 2. Ir a la URL https://the-internet.herokuapp.com/login
driver.get("https://the-internet.herokuapp.com/login")  

# 3. Realizar las acciones
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

# 4. Verificar
assert "secure" in driver.current_url

# 5. Cerrar el navegador
driver.quit()