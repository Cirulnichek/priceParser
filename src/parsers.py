import selenium
from selenium import webdriver
from selenium.webdriver.firefox.service import Service

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pandas as pd


def createDriver():
    options = webdriver.FirefoxOptions()
    options.add_argument("--headless")

    # gecko_path = "/snap/bin/geckodriver"
    # service = Service(executable_path=gecko_path)

    return webdriver.Firefox(options=options)

def parseWb(id):
    if pd.isna(id):
        return "Unknown"
    driver = createDriver()
    try:
        driver.get(f"https://www.wildberries.ru/catalog/{id}/detail.aspx")
        WebDriverWait(driver, 5).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "price-block__wallet-price"))
        )
        element = driver.find_elements(By.CLASS_NAME, "price-block__wallet-price")[-1]
        res = element.text[:-2]
    except selenium.common.exceptions.TimeoutException:
        res = "Unknown"
    finally:
        driver.quit()
    return res


def parseOzon(id):
    if pd.isna(id):
        return "Unknown"
    driver = createDriver()
    try:
        driver.get(f"https://www.ozon.ru/product/{id}")
        WebDriverWait(driver, 5).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "span.pdp_bf1.tsHeadline500Medium"))
        )
        elements = driver.find_elements(By.CSS_SELECTOR, "span.pdp_bf1.tsHeadline500Medium")
        for element in elements:
            print(element.text)
        res = "res"
    except selenium.common.exceptions.TimeoutException:
        res = "Unknown"
    finally:
        driver.quit()
    return res

if __name__ == "__main__":
    id = input("Введите id: ")
    parseOzon(id)