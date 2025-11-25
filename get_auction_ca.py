
import requests
from config import access_token

ACCESS_TOKEN = access_token
URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"



def getAuctionBidsCA(card_name):

    bid_count = 0


    params = {
    "q": card_name,
    "limit": "100",
    "filter": "buyingOptions:{AUCTION},itemLocationCountry:CA"
    }

    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}


    res = requests.get(URL, params=params, headers=headers)


    data = res.json()


    for value in data.get("itemSummaries", []):
        bid_count = bid_count + (float(value.get("bidCount")))

    if data.get("total") > 0:
        return bid_count / data.get("total")
    else:
        return 0
    



