import requests
from config import access_token

ACCESS_TOKEN = access_token
URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"

def getListingsCanada(card_name):

    params = {
    "q": card_name,
    "limit": "30",
    "filter": "buyingOptions:{FIXED_PRICE},itemLocationCountry:CA"
    }

    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}


    res = requests.get(URL, params=params, headers=headers)

    data = res.json()
    active_lists = 0


    active_lists = (len(data.get("itemSummaries", [])))

    return active_lists

        








