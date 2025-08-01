from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.sofsedu.com/contact")

driver.find_element(By.NAME, "name").send_keys("Test User")
driver.find_element(By.NAME, "email").send_keys("test@example.com")
driver.find_element(By.NAME, "message").send_keys("This is a test message.")
driver.find_element(By.XPATH, "//button[contains(text(), 'Send')]").click()

print("Contact form submitted")
driver.quit()
