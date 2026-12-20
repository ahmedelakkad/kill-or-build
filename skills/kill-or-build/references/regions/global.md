---
region: global
name: Global baseline
languages: [en]
currency: USD
status: verified
---

# Global baseline (always runs)

## Platform-native check (layer `platform`)
For each platform below that the idea's buyer plausibly already uses, search `<platform> <job>` and the platform's help or feature pages. Record a hit as `platform_native`, with `source_type=official` when the URL is the platform's own page.

| Buyer uses... | Check these platforms |
|---|---|
| Any office work | Microsoft 365 Copilot, Google Workspace with Gemini, Notion AI, Slack AI, Zoom AI Companion |
| General AI | ChatGPT (GPTs, projects, agents, connectors), Claude, Gemini, Perplexity, Copilot |
| Marketing / social | Meta Business Suite and Meta AI ad tools, Instagram, TikTok Symphony, LinkedIn, Canva (Magic Studio, brand kit), Adobe Express / Firefly, HubSpot (Breeze), Mailchimp |
| Sales / CRM | HubSpot, Salesforce (Einstein / Agentforce), Zoho, Pipedrive, Apollo |
| Messaging | WhatsApp Business app and Platform, Telegram Business, Intercom (Fin), Zendesk AI |
| Commerce | Shopify (Magic, Sidekick), WooCommerce, Amazon Seller tools, Stripe, PayPal, Square |
| Finance / ops | QuickBooks (Intuit Assist), Xero, Zoho Books, Odoo, SAP Business One, NetSuite |
| Developers | GitHub Copilot, Cursor, Vercel v0, Replit, Supabase, Cloudflare |
| No-code / automation | Zapier (AI agents), Make, n8n, Airtable AI, Google AppSheet |
| Design / web | Figma (AI), Framer, Webflow, Wix (AI site builder), Squarespace |

## Access notes (tested 2026-12-19 with a plain HTTP fetch)
- Plain fetches are blocked (403) by G2, Capterra, Product Hunt, There's An AI For That, AlternativeTo and Meta Ad Library. Use `site:` searches, where snippets are allowed as evidence if they show the fact. Use a browser if one is available.
- These load fine: the iTunes Search API, the HN Algolia API, Shopify App Store, the YC directory, Failory and Google Ads Transparency.
- A blocked fetch is logged as `blocked`, not as an empty result.

## Global sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Competitor census | Web search; G2 (g2.com) and Capterra (capterra.com) category pages; Product Hunt (producthunt.com); There's An AI For That (theresanaiforthat.com); AlternativeTo (alternativeto.net) | `site:g2.com <job> software`, `site:producthunt.com <job>`, `site:theresanaiforthat.com <job>`, `<rival> alternatives` |
| App stores | Apple App Store via the iTunes Search API, Google Play | `https://itunes.apple.com/search?term=<term>&country=us&entity=software&limit=50` (change `country` per region); `https://play.google.com/store/search?q=<term>&c=apps` |
| Marketplaces | Shopify App Store (apps.shopify.com), HubSpot App Marketplace, Zapier app directory, Chrome Web Store, Atlassian Marketplace, Salesforce AppExchange | `site:apps.shopify.com <job>`, then read listing counts, ratings and review counts |
| Funding | Crunchbase snippets, TechCrunch, Y Combinator company directory (ycombinator.com/companies) | `<job> startup raises`, `site:ycombinator.com/companies <job>` |
| Failure | Startup post-mortems, Failory (failory.com), HN | `<job> startup shut down`, `site:failory.com <category>` |
| Demand (behaviour) | Upwork and Fiverr (paid requests and gig prices), Indeed or LinkedIn Jobs (people hired to do it by hand), G2/Capterra 1-3★ reviews | `site:upwork.com/freelance-jobs <job>`, `site:linkedin.com/jobs <task phrase>` |
| Developer tools only | GitHub, npm, PyPI, Hacker News (hn.algolia.com API) | `https://hn.algolia.com/api/v1/search?query=<term>` |
| Ad spend | Meta Ad Library (facebook.com/ads/library), Google Ads Transparency Center (adstransparency.google.com), LinkedIn Ad Library | Count advertisers, how long ads have run, and creative variants. Never log in. |
