import os
import threading
from selenium import webdriver

USERNAME = os.getenv("BROWSERSTACK_USERNAME")
ACCESS_KEY = os.getenv("BROWSERSTACK_ACCESS_KEY")

URL = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

browsers = [
    {
        "browserName": "Chrome",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "11",
        "sessionName": "Chrome Test"
    },
    {
        "browserName": "Firefox",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "10",
        "sessionName": "Firefox Test"
    },
    {
        "browserName": "Edge",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "11",
        "sessionName": "Edge Test"
    },
    {
        "deviceName": "iPhone 14",
        "realMobile": "true",
        "osVersion": "16",
        "sessionName": "iPhone Test"
    },
    {
        "deviceName": "Samsung Galaxy S23",
        "realMobile": "true",
        "osVersion": "13",
        "sessionName": "Samsung Test"
    }
]


def run_test(cap):

    options = webdriver.ChromeOptions()

    for key, value in cap.items():
        options.set_capability(key, value)

    driver = webdriver.Remote(
        command_executor=URL,
        options=options
    )

    driver.get("https://elpais.com/opinion/")

    print("Page title:", driver.title)

    driver.quit()


threads = []

for cap in browsers:
    t = threading.Thread(target=run_test, args=(cap,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("All BrowserStack tests completed.")