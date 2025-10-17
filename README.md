🎹 Proyecto de Automatización - Piano Interactivo (Musicca)

Objetivo:
Automatizar con Selenium el sitio https://www.musicca.com/es/piano
 para ejecutar diferentes secuencias de notas musicales y validar que las teclas se activen visualmente al ser presionadas.

⚙️ Tecnologías utilizadas

Lenguaje: Python 3.13

Framework de automatización: Selenium WebDriver

Ejecución de tests: Pytest (no funcional al 100%)

Navegador: Google Chrome

🧱 Estructura del proyecto

pages/piano_page.py: contiene los métodos para interactuar con el piano.

tests/test_escenario1.py: secuencia de notas del primer escenario.

tests/test_escenario2.py: secuencia de notas del segundo escenario.

tests/test_escenario3.py: secuencia de notas del tercer escenario.

pytest.ini: configuración de Pytest.

requirements.txt: dependencias del proyecto.

🚧 Problemas encontrados

Durante la ejecución se identificaron los siguientes inconvenientes:

Pytest no ejecuta los tests automáticamente.

El comando pytest -v muestra “collected 0 items”.

Esto se debe a que el proyecto usa funciones que abren un navegador y requieren interacción manual (clic en el piano para habilitar sonido), lo que rompe el flujo de ejecución continua que Pytest espera.

Al ejecutar los scripts directamente con Python (python tests/test_escenario1.py), los escenarios funcionan correctamente (el piano suena y se visualiza la animación).

No se puede automatizar el sonido completamente.

Musicca exige un clic manual en el piano por políticas de navegador (no permite autoplay sin interacción).

Esto impide que Selenium habilite el audio de forma automática.

No se generan reportes HTML debido al punto anterior.

Como Pytest no detecta los tests correctamente, no se generan reportes de ejecución.

✅ Resultados obtenidos

Los tres escenarios fueron ejecutados exitosamente con Selenium.

Las teclas del piano se presionan visualmente en el navegador.

Se logra reproducir sonido tras habilitarlo manualmente al inicio.

Los scripts están estructurados siguiendo buenas prácticas (modularización y patrón Page Object básico).

▶️ Ejecución manual