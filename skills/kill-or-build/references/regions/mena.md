---
region: mena
name: Middle East and North Africa (GCC focus + Egypt)
countries: [AE, SA, QA, KW, BH, OM, EG, JO]
languages: [en, ar]
currency: AED, SAR, EGP, QAR, KWD
status: verified
---

# MENA pack

## Languages and search words
- Run every `R` layer in English and in Arabic. For Arabic, cover Modern Standard Arabic and add dialect words where buyers use them (Gulf, Egyptian).
- Product words: برنامج, نظام, منصة, تطبيق, أداة, خدمة. AI: بالذكاء الاصطناعي.
- Best-of: أفضل برنامج <job> في السعودية / الإمارات / مصر. Alternative: بديل <rival>.
- Workaround: نموذج اكسل <job>, <job> يدوي, مطلوب مستقل <job>.
- Search with country context: add `السعودية`, `الإمارات`, `مصر`, `KSA`, `UAE`, `Dubai`, `Riyadh`, `Cairo`.

## Local platforms to check for native features (layer `platform`)
| Area | Platforms |
|---|---|
| Commerce | Salla, Zid, Shopify, Amazon.sa / .ae, Noon |
| Payments / BNPL | Tabby, Tamara, Ziina, Paymob, Fawry, HyperPay, Tap |
| Restaurants / POS | Foodics, Marn, Rewaa |
| Accounting / ERP | Qoyod, Daftra, Wafeq, Zoho Books, Odoo |
| Messaging | WhatsApp Business. Note: WhatsApp is the default B2B sales channel, so check the WhatsApp platform features first. |
| HR / payroll | Jisr, ZenHR, Bayzat, Menaitech |
| Super-apps | Careem, Talabat, HungerStation |

## Access notes (tested 2026-12-19 with a plain HTTP fetch)
- These load: Etimad visitor view, Dubai eSupply, ZATCA, Wuzzuf, Mostaql, Khamsat, Salla apps, Zid apps, Odoo apps, Wamda, MENAbytes, GITEX exhibitors.
- These block plain fetches (403): Bayt and MAGNiTT. Use `site:` searches or a browser.
- Egypt e-tenders timed out. Treat it as browser-only and unreliable.

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders (strongest demand) | KSA Etimad (tenders.etimad.sa, visitor view), Dubai eSupply, Abu Dhabi procurement, Egypt e-tenders (etenders.gov.eg) | `site:tenders.etimad.sa <Arabic term>`. Open the visitor view in a browser. Record issuer, value, date. |
| Mandates / approved providers | ZATCA e-invoicing solution providers directory, UAE MoF e-invoicing accredited providers, Egypt ETA e-invoice | Read the official list and count providers. That is a ready-made saturation count for mandate-driven ideas. |
| Job ads (manual work = pain) | LinkedIn Jobs, Bayt (bayt.com), GulfTalent, Naukrigulf, Wuzzuf (wuzzuf.net), Forasna | `site:bayt.com <task>`, `site:wuzzuf.net <task>`, Arabic job titles. Use a browser if fetch returns 403. |
| Paid freelance requests | Mostaql (mostaql.com/projects), Khamsat (khamsat.com/community/requests), Upwork filtered to MENA | `https://mostaql.com/projects?keyword=<Arabic term>`. Record budget ranges, number of bids, repeat clients. |
| App marketplaces | Salla apps (apps.salla.sa), Zid apps (apps.zid.sa), Odoo apps (apps.odoo.com), Zoho Marketplace | Search Arabic and English keywords. Record app count, top apps, price, rating. |
| App stores | iTunes Search API with `country=sa`, `ae`, `eg` and `lang=ar_sa`; Google Play with `gl=SA&hl=ar` | Run Arabic and English terms. Record rating counts. |
| Funding / news | MAGNiTT (magnitt.com), Wamda (wamda.com), MENAbytes (menabytes.com), Zawya, Argaam, Arab News | `site:wamda.com <category>`, `<category> startup raises Saudi OR UAE OR Egypt`, `شركة ناشئة <category> تمويل` |
| Events / exhibitors | GITEX (exhibitors.gitex.com), LEAP (Riyadh), Seamless Middle East, Biban | `site:exhibitors.gitex.com <term>`. Many Gulf B2B vendors exhibit but rank poorly in search. |
| Reviews | Google Maps reviews of local vendors, G2/Capterra for regional vendors, Salla/Zid app reviews | Arabic complaints: `<rival> مشكلة`, `<rival> سيء`, `بديل <rival>` |
| Registries / sizing | UAE National Economic Register, Saudi Business Center, GASTAT (stats.gov.sa), CAPMAS (Egypt), Google Maps category counts | Use for buyer counts and named buyer lists, not as demand proof. |
| Ad spend | Meta Ad Library with country AE / SA / EG, Google Ads Transparency, LinkedIn Ad Library | Count advertisers and how long ads have run. |
| Chatter (weakest) | Arabic X (strong in KSA), LinkedIn posts (UAE B2B), Reddit r/dubai, r/saudiarabia, r/Egypt | Only for buyer wording and hypotheses, never as payment evidence. |

## Buying norms (for wedge and buyer-reach judgments)
- B2B sales run through WhatsApp, LinkedIn and warm introductions. Cold paid ads are weak for B2B.
- Government and semi-government buyers need vendor registration and long cycles.
- Arabic-first UX and dialect quality can be a real wedge, but only with evidence that the incumbents fail at it. "Supports Arabic" alone is not a wedge in 2026.
- Data residency and PDPL (KSA, UAE) and sector regulators (SAMA, CBUAE, DHA/MOH) can block or force demand.
