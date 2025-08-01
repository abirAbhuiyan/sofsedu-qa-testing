import json
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Set up Chrome options with logging
options = Options()
options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

driver = webdriver.Chrome(service=Service(), options=options)

driver.get("https://www.sofsedu.com")
time.sleep(5)

# Get performance logs
logs = driver.get_log("performance")

# Save logs to a file
with open("network_logs.json", "w") as f:
    for entry in logs:
        log_json = json.loads(entry["message"])
        message = log_json["message"]
        method = message.get("method", "")
        if method == "Network.responseReceived":
            url = message["params"]["response"]["url"]
            status = message["params"]["response"]["status"]
            print(f"{status} - {url}")
            f.write(json.dumps({"url": url, "status": status}) + "\n")

driver.quit()
