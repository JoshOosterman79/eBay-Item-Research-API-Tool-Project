import pandas as pd
import csv 
from buildurl import build_url
from datetime import datetime, timedelta, timezone


day_range = 30
end_date = int((round(int(datetime.now(timezone.utc).timestamp() * 1000),2)))
start_date = int((datetime.now(timezone.utc) - timedelta(day_range)).timestamp() * 1000)



with open("cardData.txt", "r") as file:
    lines = file.readlines()

cleaned_names = [line.strip().strip(",") for line in lines if line.strip()]

df = pd.DataFrame(cleaned_names, columns=["Name"])

df["URL_Canada"] = ""
df["URL_US"] = ""
df["URL_Broad"] = ""
df["URL_CAN_TO_US"] = ""
df["URL_US_TO_CAN"] = ""

df.to_csv("cardData.csv", index=False, columns=["Name", "URL_Canada", "URL_US", "URL_Broad", "URL_CAN_TO_US", "URL_US_TO_CAN"])


http_base = "https://www.ebay.ca/sh/research?marketplace=EBAY-CA"
http_base_com = "https://www.ebay.com/sh/research?marketplace=EBAY-US"

#add & to the end of each line for proper formatting of URL
BASE_URL_CA = (    
    "dayRange=30&"
    f"endDate={end_date}&startDate={start_date}&"
    "categoryId=0&"
    "buyerCountry=BuyerLocation%3A%3A%3ACA&sellerCountry=SellerLocation%3A%3A%3ACA&"
    "tabName=SOLD&tz=America/Vancouver"
)


BASE_URL_US = (
    "dayRange=30&"
    f"endDate={end_date}&startDate={start_date}&"
    "categoryId=0&"
    "buyerCountry=BuyerLocation%3A%3A%3AUS&sellerCountry=SellerLocation%3A%3A%3AUS&"
    "tabName=SOLD&tz=America/Vancouver"
)

BASE_URL = (
    "dayRange=30&"
    f"endDate={end_date}&startDate={start_date}&"
    "categoryId=0&"
    "tabName=SOLD&tz=America/Vancouver"
)

BASE_URL_USSELLER_CABUYER = (
    "dayRange=30&"
    f"endDate={end_date}&startDate={start_date}&"
    "categoryId=0&"
    "buyerCountry=BuyerLocation%3A%3A%3ACA&sellerCountry=SellerLocation%3A%3A%3AUS&"
    "tabName=SOLD&tz=America/Vancouver"
)

BASE_URL_CASELLER_USBUYER = (
    "dayRange=30&"
    f"endDate={end_date}&startDate={start_date}&"
    "categoryId=0&"
    "buyerCountry=BuyerLocation%3A%3A%3AUS&sellerCountry=SellerLocation%3A%3A%3ACA&"
    "tabName=SOLD&tz=America/Vancouver"
)



card_url_canada = [build_url(http_base, BASE_URL_CA, card) for card in df["Name"]]
card_url_us = [build_url(http_base_com, BASE_URL_US, card) for card in df["Name"]]
card_url_broad = [build_url(http_base, BASE_URL, card) for card in df["Name"]]
card_url_usSeller_caBuyer = [build_url(http_base_com, BASE_URL_USSELLER_CABUYER, card) for card in df["Name"]]
card_url_caSeller_usBuyer = [build_url(http_base, BASE_URL_CASELLER_USBUYER, card) for card in df["Name"]]


columns_list = ["URL_Canada", "URL_US", "URL_Broad", "URL_CAN_TO_US", "URL_US_TO_CAN"]
columns_url = [card_url_canada, card_url_us, card_url_broad, card_url_usSeller_caBuyer, card_url_caSeller_usBuyer]

for col, lst in zip(columns_list, columns_url):
    df[col] = lst

    df.to_csv("cardData.csv", index=False) 



