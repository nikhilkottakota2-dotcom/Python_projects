import requests
from bs4 import BeautifulSoup
import smtplib
import os
from email.mime.text import MIMEText

MY_MAIL = os.environ["MY_MAIL"]
MY_PASSWORD = os.environ["MY_PASS"]
RECIEVER = os.environ["RECIEVER"]
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.flipkart.com/"
}


response = requests.get(url="https://www.flipkart.com/lenovo-loq-intel-core-i5-13th-gen-13450hx-16-gb-512-gb-ssd-windows-11-home-6-graphics-nvidia-geforce-rtx-3050-144-hz-95-w-15irx9d2-15irx9-gaming-laptop/p/itm4a19730d181b4?pid=COMGYSFGHPSWGZSV&lid=LSTCOMGYSFGHPSWGZSV3LJ4MP&marketplace=FLIPKART&pageUID=1796259837174",
                        headers=headers)
print(response.status_code)

soup = BeautifulSoup(response.text,"html.parser")
price_element = soup.select_one("div.v1zwn21n.v1zwn20")



if price_element:
    product_price = price_element.get_text(strip=True)
    print("Product Price:", product_price)
else:
    print("Price not found")


message = MIMEText(
    f"Your favourite laptop's current price is {product_price}\n Link:https://www.flipkart.com/lenovo-loq-intel-core-i5-13th-gen-13450hx-16-gb-512-gb-ssd-windows-11-home-6-graphics-nvidia-geforce-rtx-3050-144-hz-95-w-15irx9d2-15irx9-gaming-laptop/p/itm4a19730d181b4?pid=COMGYSFGHPSWGZSV&lid=LSTCOMGYSFGHPSWGZSV3LJ4MP&marketplace=FLIPKART&pageUID=1796259837174",
    "plain",
    "utf-8"
)

message["Subject"] = "Flipkart Price Alert"
message["From"] = MY_MAIL
message["To"] = RECIEVER

with smtplib.SMTP("smtp.gmail.com",587) as connection:
    connection.starttls()
    connection.login(MY_MAIL,MY_PASSWORD)
    connection.sendmail(
        from_addr=MY_MAIL,
        to_addrs=RECIEVER,
        msg=message.as_string()
    )
