# ebay_card_summary_to_excel.py
import requests
from config import access_token
import json

ACCESS_TOKEN = access_token
URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"

def getListingsUS(card_name):

    params = {
    "q": card_name,
    "limit": "100",
    "filter": "buyingOptions:{FIXED_PRICE},itemLocationCountry:US"
    }

    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}


    res = requests.get(URL, params=params, headers=headers)


    data = res.json()

    with open("cardSampleUS.json", "w") as f:
        json.dump(data, f, indent=3)

    active_lists = 0

    active_lists = (len(data.get("itemSummaries", [])))

    return active_lists


