---
region: uk-eu
name: United Kingdom and European Union
countries: [GB, DE, FR, ES, IT, NL, IE, SE, PL]
languages: [en, de, fr, es]
currency: GBP, EUR
status: verified
---

# UK and EU pack

## Languages
- Run every `R` layer in English, German, French and Spanish.
- For a single country, list only the languages its buyers search in, in the idea's frontmatter: `languages: [de, en]`. The script then checks coverage for those languages instead of the whole pack. Say why under `## Notes` in `idea.md`.
- Product words:
  - German: Software, Tool, App, Lösung. Best-of: `beste <job> Software`. Alternative: `<rival> Alternative`.
  - French: logiciel, outil, application. Best-of: `meilleur logiciel <job>`. Alternative: `alternative à <rival>`.
  - Spanish: software, herramienta, aplicación. Best-of: `mejor software <job>`. Alternative: `alternativa a <rival>`.

## Local platforms to check for native features
Sage, Xero, DATEV (DE accounting), Lexware, Pennylane (FR), Holded (ES), Personio / HiBob (HR), Shopware / JTL (DE commerce), PrestaShop (FR), Mollie / Adyen / Klarna (payments), Doctolib (health, FR/DE), Booking.com, local bank apps with built-in invoicing.

## Access notes (tested 2026-12-19 with a plain HTTP fetch)
- These load: Find a Tender, Contracts Finder, Companies House, the HMRC MTD software list, StepStone, Welcome to the Jungle, InfoJobs, PeoplePerHour, Freelancermap, OMR Reviews, Sifted, EU-Startups and the Shopware Store.
- These block plain fetches: Malt and PrestaShop Addons (403), and TED (405). Use `site:` searches or a browser.

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders | UK Find a Tender (find-tender.service.gov.uk), UK Contracts Finder, EU TED (ted.europa.eu) | Search by keyword and CPV code. Record buyer, value and award. |
| Mandates / approved providers | HMRC Making Tax Digital software list (UK), Peppol / national e-invoicing provider lists (FR 2026, DE B2B e-invoice), GDPR / EU AI Act obligations | Count listed providers for mandate-driven ideas. |
| Job ads | Indeed, LinkedIn Jobs, Reed and Totaljobs (UK), StepStone (DE), Welcome to the Jungle (FR), InfoJobs (ES) | Native-language task phrases. |
| Paid freelance requests | Malt (FR/DE/ES), PeoplePerHour (UK), Upwork, Freelancermap (DE) | Budgets and repeat requests. |
| Reviews | G2, Capterra (with local-language sites), Trustpilot, OMR Reviews (DE), appvizer (FR) | Category pages plus 1-3★ reviews. |
| Marketplaces | Shopify, Shopware Store, PrestaShop Addons, Xero App Store, Sage marketplace, DATEV Marketplace | Listing counts, ratings. |
| Funding | Sifted (sifted.eu), Dealroom snippets, EU-Startups (eu-startups.com), TechCrunch | `site:sifted.eu <category>`, `site:eu-startups.com <category>` |
| Registries / sizing | UK Companies House, Eurostat business statistics, OpenCorporates | Buyer counts and names only. |
| Ad spend | Meta Ad Library: in the EU, all ads are searchable with reach data under the DSA. Also Google Ads Transparency Center. | In the EU, Meta reach per ad is real evidence of spend. |

## Buying norms
- GDPR data-processing terms and EU data hosting are expected. B2B buyers often ask for an invoice or SEPA payment rather than a card.
- Expect a local-language UI and local accounting or tax integrations (DATEV, MTD).
