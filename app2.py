from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")
time.sleep(5)

driver.find_element(By.ID, "username").send_keys("tomsmith")
time.sleep(1)

driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
time.sleep(1)
driver.find_element(By.CLASS_NAME, "radius").click()
time.sleep(3)

driver.quit()
