
import requests
from config import access_token
from statistics import median

currency_USDTOCAD = 1.39
ACCESS_TOKEN = access_token
URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"

def getMedianPriceUS(card_name):
    
    ungraded_median_list = []

    params = {
    "q": card_name,
    "limit": "100",
    "filter": "buyingOptions:{FIXED_PRICE},itemLocationCountry:US"
    }

    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}


    res = requests.get(URL, params=params, headers=headers)


    data = res.json()


    for cards in data.get("itemSummaries", []):
        if cards.get("condition") == "Ungraded":
            price = (cards.get("price",{}).get("value"))
            if price is not None:
                ungraded_median_list.append(float(price) * 1.39)


    if len(ungraded_median_list) == 0:
        return 0
    else:
        return median(ungraded_median_list)


        