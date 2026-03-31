from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import pandas as pd
import time
import re

# 🔹 Ustawienia przeglądarki
driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
url = "https://www.olx.pl/nieruchomosci/mieszkania/sprzedaz/warszawa/"
driver.get(url)

# 🔹 Poczekaj na wczytanie strony
time.sleep(5)

# 🔹 Scrollowanie, żeby załadować więcej ofert
scroll_pause_time = 2
last_height = driver.execute_script("return document.body.scrollHeight")
for _ in range(5):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(scroll_pause_time)
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height

# 🔹 Listy na dane
titles = []
prices = []
links = []

# 🔹 Selektor do ofert OLX 2026
offers = driver.find_elements(By.CSS_SELECTOR, "div[data-cy='l-card'] a[href*='/oferta/']")

for offer in offers:
    try:
        title = offer.text.strip()
        link = offer.get_attribute("href")
        parent = offer.find_element(By.XPATH, "./ancestor::div[@data-cy='l-card']")
        
        # Cena
        try:
            price_raw = parent.find_element(By.CSS_SELECTOR, "p[data-testid='ad-price']").text.strip()
        except:
            price_raw = "Brak"
        
        # Czyszczenie ceny
        def clean_price(price_str):
            if price_str.lower() in ["brak", "zapytaj o cenę"]:
                return None
            numbers = re.findall(r'\d+', price_str.replace(" ", ""))
            if not numbers:
                return None
            return int(numbers[0])
        
        price = clean_price(price_raw)

        if title:
            titles.append(title)
            prices.append(price)
            links.append(link)
            
    except:
        continue

driver.quit()

# 🔹 Zapis CSV
df = pd.DataFrame({
    "title": titles,
    "price": prices,
    "link": links
})
df.to_csv("data/olx_warszawa.csv", index=False, encoding="utf-8-sig")
print("Scraping zakończony! Liczba ogłoszeń:", len(df))