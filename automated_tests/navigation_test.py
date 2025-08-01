from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.sofsedu.com")

# Click on Courses
driver.find_element(By.LINK_TEXT, "Courses").click()
time.sleep(2)

# Click on About
driver.find_element(By.LINK_TEXT, "About").click()
time.sleep(2)

print("Navigation test completed")
driver.quit()
