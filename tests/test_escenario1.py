import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

def test_escenario_1():
    driver = webdriver.Chrome()
    driver.get("https://www.musicca.com/es/piano")
    driver.maximize_window()

    print("🎹 Haz clic manualmente una vez en el piano para habilitar el sonido")
    time.sleep(5)

    teclas_map = {
        "do": "a", "re": "s", "mi": "d", "fa": "f",
        "sol": "g", "la": "h", "si": "j"
    }

    escenario_1 = ["si", "si", "do", "re", "re", "do", "si", "la", "sol", "sol", "la", "si", "si", "la", "la"]

    for nota in escenario_1:
        tecla = teclas_map[nota]
        ActionChains(driver).send_keys(tecla).perform()
        print(f"🎵 Tocando nota {nota}")
        time.sleep(0.4)

    driver.quit()
    assert True
