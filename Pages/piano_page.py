from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PianoPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    notas_map = {
        "do": "1c",
        "re": "1d",
        "mi": "1e",
        "fa": "1f",
        "sol": "1g",
        "la": "2a",
        "si": "2b"
    }

    def test_abrir_pagina(self):
        self.driver.get("https://www.musicca.com/es/piano")
        self.driver.maximize_window()
        

    def test_tocar_nota(self, nota):
        data_note = self.notas_map[nota]
        elemento = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f'[data-note="{data_note}"]')))
        self.driver.execute_script("arguments[0].click();", elemento)
        assert True

    def test_tocar_secuencia(self, secuencia):
        for nota in secuencia:
            self.tocar_nota(nota)
        assert True
