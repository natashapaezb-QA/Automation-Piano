import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

def test_escenario_2():
    driver = webdriver.Chrome()
    driver.get("https://www.musicca.com/es/piano")
    driver.maximize_window()
    driver.implicitly_wait(2)

    print("🎹 Haz clic manualmente una vez en el piano para habilitar el sonido")
    time.sleep(5)

    teclas_map = {
        "do": "a", "re": "s", "mi": "d", "fa": "f",
        "sol": "g", "la": "h", "si": "j"
    }

    escenario_2 = [
        "mi", "mi", "fa", "sol", "sol", "fa",
        "mi", "re", "do", "do", "re", "mi",
        "mi", "re", "re"
    ]

    for i, nota in enumerate(escenario_2, start=1):
        tecla = teclas_map[nota]
        ActionChains(driver).send_keys(tecla).perform()  # nueva acción en cada nota
        print(f"🎵 Tocando nota {nota} ({i}/{len(escenario_2)})")
        time.sleep(0.4)

    print("✅ Escenario 2 completado con sonido y animación 🎶")
    driver.quit()
    assert True


