from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver = webdriver.Chrome(options=options)
driver.get("https://ozh.github.io/cookieclicker/")

wait = WebDriverWait(driver, 10)
lan = wait.until(
    ec.element_to_be_clickable((By.XPATH,'//*[@id="langSelect-EN"]'))
)
language = driver.find_element(By.XPATH,'//*[@id="langSelect-EN"]')
language.click()

task = time.time()
cookie = driver.find_element(By.ID,"bigCookie")

time.sleep(2)
while True:
    current_time = time.time()

    cookie.click()
    if current_time-task >= 5.0:
        purchasable = driver.find_elements(By.CSS_SELECTOR, ".product.unlocked.enabled")
        if purchasable:
            purchasable[-1].click()


        task = current_time
