import time
import dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

env = dotenv.dotenv_values()
Email = env.get("EMAIL")
Password = env.get("PASSWORD")
Url = "https://app.100daysofpython.dev/services/y/login"
PROMISED_DOWN = 1000
PROMISED_UP = 1000




class InternetSpeedYBot:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.down = 0
        self.up = 0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        time.sleep(3)
        self.driver.find_element(By.XPATH, value='//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div[2]/div[2]/button').click()
        time.sleep(60)
        self.down = self.driver.find_element(By.XPATH, value='//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[1]/div[2]/div[2]/div[1]/div[1]/div/h3').text
        self.up = self.driver.find_element(By.XPATH, value='//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[1]/div[2]/div[2]/div[1]/div[2]/div/h3').text

    def tweet_at_provider(self):
        self.driver.get(Url)
        time.sleep(2)

        self.driver.find_element(By.XPATH, value='//*[@id="email"]').send_keys(Email)
        password = self.driver.find_element(By.XPATH, value='//*[@id="password"]')
        password.send_keys(Password)
        password.send_keys(Keys.ENTER)

        time.sleep(3)
        tweet_compose = self.driver.find_element(By.CSS_SELECTOR, value='div[aria-label="Post text"]')
        tweet = f"Hey Internet Provider, why is my speed {self.down}down/{self.up}up when I pay for {PROMISED_DOWN}down/{PROMISED_UP}up?!"
        tweet_compose.send_keys(tweet)

        time.sleep(2)
        tweet_button = self.driver.find_element(By.CSS_SELECTOR, value='.x-compose-form button')
        tweet_button.click()

        time.sleep(2)
        self.driver.quit()


bot = InternetSpeedYBot()
bot.get_internet_speed()
bot.tweet_at_provider()