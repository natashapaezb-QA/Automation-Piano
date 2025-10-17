from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# Configuración para evitar timeouts y problemas de conexión
chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--disable-dev-shm-usage")

service = Service()
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.set_page_load_timeout(60)
driver.get("https://www.musicca.com/es/piano")
driver.maximize_window()

print("🎹 Haz clic manualmente una vez en el piano para habilitar el sonido")
time.sleep(5)

# Mapeo de notas a teclas del teclado
teclas_map = {
    "do": "a",
    "re": "s",
    "mi": "d",
    "fa": "f",
    "sol": "g",
    "la": "h",
    "si": "j"
}

# Escenario 3 (nuevo tema, ritmo más fluido)
escenario_3 = [
    "mi", "fa", "sol", "sol", "fa", "mi", "re",
    "mi", "fa", "sol", "sol", "fa", "mi", "re",
    "do", "re", "mi", "mi", "re", "re"
]

for nota in escenario_3:
    tecla = teclas_map[nota]
    actions = ActionChains(driver)  # 🔹 Reiniciamos ActionChains en cada iteración
    actions.send_keys(tecla).perform()
    print(f"🎵 Tocando nota {nota}")
    time.sleep(0.4)

print("✅ Escenario 3 completado con sonido y animación 🎶")
driver.quit()
