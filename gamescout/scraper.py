"""Scraper del catálogo de videojuegos."""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import re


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


def clean_price(price):

    if not price:
        return None

    price = price.replace("€", "")
    price = price.replace(",", ".")

    return float(price.strip())


def get_product_id(url):

    if not url:
        return None

    # ejemplo /products/1
    match = re.search(r"/products/(\d+)", url)

    if match:
        return int(match.group(1))

    return None


def scrape_products(page):

    driver = create_driver()

    url = f"https://sandbox.oxylabs.io/products?page={page}"

    driver.get(url)

    products = []


    try:

        # espera explícita
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "a.card-header")
            )
        )


        cards = driver.find_elements(
            By.CSS_SELECTOR,
            "a.card-header"
        )


        print(
            f"Página {page}: {len(cards)} productos"
        )


        for card in cards:

            try:

                link = card.get_attribute("href")


                title = card.find_element(
                    By.CSS_SELECTOR,
                    "h4.title"
                ).text


                # categoría desde imagen alt
                category = card.find_element(
                    By.TAG_NAME,
                    "img"
                ).get_attribute("alt")


                # precio
                price = card.find_element(
                    By.CSS_SELECTOR,
                    ".price"
                ).text


                products.append({

                    "product_id": get_product_id(link),
                    "titulo": title,
                    "categoria": category,
                    "precio": clean_price(price)

                })


            except Exception as e:

                print(
                    f"[ADVERTENCIA] Producto omitido: {e}"
                )

                continue


    finally:

        driver.quit()


    return products



if __name__ == "__main__":

    all_products = []


    # primeras 5 páginas
    for page in range(1,6):

        data = scrape_products(page)

        all_products.extend(data)


    df = pd.DataFrame(all_products)


    print(df.head())


    df.to_csv(
        "games.csv",
        index=False,
        encoding="utf-8"
    )


    print(
        "Scraping terminado"
    )