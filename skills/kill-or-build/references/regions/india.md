---
region: india
name: India
countries: [IN]
languages: [en, hi, hi-latn]
currency: INR
status: verified
---

# India pack

## Languages and search words
- Run every `R` layer in English, Hindi and Hinglish (`hi-latn`, romanised Hindi).
- **en**: most Indian B2B software sites, pricing pages, Play Store listings and job ads are in English. Words: software, app, billing software, GST billing app, "<trade> billing software", "best <job> software India", "<rival> alternative", "<rival> vs". Indians say "format", not "template": `<job> format excel`, `<job> format pdf`, `bill format`.
- **hi** (Devanagari): vendors now publish `/hi` pages. English loanwords written in Devanagari work better than pure Hindi: ऐप, सॉफ्टवेयर, बिलिंग, बिल बुक, जॉब कार्ड, GST बिल. Best-of: `सबसे अच्छा <job> ऐप`. Workaround: `<job> का हिसाब कैसे रखें`, `बिल बुक छपाई`. Alternative: `<rival> का विकल्प`.
- **hi-latn** (Hinglish): used by SMB sellers, vendor blogs and YouTube demos. Patterns: `<trade> ka bill banane wala app`, `<job> app hindi me`, `<trade> ka hisab kitab app`, `<rival> ka alternative`, `<job> kaise banaye`, `kaise use kare`. Words: hisab, khata, udhaar, dukaan, galla.
- **Regional languages** (ta, te, mr, bn, gu, kn, ml, pa): add one when the buyer is tied to a state or is a low-English trade (repair shops, kirana, farmers, local transport). Set it per idea in `idea.md` frontmatter, for example `languages: [en, hi, ta]`. This list replaces the pack list for the india region, so keep `en` and `hi` in it if they still matter. Say why under `## Notes`.
- For regional scripts, mix native script with English loanwords: `பைக் சர்வீஸ் சென்டர் சாப்ட்வேர் ஜாப் கார்டு` returned real Tamil vendor pages, while pure Tamil words returned unrelated pages. Also try `<job> app Tamil language` in English.
- Add country words when a query is ambiguous: India, Indian, GST, INR, ₹, a city name.

## Local platforms to check for native features (layer `platform`)
| Area | Platforms |
|---|---|
| Billing / accounting | TallyPrime (plus paid TDL add-ons from TallyShop and partner stores), Vyapar, myBillBook, Zoho Books, Khatabook, Busy, Marg |
| Payments | UPI apps (PhonePe, Google Pay, Paytm), PhonePe Business, Paytm for Business, Razorpay, Cashfree |
| Commerce / B2B listings | Shopify (India apps), Dukaan, Meesho supplier, IndiaMART, JustDial, ONDC |
| Messaging | WhatsApp Business. It is the default channel for bills, reminders and sales. Check it first. |
| Government rails | GST portal and e-invoice IRPs, Udyam |

- Vyapar and myBillBook publish trade landing pages (automobile, pharmacy, garment and so on) that claim trade features such as job cards. Always search `<platform> <trade> billing software` and read the official page before calling a job unserved.
- Tally rarely ships trade features in the core product. Look for TDL add-ons: they are paid add-ons, so treat the add-on vendor as a `direct` rival.

