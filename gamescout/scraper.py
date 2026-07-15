"""Scraper del catálogo de videojuegos."""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd


def create_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    return driver


def scrape_products(page=1):

    url = f"https://sandbox.oxylabs.io/products?page={page}"

    driver = create_driver()
    driver.get(url)

    time.sleep(2)

    products = []

    cards = driver.find_elements(
        By.CSS_SELECTOR,
        "a.card-header"
    )

    print(f"Productos encontrados: {len(cards)}")

    for card in cards:

        try:
            title = card.find_element(
                By.CSS_SELECTOR,
                "h4.title"
            ).text

        except:
            title = None


        try:
            image = card.find_element(
                By.TAG_NAME,
                "img"
            ).get_attribute("src")

        except:
            image = None


        try:
            link = card.get_attribute("href")

        except:
            link = None


        products.append({
            "nombre": title,
            "imagen": image,
            "url": link
        })


    driver.quit()

    return products



if __name__ == "__main__":

    all_products = []

    """recorrer páginas"""
    for page in range(1, 6):

        print(f"Scrapeando página {page}")

        data = scrape_products(page)

        all_products.extend(data)


    df = pd.DataFrame(all_products)

    print(df.head())

    df.to_csv(
        "games.csv",
        index=False,
        encoding="utf-8"
    )

    print("Archivo games.csv creado")