import dotenv
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException

env = dotenv.dotenv_values()
Email = env.get("EMAIL")
Password = env.get("PASSWORD")
Url = "https://app.100daysofpython.dev/services/tindog/u/XZpRgNFqWUcLOr8g0roMc9qNBUBvLuzs"

driver_options = webdriver.ChromeOptions()
driver_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=driver_options)
driver.get(Url)

sleep(2)
driver.find_element(By.XPATH, '/html/body/section[1]/div[2]/a').click()

sleep(1)
driver.find_element(By.CLASS_NAME, value='btn-facebark').click()

sleep(2)
base_window = driver.window_handles[0]
facebark_window = driver.window_handles[1]
driver.switch_to.window(facebark_window)

driver.find_element(By.ID, value='email').send_keys(Email)
driver.find_element(By.ID, value='pass').send_keys(Password)
driver.find_element(By.XPATH, value='/html/body/div[2]/div/form/button').click()

sleep(2)
driver.switch_to.window(base_window)

sleep(2)
driver.find_element(By.XPATH, value='//button[text()="Allow"]').click()
sleep(1)
driver.find_element(By.XPATH, value= '/html/body/main/div/div/form/button[2]').click()
sleep(1)
driver.find_element(By.XPATH, value= '/html/body/main/div/div/form/button').click()

for n in range(20):
    sleep(1)
    try:
        like_button = driver.find_element(By.CLASS_NAME, value='btn-like')
        like_button.click()
    except ElementClickInterceptedException:
        try:
            driver.find_element(By.CSS_SELECTOR, value='.match-popup a').click()
        except NoSuchElementException:
            sleep(2)
    except NoSuchElementException:
        
        sleep(2)

driver.quit()

