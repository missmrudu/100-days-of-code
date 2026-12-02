from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://appbrewery.github.io/fake-newsletter-signup/")

driver.find_element(By.NAME, "fName").send_keys("Jane")
driver.find_element(By.NAME, "lName").send_keys("Doe")
driver.find_element(By.NAME, "email").send_keys("hello@gmail.com")
driver.find_element(By.CSS_SELECTOR, "form button").click()