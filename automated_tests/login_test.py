from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.sofsedu.com")

# Login test
driver.find_element(By.LINK_TEXT, "Login").click()
time.sleep(2)
driver.find_element(By.NAME, "email").send_keys("test@example.com")
driver.find_element(By.NAME, "password").send_keys("password123")
driver.find_element(By.XPATH, "//button[contains(text(), 'Login')]").click()

print("Login test executed")
driver.quit()
