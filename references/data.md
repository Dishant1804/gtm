# Data: source, qualify, enrich, verify

Contents: order of work, sources, qualification pass, waterfall, public addresses, signals, re-enrichment, list output.

This is the largest share of the work, and it decides most campaigns.

## Order of work

**Source accounts → qualify companies → find contacts → verify → launch.**

Qualify before enriching. Enrichment costs credits per contact, and only 50-60% of a raw export fits the ICP.

## Sources

| Type | Best for | Notes |
|---|---|---|
| Directories and Google Maps | Local business, niche verticals | Query zip by zip, because city-level queries truncate. Many trades have no LinkedIn presence |
| Account databases | Broad B2B | Expect about 60% usable |
| Lookalike tools (AI Ark, Disco) | Scaling a proven win | Seed with the best clients |

Niche directories are the edge: association member lists, certification registries, government filings, award winners. Competitors do not buy these.

| Database | Covers |
|---|---|
| Apollo, ZoomInfo | Broad B2B |
| Crunchbase | Funding, company news |
| BuiltWith | Tech stack |
| Store Leads | Ecommerce stores |
| Clutch | Agencies |
| GetLatka | SaaS companies |
| Shovels | Construction, permits |
| PitchBook | VC, PE, M&A |
| D7 Lead Finder | Local businesses |

An API connection through Clay can cost less than a seat. Prefer official exports and APIs. Scraping can breach a site's terms, so tell the user when a plan depends on it.

## Qualification pass

An agent reads each company website, then a small, cheap model classifies it against the ICP. Use a frontier model only on what survives. Cut everything below an 80% match. This typically lifts fit from 50-60% to 90-95%.

Prompt template:

```
You decide whether a company fits our ICP. Use only the website content provided.

FITS when all are true:
- {{criterion 1}}
- {{criterion 2}}

DOES NOT FIT when any is true:
- {{disqualifier 1}}
- {{disqualifier 2}}

Score 0-100:
90-100 meets every criterion, with evidence on the page
80-89  meets every criterion, one inferred
50-79  one criterion unclear or unmet
0-49   hits a disqualifier or clearly a different business

If the page is unreachable or empty, return verdict "no_data". Do not guess.
If you find no evidence for a criterion, say so. Do not invent any.

Return JSON: {"verdict": "fit|no_fit|no_data", "score": 0-100,
"reason": "one sentence", "evidence": "quoted text", "source_url": "..."}
```

- Define what the ICP is **not** as clearly as what it is. Without that, models approve marginal companies to be helpful.
- Require a written reason. Reading reasons in bulk shows where the definition is wrong.
- Test on 50 records first: 10 clear yes, 10 clear no, 30 uncertain. Compare with human judgment before running at volume.

| Symptom | Cause |
|---|---|
| Keeps companies you would drop | Disqualifiers too vague |
| Drops companies you would take | One criterion too narrow. Read 20 rejection reasons |
| Generic reasons | Shallow reading. Require a cited page |
| Scores cluster on one number | Bands not distinct enough |

## Enrichment waterfall

Stack providers cheapest first and send only the misses to the next, for example Icypeas → Prospeo → LeadMagic. This finds 20-30% more contacts than one provider. Verify with MillionVerifier. Add BounceBan to test catch-all addresses instead of dropping them. Keep bounces under 3%.

Re-check the provider order against current prices and hit rates on a 200-row sample.

## Public addresses on local lists

On local lists, 50-70% of findable addresses are `info@` or Gmail. Filtering to named company addresses deletes half the market. In one test, public site addresses needed 55 contacts per positive reply against 95 for paid data.

If you use them:
- Use a separate sending instance, so a bad list cannot hurt the main reputation.
- Use Google inboxes only.
- Drop the first-name variable.
- Read `compliance.md` first. Personal Gmail addresses trigger Google's bulk-sender rules, and sole traders count as individuals in some countries.

## Buying signals

Firmographics say who. Signals say when. For demand capture, signals are the whole strategy.

| Signal | Where |
|---|---|
| Hiring for the role the product replaces | LinkedIn jobs, careers page |
| Running paid ads | Adyntel, Apify, public ad libraries |
| Funded in the last 12 months | Crunchbase |
| Hiring for sales | LinkedIn jobs, careers page |
| Recent launch | News search, Exa |
| Sales staff complaints | Glassdoor |

The first two carry most weight. Requiring active ads cut lists by about 30% and doubled reply rate. Hiring for the replaced role ran 2-3x a firmographic-only list.

Score each account out of 100 from fit plus signals, store each signal with its source URL and date, and work accounts above 50 by hand. Do not confuse this score with the 80% qualification cutoff.

Build market coverage first, then layer two or three signals. Signals alone give a perfect list of 300 companies and an empty quarter.

## Re-enrich old lists

30-50% of contacts on a 6-month-old list have changed jobs or have new details. Re-run the waterfall, verify, remove anyone who booked or **opted out**, and use a new angle. One re-run of 1,532 silent prospects got an 11.75% reply rate.

## List output

One row per contact: company, domain, segment, fit score, fit reason, signals with source and date, name, title, email, verification status, email source, country, suppression status. Deduplicate by email and domain. Check against customers, open deals and the suppression list. Report counts at each stage so the drop-off is visible.
