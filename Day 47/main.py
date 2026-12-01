import requests
from bs4 import BeautifulSoup
import smtplib
from dotenv import dotenv_values

env = dotenv_values()
Email = env.get("EMAIL")
Password = env.get("PASSWORD")
Reciever_email = env.get("RECEIVER_MAIL")

threshold = 100
header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 '
                  'Safari/537.36',
    'Accept-Language': 'en-IN,en;q=0.9',
}

url = "https://appbrewery.github.io/instant_pot"
response = requests.get(url=url, headers=header)

soup = BeautifulSoup(response.text, 'html.parser')

price = float(soup.select_one('.a-offscreen').text[1:])

if price <= threshold:
    message = (f"Subject:Amazon Price Alert!!!\n\n"
               f"The price of the item in your wishlist has dropped to {price}. Grab it quickly!\n"
               f"{url}")

    with smtplib.SMTP("smtp.gmail.com",587 ) as connection:
        connection.starttls()
        connection.login(Email,Password)
        connection.sendmail(from_addr=Email, to_addrs=Reciever_email, msg=message)
