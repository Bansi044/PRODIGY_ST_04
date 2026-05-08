from selenium import webdriver
from selenium.webdriver.common.by import By
import time

options = webdriver.ChromeOptions()

driver = webdriver.Remote(
    command_executor='https://hub.browserstack.com/wd/hub',
    options=options
)

driver.get("https://www.saucedemo.com")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

time.sleep(3)

assert "inventory" in driver.current_url

print("BrowserStack Test Passed")

driver.quit()