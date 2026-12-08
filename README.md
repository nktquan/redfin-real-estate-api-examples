# Redfin US Real Estate & Sold Comps API Examples

> **Live Payload Inspector, Pricing Calculator & All 5 US Data APIs:** [autonest.buzz](https://autonest.buzz)

Python, cURL, and ready-to-import n8n workflow examples for the headless-free **[Redfin US Real Estate & Sold Comps Scraper](https://apify.com/nktquan/redfin-real-estate-scraper)** on Apify Store.

## Why This API?

- **Sub-2s Headless-Free JSON:** Direct Redfin GIS + AVM + Historical Valuation calls via `curl_cffi` (zero Playwright/browser overhead).
- **Redfin Estimate (AVM) & Sold Comps:** Automatically calculates `avm_spread_usd`, `avm_spread_pct`, `comps_median_price_usd`, `comps_median_ppsf_usd`, and returns 6+ sold comparables per property.
- **Transparent Pay-Per-Event Pricing:**
  - `listing-search`: **$1.30 / 1,000 properties**
  - `listing-detail`: **$3.50 / 1,000 enriched properties** (includes AVM + sold comps + valuation trend)

## Quick Start (Python)

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("nktquan/redfin-real-estate-scraper").call(run_input={
    "mode": "search_and_detail",
    "zipCode": "75201",
    "radiusMiles": 5,
    "maxPrice": 750000,
    "minBeds": 3,
    "maxItems": 10,
})
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
for item in items:
    print(item["street_address"], item["price_usd"], item["redfin_estimate_usd"], item["avm_spread_pct"])
```

## Quick Start (cURL)

```bash
curl -X POST \
  "https://api.apify.com/v2/acts/nktquan~redfin-real-estate-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode":"search","zipCode":"75201","radiusMiles":5,"maxPrice":750000,"minBeds":3,"maxItems":25}'
```

## Related AutoNest US Data APIs

- [Copart & IAAI Live Auction API Examples](https://github.com/nktquan/copart-iaai-auction-api-examples)
- [Crexi Commercial Real Estate API Examples](https://github.com/nktquan/crexi-commercial-real-estate-api-examples)
- [CarGurus Used Car & VIN API Examples](https://github.com/nktquan/cargurus-used-car-api-examples)
- [OfferUp Local Marketplace API Examples](https://github.com/nktquan/offerup-marketplace-api-examples)
