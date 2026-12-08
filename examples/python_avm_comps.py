import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("nktquan/redfin-real-estate-scraper").call(run_input={
    "mode": "search_and_detail",
    "city": "Austin, TX",
    "radiusMiles": 5,
    "maxPrice": 650000,
    "minBeds": 3,
    "maxItems": 10,
})
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
undervalued = [x for x in items if (x.get("avm_spread_pct") or 999) < 0]
print(f"Found {len(undervalued)} homes priced below Redfin Estimate:")
for p in sorted(undervalued, key=lambda x: x["avm_spread_pct"]):
    print(f"{p['street_address']} | Ask ${p['price_usd']:,} vs Est ${p['redfin_estimate_usd']:,.0f} ({p['avm_spread_pct']}%) | {p['comps_count']} comps")
