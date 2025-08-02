from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

def scrape_facebook_ads(url):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    try:
        driver = webdriver.Chrome(options=options)
        driver.get(url)
        time.sleep(5)  # espera a que cargue JS

        # Extraer contenido visible de los anuncios (puedes ajustar esto)
        content = driver.page_source[:5000]
        driver.quit()
        return content

    except Exception as e:
        return f"Error: {e}"
