import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("nktquan/redfin-real-estate-scraper").call(run_input={
    "mode": "search",
    "zipCode": "75201",
    "radiusMiles": 5,
    "maxPrice": 750000,
    "minBeds": 3,
    "propertyTypes": ["house", "townhouse"],
    "sort": "price_asc",
    "maxItems": 25,
})
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
for p in items[:5]:
    print(f"{p['street_address']}, {p['city']} {p['state']} | ${p['price_usd']:,} | {p['beds']}bd/{p['baths']}ba | {p['sqft']} sqft")
