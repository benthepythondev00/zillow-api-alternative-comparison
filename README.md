# Zillow API Alternative in 2026: Honest Comparison and Cost Benchmark

> **Disclosure: I built and run Listingrail**, one of the real estate data APIs compared in this guide. Every competitor price, coverage claim, and access rule below was read from the vendor's live pages on December 16, 2026. Listingrail is not ranked first overall and is not recommended where another product fits better. See [When a competitor is the better choice](#when-a-competitor-is-the-better-choice).

**Author:** Ben ([benthepythondev00](https://github.com/benthepythondev00)) | **Last verified:** December 16, 2026 | **Cost benchmark:** [`scripts/cost_benchmark.py`](scripts/cost_benchmark.py) | **Structured data:** [`data/providers_2026.json`](data/providers_2026.json)

## Quick answer

There is no single "best Zillow API alternative" because Zillow Group does not sell a self-serve public listings API. Its MLS Listings API is invite only, its Public Records API is invite only, and its Zestimates API is for approved commercial use cases with no published price. The right pick depends on what you need:

- **Live Zillow and Zillow Rentals listings without approval:** [Listingrail](https://listingrail.com) (per listing), [RealtyAPI](https://www.realtyapi.io/) (per request), or an Apify Zillow scraper (per result) for low-volume DIY work.
- **US property records, ownership, tax, AVM or rent estimates:** [RentCast](https://www.rentcast.io/api), [Realie](https://www.realie.ai/), [ATTOM](https://www.attomdata.com/solutions/delivery/property-data-api/), [HouseCanary](https://www.housecanary.com/), [BatchData](https://batchdata.io/), or [Mashvisor](https://www.mashvisor.com/). Realie states that MLS listings and listing photos are excluded. These are property-data and analytics products, not live multi-portal listing search.
- **Official MLS data or Zestimate access:** [Zillow Group developer APIs](https://www.zillowgroup.com/developers/) through their request process.
- **Lowest sticker price for a few thousand Zillow rows:** Apify's `maxcopell/zillow-scraper` at $0.0023 per result on the FREE tier ($2.30 per 1,000 results). Listingrail Starter is $49 per month for 25,000 listings ($1.96 per 1,000). The scraper is cheaper at 10,000 rows; Listingrail adds one normalized multi-portal schema, zero charge for empty or failed portal searches, and daily monitors.

## What Zillow itself offers

| Zillow Group API | What it returns | Access | Published price |
| --- | --- | --- | --- |
| MLS Listings (Bridge Listing Output) | MLS listing data normalized to the RESO data dictionary in the US and Canada | Invite only; all access is at the discretion of each MLS partner | None published |
| Zestimates | Current property, rental and foreclosure Zestimates for about 100 million US properties | Request access; the page says it is for commercial use cases by businesses | None published |
| Public Records | Parcel, assessment and transactional county data going back roughly 15 years | Invite only | None published |
| Economic Research downloads | Aggregate market metrics as CSV files | Free download at `zillow.com/research/data` (the page returned HTTP 403 to our automated probe) | $0 |

There is no self-serve Zillow listings API and no free API tier stated on the Zillow Group developer pages checked. Scraping Zillow.com is a separate activity from using these APIs and is governed by Zillow's terms.

## Side-by-side comparison (verified December 16, 2026)

### Live listings and scraping

| Provider | What it returns | Coverage | Free tier | Entry paid plan | Billing unit |
| --- | --- | --- | --- | --- | --- |
| [Listingrail](https://listingrail.com) *(ours)* | Sale and rental listings in one JSON schema, plus daily change monitors and price history | 22 portals (24 sources) in 13 countries; US sources include Zillow, Zillow Rentals, Realtor.com, Redfin, Zumper, PadMapper, Apartments.com, Craigslist | 250 listings/mo, no card | $9 one-time for 2,500; $49/mo for 25,000; $149/mo for 90,000; $499/mo for 250,000 plus 25 monitors | Listing returned; empty or failed searches cost 0 credits |
| [RealtyAPI](https://www.realtyapi.io/) | Self-serve JSON from public listing portals; 55 endpoints on its Zillow API page | 27 platform logos shown on its pricing page, including Zillow, Realtor, Redfin, Airbnb, Zoopla, Rightmove, Idealista | 250 requests/mo, no card | PRO $49/mo for 20,000 requests; ULTRA $99/mo for 85,000; MEGA $399/mo for 500,000 | API request; some complex endpoints may cost more than one request |
| [RentCast](https://www.rentcast.io/api) | US property records, value and rent AVMs with comps, active for-sale and for-rent listings, market stats | US only: 150M+ properties; active listings in all 50 states | 50 calls/mo | Foundation $74/mo for 1,000 requests; Growth $199/mo for 5,000; Scale $449/mo for 25,000 | API request |
| [Apify: maxcopell/zillow-scraper](https://apify.com/maxcopell/zillow-scraper) | Zillow search results as dataset items | Zillow only for this Actor; 665 users in the last 30 days; 61,943 of 62,677 runs succeeded in 30 days | Apify Free plan includes $5 of platform usage per month | $0.0023 per result on the FREE tier; $0.0013 on GOLD; Apify Starter $19/mo includes $19 of usage | Dataset result plus Apify platform usage |
| [Scrapfly](https://scrapfly.io/) | Raw scraping infrastructure; you write and maintain the Zillow parser | Any public website, subject to site terms | 1,000 credits/mo, no credit card | Pay per credit: 1 credit for a datacenter HTTP scrape, +5 for JS rendering, 25 for residential proxies; custom contracts from $1.2k/mo | Credits based on request complexity |

### Property data and analytics

| Provider | What it returns | Coverage | Free tier | Entry paid plan | Billing unit |
| --- | --- | --- | --- | --- | --- |
| [ATTOM Data Solutions](https://www.attomdata.com/solutions/delivery/property-data-api/) | Property profiles, ownership, mortgage, sales history, AVM, pre-foreclosure data, add-on boundaries and permits | US only: 160M+ properties, 99% of the US population | 30-day free trial with API key and developer sandbox | Basic Property API from $500/mo; Premium via sales | API transaction; quota not published on the pricing page |
| [Realie](https://www.realie.ai/) | US county public records: parcel, ownership, mortgage, tax, geospatial, zoning; MLS listings and listing photos excluded | US only: 164M+ parcels across 3,100+ counties | 25 tokens/mo | Tier 1 $50/mo for 1,250 tokens; Tier 2 $150/mo for 6,000; Tier 3 $350/mo for 30,000; Enterprise from $600/mo for 100,000 calls | Token, shared across Platform and API usage; up to 100 parcels per request |
| [BatchData](https://batchdata.io/) | US property data, owner profiles, skip tracing, reverse skip tracing, buy box, and a listing data add-on with 80+ fields | US only: listing data add-on covers 104M+ properties with listing history | No public self-serve free tier shown; page directs to sales | Property Data Growth $1,000/mo for 100,000 records; listing add-on $600/mo | Matched record, monthly or annual commitment |
| [HouseCanary](https://www.housecanary.com/) | US property data, AVMs, rental valuations, forecasts, market analytics, portfolio monitoring | US only: 136M+ properties, 122M+ AVMs, 105M+ rental valuations, 19K+ ZIP codes | No free API tier shown; $19/mo Basic has no API | Pro $79/mo ($790/yr) includes API access at usage rates; Teams $199/mo ($1,990/yr) | Platform fee plus successful API calls: Basic endpoints $0.50, $0.40 or $0.30; Premium $4, $3 or $2.50; Premium Plus $6, $5 or $4 across Basic, Pro and Teams |
| [Mashvisor](https://www.mashvisor.com/) | US property data and MLS listings, short-term and long-term rental analytics, ownership, investment and market analytics | US; 95% of US markets per its pricing FAQ | 30 one-time API calls, no card | Starter $107.50/mo billed annually for 500 calls; Professional $207.50/mo for 1,000; Growth $499.17/mo for 3,000 | API call; $0.30 overage; 3 requests per second |
| [Zillow Group](https://www.zillowgroup.com/developers/) | Official MLS Listings, Zestimates, Public Records, neighborhood and mortgage APIs | US; MLS listings depend on each MLS partner in the US and Canada | No free API tier stated | No price published; request access | Not published |

## Cost benchmark: what 1,000 units cost

The tables below are generated from [`data/providers_2026.json`](data/providers_2026.json) by [`scripts/cost_benchmark.py`](scripts/cost_benchmark.py). Per-listing results and request-priced plans are kept separate because one API request can return many rows. When a plan includes fewer than 1,000 units, the 1,000-unit cost includes its published overage rate.

### Per-listing and per-result plans

| Provider | Plan | Included | Unit | Cost for 1,000 units (USD) | Note |
| --- | --- | ---: | --- | ---: | --- |
| Listingrail | Free | 250 | listings | n/a | 250 listings per month, no card; 1 monitor slot |
| Listingrail | Pack | 2,500 | listings | $3.60 | 2,500 credits that do not expire |
| Listingrail | Lite | 2,500 | listings | $4.00 | 2,500 listings per month; 1 monitor slot |
| Listingrail | Starter | 25,000 | listings | $1.96 | 25,000 listings per month; 3 daily monitors; $0.0020 per listing |
| Listingrail | Growth | 90,000 | listings | $1.66 | 90,000 listings per month; 10 daily monitors; $0.0017 per listing |
| Listingrail | Feed | 250,000 | listings | $2.00 | 250,000 listings per month; 25 unmetered daily monitors |
| Apify: maxcopell/zillow-scraper | FREE tier | 1,000 | results | $2.30 | $0.0023 per dataset result on the Apify FREE tier; platform usage applies |
| Apify: maxcopell/zillow-scraper | BRONZE tier | 1,000 | results | $2.00 | $0.0020 per result |
| Apify: maxcopell/zillow-scraper | SILVER tier | 1,000 | results | $1.70 | $0.0017 per result |
| Apify: maxcopell/zillow-scraper | GOLD tier | 1,000 | results | $1.30 | $0.0013 per result |

### Request, token, record and call plans

| Provider | Plan | Included | Unit | Cost for 1,000 units (USD) | Note |
| --- | --- | ---: | --- | ---: | --- |
| RealtyAPI | Free | 250 | requests | n/a | 250 requests per month, no card; no overage |
| RealtyAPI | PRO | 20,000 | requests | $2.45 | Overage $0.004 per request; some complex endpoints cost more than 1 request |
| RealtyAPI | ULTRA | 85,000 | requests | $1.16 | Overage $0.003 per request |
| RealtyAPI | MEGA | 500,000 | requests | $0.80 | Overage $0.0018 per request |
| RentCast | Developer | 50 | requests | $190.00 | Overage $0.20 per request |
| RentCast | Foundation | 1,000 | requests | $74.00 | Overage $0.06 per request |
| RentCast | Growth | 5,000 | requests | $39.80 | Overage $0.03 per request |
| RentCast | Scale | 25,000 | requests | $17.96 | Overage $0.015 per request |
| Realie | Free | 25 | tokens | $146.25 | Overage $0.15 per token; up to 100 parcels per request; free account needs a payment method for on-demand usage |
| Realie | Tier 1 | 1,250 | tokens | $40.00 | Overage $0.05 per token; up to 100 parcels per request |
| Realie | Tier 2 | 6,000 | tokens | $25.00 | Overage $0.025 per token |
| Realie | Tier 3 | 30,000 | tokens | $11.67 | Overage $0.012 per token |
| BatchData | Growth | 100,000 | records | $10.00 | Property Data plan; listing add-on is $600/mo extra |
| BatchData | Professional | 300,000 | records | $8.33 | Property Data plan |
| BatchData | Scale | 750,000 | records | $6.67 | Property Data plan |
| BatchData | Enterprise | 3,000,000 | records | $3.33 | Property Data plan |
| HouseCanary | Pro + Basic API calls | 1,000 | calls | $479.00 | $79/mo platform fee plus $0.40 per successful Basic API call |
| HouseCanary | Teams + Basic API calls | 1,000 | calls | $499.00 | $199/mo platform fee plus $0.30 per successful Basic API call |
| Mashvisor | Starter | 500 | calls | $257.50 | Billed annually; overage $0.30 per call |
| Mashvisor | Professional | 1,000 | calls | $207.50 | Billed annually; overage $0.30 per call |
| Mashvisor | Growth | 3,000 | calls | $166.39 | Billed annually; overage $0.30 per call |

### Small scenario check: 10,000 Zillow rows

| Path | Cost for 10,000 rows | Notes |
| --- | ---: | --- |
| Apify `maxcopell/zillow-scraper`, FREE tier | $23.00 | $0.0023 per result plus Apify platform usage; Apify Starter is $19/mo including $19 of usage |
| Listingrail Pack, four one-time packs | $36.00 | 4 x 2,500 credits at $9 each; credits do not expire |
| Listingrail Starter | $49.00 | Includes 25,000 listings and 3 daily monitors; you would use 10,000 |
| Listingrail Growth | $149.00 | Includes 90,000 listings, useful only if you also need the volume |

At 90,000 rows, Listingrail Growth is $149 per month ($1.66 per 1,000). The same 90,000 results on the Apify FREE tier would be $207.00, on SILVER $153.00 and on GOLD $117.00, with the higher tiers requiring a higher Apify plan.

## When a competitor is the better choice

- **You need ownership, mortgage, tax, zoning or parcel boundaries.** Use Realie, ATTOM, BatchData or RentCast. Listingrail returns live listings only and has no public records, owner data or AVMs. Realie is clear that its data API excludes MLS listings and listing photos.
- **You need US AVM values, rent estimates or forecasts.** RentCast (value and rent AVM, comps, 50 free calls) or HouseCanary (122M+ AVMs, forecasts, 105M+ rental valuations) are built for this. Listingrail does not estimate values.
- **You need official MLS data or Zestimates with approval.** Zillow Group developer APIs are the direct route, if your use case is approved and each MLS consents.
- **You need short-term rental analytics or investment scores.** Mashvisor focuses on short-term and long-term rental yield, occupancy and cap rate. RealtyAPI lists Airbnb, Vrbo and other short-term platforms. Listingrail does not cover short-term rental sites.
- **You want request-based pricing across many portals.** RealtyAPI PRO is $49 per month for 20,000 requests. If one request returns many rows, its effective cost per row can be far below per-listing pricing. Confirm rows per call for your endpoints, and remember that monthly requests do not roll over and some complex endpoints cost more than one request.
- **You need only a few hundred or a few thousand Zillow rows and can maintain a scraper.** Apify's `maxcopell/zillow-scraper` costs $2.30 per 1,000 results on the FREE tier, or Scrapfly gives 1,000 free credits per month if you build the parser yourself. Listingrail includes a normalized multi-portal schema, free empty or failed searches, and monitors, but it is a paid monthly plan at higher volumes.
- **You need enterprise-scale US property records or bulk delivery.** ATTOM (from $500/mo, 30-day trial) and BatchData ($1,000/mo for 100,000 records, plus $600/mo for listing data) are built for large datasets and sales-assisted contracts. Listingrail is self-serve listing data, not a bulk property database.

## Listingrail's own limits

These come from our [pricing page](https://listingrail.com/pricing/) and [docs](https://listingrail.com/docs/) on December 16, 2026:

- 22 portals, 24 sources and 13 countries. No public records, ownership, mortgages, AVMs or short-term rental sites.
- A search returns at most 500 listings per query. Split a large city by district or price band.
- The price history endpoint started on November 13, 2026 and only covers listings that a search or monitor has fetched.
- A removal is reported when a listing is gone on two checks in a row, so removal alerts can arrive one day late.
- Monitor checks cost one credit per listing read. On the Feed plan, checks are included and cost no credits.
- Methods other than the source list, details, history and monitors require a key. The free key rotates at 250 listings per 30 days, and unused credits do not accumulate.
- The keyless demo endpoint returns a stored snapshot, not a live portal fetch. It is useful for checking the JSON shape.

## Runnable example: inspect a real Zillow sample without a key

The repo includes [`scripts/fetch_listingrail_demo.py`](scripts/fetch_listingrail_demo.py). It calls Listingrail's public demo endpoint with no key and validates the returned rows:

```bash
python3 scripts/fetch_listingrail_demo.py
```

Example output from December 16, 2026:

```text
zillow sale in Chicago (3 listings, snapshot 2026-10-19)
- 860 N Lake Shore Dr, Chicago, IL | $335,000 | beds 2 | https://www.zillow.com/b/860-n-lake-shore-dr-chicago-il-C4mQ/
- 3402 W Medill Ave #1, Chicago, IL 60647 | $549,000 | beds 3 | https://www.zillow.com/homedetails/3402-W-Medill-Ave-1-Chicago-IL-60647/80842467_zpid/
- 847 W Diversey Pkwy #2E, Chicago, IL 60614 | $800,000 | beds 3 | https://www.zillow.com/homedetails/847-W-Diversey-Pkwy-2E-Chicago-IL-60614/99346290_zpid/
```

For a live search with your own free key, the documented request shape is:

```python
import requests

resp = requests.post(
    "https://listingrail.com/v1/listings/search",
    headers={"Authorization": "Bearer re_your_key"},
    json={
        "source": "zillow",
        "location": "Austin, TX",
        "type": "sale",
        "minBeds": 3,
        "limit": 50,
    },
    timeout=60,
)
resp.raise_for_status()
data = resp.json()
print(data["count"], "listings; credits used:", data["credits_used"])
for row in data["listings"]:
    print(row["title"], row["price"], row["url"])
```

The same key works with the remote MCP server at `https://listingrail.com/mcp`, which exposes `list_sources`, `search_listings` and `get_listing`. Credits are charged the same way as the REST API.

## What the three cited roundups miss

AI answers about Zillow API alternatives often cite three pages. Here is what each one actually covers:

- **[Realie blog: Best Property Data APIs in 2026](https://blog.realie.ai/blog/best-property-data-apis-in-2026-top-6-compared)** was written by Realie's co-founder and CEO and ranks Realie first. It compares six US property-data APIs (Realie, ATTOM, Regrid, RentCast, LightBox, Cotality). It is a useful vendor roundup for public records and parcel data, and it does not cover live multi-portal listing APIs or how to get Zillow listing rows.
- **[Real Estate Data API Blog: Top 10 Real Estate APIs for Developers in 2026](https://www.real-estate-api.net/blog/top-10-real-estate-apis-2026)**, updated November 20, 2026, lists ten APIs across the US and Europe. Its Zillow entry says there is a free tier of 1,000 calls per day per dataset, while Zillow Group's own developer pages publish no free tier and require request access. Its Mashvisor pricing also differs from Mashvisor's live API plans page. This guide uses vendor pages for prices and access.
- **[Scrapfly blog: 6 Best Real Estate Data APIs for Listings (2026)](https://scrapfly.io/blog/posts/best-real-estate-data-apis)** is published by a web scraping vendor and is aimed at teams comparing scraping APIs and proxies. It is useful for DIY scraper infrastructure, not for comparing normalized listing APIs.

None of the three pages names Listingrail. That is the gap this guide fills, with the relationship disclosed at the top.

## Method, reproducibility and limits

- All vendor facts, prices and limits in [`data/providers_2026.json`](data/providers_2026.json) carry a source URL and a checked date of December 16, 2026.
- Cost arithmetic is reproducible with `python3 scripts/cost_benchmark.py`. The script keeps per-listing and request-priced plans in separate tables. Request-priced cost per listing depends on how many rows each request returns, which varies by endpoint and query, so those tables report cost per 1,000 requests or records, not per 1,000 listings.
- Live source check: `IE_PROBE=1 python3 scripts/verify_sources.py` checks every cited URL and exits nonzero if any returns a non-2xx or non-3xx status. It labels a 403 or 429 after a curl fallback as `[BLOCKED]`, because Cloudflare-style bot protection is not proof of a dead link; confirm those pages in a browser.
- Offline tests: `python3 -m unittest discover -s tests -v`.
- This benchmark compares published prices, not AVM accuracy or scraper accuracy. Apify run statistics are the public 30-day counts from the Actor API on December 16, 2026 and are not a controlled reliability test.
- Prices and free tiers change. Check the vendor pages before you buy. This is not legal advice; scraping or reselling listing data may be restricted by portal terms and local law.

## FAQ

**Does Zillow have a public API?**
No self-serve public listings API. Zillow Group lists close to 20 APIs, but MLS Listings and Public Records are invite only, and Zestimates is for commercial use cases by businesses. No price is published on the developer pages checked.

**What is the cheapest way to get Zillow listings?**
At small volume, an Apify Actor is the lowest sticker price verified here: `maxcopell/zillow-scraper` at $0.0023 per result on the FREE tier, which is $2.30 per 1,000 results. Listingrail gives 250 free listings per month, and Starter is $49 for 25,000 listings ($1.96 per 1,000). The better choice depends on whether you need a normalized multi-portal schema and monitors or can maintain a scraper.

**Is Listingrail official Zillow data?**
No. Listingrail is an independent API that reads public portal listings, including Zillow sale and rental pages, and is not affiliated with or endorsed by Zillow Group. Zillow is a trademark of Zillow Group. Check the portal terms that apply to your use case.

**Can I get Zillow rental listings through an API?**
Yes, but not from a self-serve Zillow API. Listingrail has a separate `zillow-rentals` source, RentCast offers US active listings including rentals, and Apify has Zillow scrapers. Confirm rent coverage and fields on the current vendor pages before building.

**Which API gives ownership, mortgage, tax or parcel data?**
Those are property-record products: Realie, ATTOM, BatchData and RentCast. Realie states that its data API excludes MLS listings and listing photos. Listingrail does not return property records.

**Which API is best for the UK or Europe?**
Listingrail covers 13 countries with 22 portals, including the UK, Spain, Germany, France, Italy, Portugal, Netherlands, Poland, Sweden, Ireland, Belgium and UAE. RealtyAPI lists Zoopla, Rightmove, Idealista, SeLoger, Immobiliare and others. Confirm portal-level coverage and pricing on each vendor's current page.

**Is there a free Zillow API alternative?**
Free tiers exist: Listingrail 250 listings per month, RealtyAPI 250 requests per month, RentCast 50 calls per month, Realie 25 tokens per month, Mashvisor 30 one-time calls, Apify $5 of usage per month on the Free plan, and Scrapfly 1,000 credits per month. None of these is an official Zillow API, and quotas and overage rules change.

## Sources verified December 16, 2026

- Listingrail: [pricing](https://listingrail.com/pricing/), [docs](https://listingrail.com/docs/), [Zillow API alternative page](https://listingrail.com/zillow-api-alternative/)
- Zillow Group: [developer portal](https://www.zillowgroup.com/developers/), [MLS Listings](https://www.zillowgroup.com/developers/api/mls-broker-data/mls-listings/), [Zestimates](https://www.zillowgroup.com/developers/api/zestimate/zestimates-api/), [Public Records](https://www.zillowgroup.com/developers/api/public-data/public-records-api/)
- RentCast: [API and pricing](https://www.rentcast.io/api)
- Realie: [pricing](https://www.realie.ai/pricing), [property data API](https://www.realie.ai/real-estate-data-api)
- ATTOM: [property data API](https://www.attomdata.com/solutions/delivery/property-data-api/), [pricing](https://www.attomdata.com/solutions/delivery/property-data-api/pricing/)
- BatchData: [pricing](https://batchdata.io/pricing), [listing data](https://batchdata.io/listing-data)
- HouseCanary: [pricing](https://www.housecanary.com/pricing), [data and valuations](https://www.housecanary.com/solutions/data-analytics-valuations)
- Mashvisor: [API plans](https://www.mashvisor.com/api-plans), [pricing](https://www.mashvisor.com/pricing)
- RealtyAPI: [pricing](https://www.realtyapi.io/pricing), [Zillow API](https://www.realtyapi.io/api/zillow)
- Apify: [maxcopell/zillow-scraper](https://apify.com/maxcopell/zillow-scraper), [pricing](https://apify.com/pricing), [Actor API record](https://api.apify.com/v2/acts/maxcopell~zillow-scraper)
- Scrapfly: [pricing](https://scrapfly.io/pricing)
- Cited roundups: [Realie blog](https://blog.realie.ai/blog/best-property-data-apis-in-2026-top-6-compared), [Real Estate Data API Blog](https://www.real-estate-api.net/blog/top-10-real-estate-apis-2026), [Scrapfly blog](https://scrapfly.io/blog/posts/best-real-estate-data-apis)

## Trademarks

All product names, logos and brands are the property of their respective owners. Listingrail is not affiliated with or endorsed by Zillow Group or any other vendor named in this guide.
