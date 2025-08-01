from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# Enable console log collection
options = Options()
options.set_capability("goog:loggingPrefs", {"browser": "ALL"})

driver = webdriver.Chrome(options=options)
driver.get("https://www.sofsedu.com")
time.sleep(5)

# Fetch browser logs
logs = driver.get_log("browser")
for entry in logs:
    print(f"{entry['level']} - {entry['message']}")

driver.quit()
