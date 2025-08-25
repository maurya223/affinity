import time
import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

#
URL = "https://www.olx.in/items/q-car-cover"


options = webdriver.ChromeOptions()
options.add_argument("--headless")  # run in background
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

#
driver.get(URL)
time.sleep(5)  


items = driver.find_elements(By.CSS_SELECTOR, "li[data-aut-id='itemBox']")

results = []
for item in items:
    try:
        title = item.find_element(By.CSS_SELECTOR, "span[data-aut-id='itemTitle']").text
    except:
        title = ""
    try:
        price = item.find_element(By.CSS_SELECTOR, "span[data-aut-id='itemPrice']").text
    except:
        price = ""
    try:
        location = item.find_element(By.CSS_SELECTOR, "span[data-aut-id='itemLocation']").text
    except:
        location = ""
    try:
        link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
    except:
        link = ""

    results.append([title, price, location, link])

# Save to CSV
with open("olx_car_cover.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price", "Location", "Link"])
    writer.writerows(results)

print(" Results saved to olx_car_cover.csv")

driver.quit()
