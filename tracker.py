import requests
from bs4 import BeautifulSoup
import smtplib
import pandas as pd
from datetime import datetime
import argparse

def get_price(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")
    price_tag = soup.find("span", {"class": lambda x: x and "price" in x.lower()})
    if price_tag:
        price = float(price_tag.text.strip().replace("$","").replace(",",""))
        return price
    return None

def log_price(url, price):
    df = pd.DataFrame([[datetime.now(), url, price]], 
                       columns=["timestamp","url","price"])
    df.to_csv("price_history.csv", mode="a", header=False, index=False)

def send_alert(email, product_url, price):
    print(f"ALERT: Price dropped to ${price} → {product_url}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--target", type=float, required=True)
    parser.add_argument("--email", required=True)
    args = parser.parse_args()
    
    price = get_price(args.url)
    if price:
        log_price(args.url, price)
        print(f"[{datetime.now().strftime('%Y-%m-%d')}] Current price: ${price}")
        if price <= args.target:
            send_alert(args.email, args.url, price)

if __name__ == "__main__":
    main()