## Access notes (tested 2026-12-20 with a plain HTTP fetch)
- The test ran from a network outside India. Some sites geo-redirect or refuse foreign traffic: naukri.com redirects to Naukrigulf, vyaparapp.in redirects to a UAE page, and GeM refused connections. GST and e-invoice hosts failed DNS on the test resolver, but www.gst.gov.in loaded (200) through a public resolver. Inside India these may load. From abroad, treat them as browser only.
- These load and return usable content: Google Play search and app pages, the iTunes Search API, Inc42 search, Techjockey search, SoftwareSuggest, Best Software (bestsoftware.co.in), Apna, foundit, Shine, LinkedIn Jobs guest search (rate-limited at times, 429), Fiverr search, Freelancer.in, TenderTiger, TallyShop help pages, Tally partner finder, Razorpay, Cashfree, PhonePe Business, Paytm for Business, Zoho Books India, Khatabook, myBillBook, Busy, Udyam (live factsheet), data.gov.in, SIAM statistics, PIB, Sansad, Tracxn company pages, Entrackr and Business Standard articles, Autocar Professional, Automechanika New Delhi, ACMA, SaaSBoomi, NASSCOM, YouTube search, Google Ads Transparency and the DPDP Act PDF on meity.gov.in.
- These block plain fetches (403): Indeed India, WorkIndia, foundit home page, Upwork, Meesho supplier, NPCI, G2, Capterra India, SaaSworthy, MCA, Zaubacorp, FADA, YourStory search and company pages, TenderKart, Tender247, Reddit, Quora and Meta Ad Library. Truelancer and Google Trends return 429. tdlstore.in loaded once, then returned 403 on retest. Use `site:` searches or a browser.
- These fail or return an empty shell: GeM (connection refused), CPPP and the GePNIC tender list (JavaScript shell or session page), IndiaMART (timeout; its search URL redirects to the export site), JustDial (HTTP/2 error), MoSPI and the VAHAN dashboard (timeouts), the MeitY DPDP page (JavaScript shell), gstn.org.in, the MSME dashboard and Marg (incomplete TLS chain for curl; browsers load them). Treat them as browser only.
- Search URLs that do not search: Entrackr `?s=` returns the home page, Freelancer.in ignores `?keyword=`, TenderTiger keyword paths redirect home, Tofler search returns an error page, and VCCircle search returns almost nothing. Use `site:` searches for these.
- Noisy but working: Techjockey keyword search mixes in collisions (search "garage" also returns GarageBand and LPG gas agency software). The iTunes API pads thin results with unrelated top apps (YouTube, WhatsApp): filter them out.
- Google Play with `hl=en_IN` shows Indian number formats: `1Cr+` downloads, `2.03L reviews`. Parse lakh (L) and crore (Cr) as well as K and M. A plain fetch of an app page shows only about 3 reviews; use a browser to read 1 to 3 star reviews.

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders | GeM (gem.gov.in, browser only), CPPP (eprocure.gov.in/cppp, browser only), TenderTiger (tendertiger.com), TenderKart and Tender247 (browser only) | `site:gem.gov.in <item>`, `<job> tender India`. Most SMB software is never tendered. Use tenders only for government or PSU buyers. |
| Mandates / approved providers | GST portal (gst.gov.in), e-invoice portal (einvoice.gst.gov.in) and its six IRPs (einvoice1 to einvoice6.gst.gov.in), GSP list on gstn.org.in, DPDP Act 2023 (PDF on meity.gov.in) and DPDP Rules 2025 (PIB), sector regulators (RBI, IRDAI, SEBI, CDSCO) | Official hosts often fail from abroad. Third-party guides (taxmann.com, lookuptax.com) load and quote the rules. Count IRPs or GSPs for mandate-driven ideas. |
| Job ads (manual work = pain) | Apna (apna.co), foundit (foundit.in/srp/results?query=), Shine (shine.com/job-search/<role>-jobs), LinkedIn Jobs, Naukri and Indeed India (browser only), WorkIndia (browser only) | Search the manual role: `billing executive`, `service advisor`, `accounts assistant`, `data entry` plus the trade. Apna and Shine role pages show vacancy counts and pay ranges in ₹/month. |
| Paid freelance requests | Fiverr search, Freelancer.in (`site:freelancer.in <job>`), Upwork and Truelancer (browser only) | Record budgets in INR or USD, and whether the buyer is Indian. Indian SMBs rarely post here; expect thin results. |
| App marketplaces | TallyShop and Tally TDL partner stores (tdlstore.in and others, intermittent 403), Zoho Marketplace (JavaScript, browser only), Shopify App Store, Dukaan, IndiaMART software listings (browser only), Techjockey and SoftwareSuggest category pages | `<trade> TDL Tally`, `site:tdlstore.in <trade>`. Record price (often one-off ₹ + GST) and whether the add-on is the only way to get the feature. |
| App stores | Google Play `https://play.google.com/store/search?q=<term>&c=apps&gl=IN&hl=en` (also `hl=hi`), app pages `...details?id=<id>&hl=en_IN&gl=IN`; iTunes Search API `country=in` | Android is where Indian SMB adoption shows. iOS rating counts for SMB tools are tiny (0 to 5). Record installs, review count and last update date. |
| Funding / news | Inc42 (inc42.com/?s=), Entrackr (`site:entrackr.com`), YourStory (`site:yourstory.com`), Tracxn and Inc42 DataLabs company pages, VCCircle, Economic Times, Business Standard | `<job> startup raises India`, `site:inc42.com <category>`. Many small rounds are press releases on news sites: label them as press releases. |
| Events / exhibitors | Automechanika New Delhi, ACMA, SaaSBoomi, NASSCOM events, trade-specific expos | Exhibitor lists for the trade. Trade vendors often skip software events. |
| Reviews | Google Play reviews, Techjockey (techjockey.com/reviews/<product>), SoftwareSuggest, Best Software (bestsoftware.co.in, has alternatives pages), G2 and Capterra India (browser only) | Indian review sites lean to vendors that list or pay, and show very few reviews per product. Play reviews are the better complaint source. |
| Registries / sizing | Udyam factsheet (udyamregistration.gov.in), MSME dashboard (browser only), MCA company master data (browser only), Tofler (`site:tofler.in`), data.gov.in, SIAM statistics, VAHAN dashboard (browser only), PIB and Sansad answers | Buyer counts only, never demand proof. On 2026-12-20 the Udyam factsheet showed 10.47 crore registrations, almost all micro. |
| Ad spend | Meta Ad Library with country IN (browser only), Google Ads Transparency Center (region IN) | Count advertisers and how long ads have run. Never log in. |
| Chatter (weakest) | YouTube (Hindi and Hinglish demos and how-tos), vendor blogs in Hinglish, Reddit r/IndiaBusiness and r/developersIndia (browser only), Quora (browser only) | Only for buyer wording and hypotheses, never as payment evidence. |

## Buying norms (for wedge and buyer-reach judgments)
- SMBs pay by UPI, or through Google Play billing for app subscriptions. Prices are low: ₹99 to ₹999 a month, or ₹699 to ₹4,999 a year, and many tools have a free plan. A paid Tally add-on is a one-off fee plus GST.
- Discovery runs through Google Play, YouTube demos in Hindi or Hinglish, WhatsApp, Tally partners and resellers, and parts or product distributors. Review sites matter less.
- Mobile first and Android first. Many buyers want offline use, thermal printer bills and WhatsApp sharing.
- GST registration is needed only above ₹20 lakh turnover for services (₹40 lakh for goods only, ₹10 lakh in special-category states). E-invoicing applies only above ₹5 crore turnover. So "GST-ready" is a feature for micro buyers, not a mandate that forces demand.
- Personal data (customer names, phone numbers) falls under the DPDP Act 2023 and DPDP Rules 2025. Sector regulators (RBI, IRDAI, SEBI, CDSCO) can block or force demand in finance and health.
