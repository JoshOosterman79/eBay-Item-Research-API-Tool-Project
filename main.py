import pandas as pd
from buildurl import build_url
import os
from buildURLcolumns import createURLcolumns
from get_activeListingsCanada import getListingsCanada
from get_activeListingsUS import getListingsUS
from get_medianPriceUS import getMedianPriceUS
from get_medianPriceCA import getMedianPriceCA
from get_auction_ca import getAuctionBidsCA
from get_auction_us import getAuctionBidUS
from get_auction_jp import getAuctionBidJP

new_names = []
active_listings = []
active_listings_us = []
flag_active_listings_ca = []
flag_active_listings_us = []
median_price_us = []
median_price_ca = []
shipping_us = []
bid_score_ca = []
bid_score_us = []
bid_score_jp = []

## Where you write your card names, sample cards already present. You can simply delete the sample cards if needed
with open("cardData.txt", "r") as file:
    lines = file.readlines()


cleaned_names = [line.strip().strip(",") for line in lines if line.strip()]
df = pd.DataFrame(cleaned_names, columns=["Name"])



#where the data would be stored
if os.path.exists("cardData.csv"):
    df_2 = pd.read_csv("cardData.csv")
    new_names = [item for item in df["Name"] if item not in set(df_2["Name"])]
    if(len(new_names) > 0):
        new_names_list = df_2["Name"].to_list()
        new_names_list.extend(new_names)
        df = pd.DataFrame(new_names_list, columns=["Name"])
        df.to_csv("cardData.csv", index=False)
        createURLcolumns()

    for names in df_2["Name"]:
        if getListingsCanada(names) > 5:
            flag_active_listings_ca.append(0)
        if 1 < getListingsCanada(names) < 5:
            flag_active_listings_ca.append(1)
        if getListingsCanada(names) == 0:
            flag_active_listings_ca.append(2)
        active_listings.append(getListingsCanada(names))

        if getListingsUS(names) > 5:
            flag_active_listings_us.append(0)
        if 1 < getListingsUS(names) < 5:
            flag_active_listings_us.append(1)
        if getListingsUS(names) == 0:
            flag_active_listings_us.append(2)
        active_listings_us.append(getListingsUS(names))

        median_price_us.append(getMedianPriceUS(names))
        median_price_ca.append(getMedianPriceCA(names))

        bid_score_ca.append(getAuctionBidsCA(names))
        bid_score_us.append(getAuctionBidUS(names))
        bid_score_jp.append(getAuctionBidJP(names))


    
    

        df = pd.DataFrame(active_listings)
        df_flag = pd.DataFrame(flag_active_listings_ca)

        df_us = pd.DataFrame(active_listings_us)
        df_us_flag = pd.DataFrame(flag_active_listings_us)

        df_median_ca = pd.DataFrame(median_price_ca)
        df_median_us = pd.DataFrame(median_price_us)

        df_bid_ca = pd.DataFrame(bid_score_ca)
        df_bid_us = pd.DataFrame(bid_score_us)
        df_bid_jp = pd.DataFrame(bid_score_jp)




        df_2["Median CA"] = df_median_ca
        df_2["Median US"] = df_median_us


        df_2["Active Listings CA"] = df
        df_2["Flag Active Listings CA"] = df_flag
        df_2["Active Listings US"] = df_us
        df_2["Flag Active Listings US"] = df_us_flag

        df_2["Bid Score CA"] = df_bid_ca
        df_2["Bid Score US"] = df_bid_us
        df_2["Bid Score JP"] = df_bid_jp


        df_2.to_csv("cardData.csv", index=False)



else:
    columns_list = ["Name","URL_Canada", "URL_US", "URL_Broad", "URL_CAN_TO_US", "URL_US_TO_CAN"]
    df = pd.DataFrame(columns=columns_list)
    df.to_csv("cardData.csv", index=False)






