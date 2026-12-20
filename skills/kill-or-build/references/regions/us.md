---
region: us
name: United States
countries: [US]
languages: [en]
currency: USD
status: verified
---

# United States pack

## Search words
`best <job> software`, `<job> software for small business`, `<job> app`, `<rival> alternative`, `<rival> pricing`, `<job> template`, `<job> virtual assistant`.

## Local platforms to check for native features
Intuit (QuickBooks, Mailchimp), Square, Toast (restaurants), ServiceTitan / Jobber / Housecall Pro (home services), Gusto / Rippling / ADP (payroll and HR), Clio (legal), athenahealth / Epic (health), Procore (construction), Amazon, Etsy, eBay, Yelp, Nextdoor.

## Access notes (tested 2026-12-19 with a plain HTTP fetch)
- These load: SAM.gov, USAspending, the YC directory and the Shopify App Store.
- Indeed blocks plain fetches (403), so use `site:indeed.com` searches. G2 and Capterra also block (see `global.md`).

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders | SAM.gov contract opportunities, USAspending.gov awards, state procurement portals | `site:sam.gov <job>`. Search USAspending for awarded amounts. |
| Job ads | Indeed (indeed.com), LinkedIn Jobs, ZipRecruiter, Glassdoor | `site:indeed.com <task phrase>`. Look for roles that exist only to do the job by hand. |
| Paid freelance requests | Upwork, Fiverr | `site:upwork.com/freelance-jobs <job>`. Record budgets. |
| Reviews | G2, Capterra, GetApp, TrustRadius, Trustpilot | Category pages, then 1-3★ reviews of the leaders. |
| Marketplaces | Shopify App Store, QuickBooks App Store (apps.intuit.com), Salesforce AppExchange, HubSpot marketplace | Listing counts, ratings, review counts. |
| Funding | Crunchbase snippets, TechCrunch, YC directory, SEC Form D filings | `<job> startup raises`, `site:ycombinator.com/companies <job>` |
| Communities | Reddit (r/smallbusiness, r/SaaS, the buyer's industry subreddit), Hacker News, industry forums | Buyer wording only, not payment proof. |
| Registries / sizing | Census County Business Patterns, BLS occupation data | Buyer counts only. |
| Ad spend | Meta Ad Library (US only shows political ads with spend; count commercial advertisers and how long their ads have run), Google Ads Transparency Center | Advertiser counts and how long they've run. |

## Buying norms
- SMBs buy self-serve by card after a free trial. Price anchors are public.
- Mid-market and enterprise buyers need SOC 2 and security reviews.
- Health data needs HIPAA, and finance tools face state licensing.
