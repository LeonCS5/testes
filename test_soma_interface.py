import os
import unittest
from selenium import webdriver

from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService

from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Caminho do Firefox (ajuste para o seu computador)
FIREFOX_PATH = r"C:\Users\aluno\AppData\Local\Mozilla Firefox\firefox.exe"

BROWSERS = ["chrome", "firefox", "edge"]


class TestSomaInterfaceVisivel(unittest.TestCase):

    def iniciar_driver(self, browser):

        print(f"\n===== Iniciando testes no navegador: {browser.upper()} =====")

        try:
            if browser == "chrome":
                options = ChromeOptions()
                options.add_argument("--headless=new")
                service = ChromeService(ChromeDriverManager().install())
                return webdriver.Chrome(service=service, options=options)

            elif browser == "firefox":
                options = FirefoxOptions()
                options.add_argument("--headless")  # ou remova para ver o navegador
                options.binary_location = FIREFOX_PATH
                service = FirefoxService(executable_path="geckodriver.exe")
                return webdriver.Firefox(service=service, options=options)

            elif browser == "edge":
                try:
                    options = EdgeOptions()
                    options.add_argument("--headless=new")  # remove se quiser ver o navegador
                    # NÃO passe binary_location, deixa o Selenium achar automaticamente
                    service = EdgeService(EdgeChromiumDriverManager().install())
                    driver = webdriver.Edge(service=service, options=options)
                    return driver
                except Exception as e:
                    print(f"⚠️ Não foi possível iniciar EDGE: {e}")
                    return None
            
        except Exception as e:
            print(f"⚠️ Não foi possível iniciar {browser.upper()}: {e}")
            return None

    def executar_teste(self, driver):

        base_dir = os.path.dirname(os.path.abspath(__file__))
        html_file_path = os.path.abspath(os.path.join(base_dir, "soma.html"))

        driver.get(f"file:///{html_file_path}")

        input1 = driver.find_element(By.ID, "num1")
        input2 = driver.find_element(By.ID, "num2")
        botao_soma = driver.find_element(By.ID, "somar")
        resultado_div = driver.find_element(By.ID, "resultado")

        input1.send_keys("5")
        input2.send_keys("3")
        botao_soma.click()

        wait = WebDriverWait(driver, 10)
        wait.until(EC.text_to_be_present_in_element((By.ID, 'resultado'), '8'))

        assert resultado_div.text == "8"
        print("✔ Teste executado com sucesso!")

    def test_soma_interface_multiplos_navegadores(self):

        for browser in BROWSERS:

            driver = self.iniciar_driver(browser)
            if driver is None:
                print(f"Pulando {browser.upper()}...\n")
                continue

            try:
                self.executar_teste(driver)
            finally:
                driver.quit()
                print(f"Teste finalizado no navegador: {browser.upper()}\n")


if __name__ == "__main__":
    unittest.main()