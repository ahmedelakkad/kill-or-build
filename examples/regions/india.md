---
region: india
name: India
countries: [IN]
languages: [en, hi]
currency: INR
status: draft
---

# India pack

Drafted by region discovery on 2026-12-20 (searches S1-S34 of idea `india-spray-drone-operator-jobs`). Unverified draft.

## Languages and search words
- **en**: most Indian B2B software sites, pricing pages, Play Store listings and job ads are in English (S1: embedworkflow.com/blog/selling-saas-in-india "You generally don't need to translate B2B SaaS into Indian languages"). Words: software, app, platform, "best <job> software India", "<rival> alternative", "<job> excel format".
- **hi**: rural / agri / MSME sellers publish Hindi pages (S12-S13: skyspray.in/hi, tatya.app/hi, kisan.ag/apps.html). Words: ऐप (app), सॉफ्टवेयर (software), प्लेटफ़ॉर्म, बुकिंग, बिल / बिलिंग, रजिस्टर (register/logbook), "सबसे अच्छा <job> ऐप", "<job> एक्सेल फॉर्मेट".
- Hinglish (`hi-latn`) is common in YouTube titles and WhatsApp but rarely on product pages; not listed as a required language. Regional languages (mr, te, ta, kn, pa, gu) matter for agri; add per idea via `languages:` override when the idea targets a state.

## Local platforms to check for native features
- Billing/accounting: Tally (TallyPrime), Vyapar, Zoho Books, Khatabook, myBillBook (S10).
- Payments/messaging: UPI apps (PhonePe, Google Pay, Paytm), WhatsApp Business (S11), Razorpay.
- Government/agri: DigitalSky (DGCA drone registry; fetch failed from plain curl), Kisan / agriculture ministry portals (agriwelfare.gov.in blocked by plain fetch).

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders | GeM gem.gov.in (plain fetch failed: browser only), CPPP eprocure.gov.in (200), tender aggregators tenderkart.in, tender247.com | `site:gem.gov.in <item>`, `<job> tender India` |
| Mandates / approved providers | DGCA DigitalSky (browser only), Ministry of Agriculture SOPs, CIB&RC (pesticide approvals) | `<job> DGCA rules`, `<job> SOP ministry of agriculture` |
| Job ads | Naukri naukri.com (307 redirect then loads), Indeed India in.indeed.com (403, browser only), LinkedIn | `site:naukri.com <role>` |
| Paid freelance requests | Freelancer.in (200), Upwork (403, browser only) | `site:freelancer.in <job>` |
| App marketplaces | IndiaMART (indiamart.com, plain fetch failed: browser only; also lists software with INR prices), Tally partner solutions | `site:indiamart.com <job> software` |
| App stores | iTunes Search API `country=in` (200); Google Play `gl=IN&hl=en` / `hl=hi` (200) | `https://itunes.apple.com/search?term=<t>&country=in&entity=software` |
| Funding / news | Inc42 (200), Entrackr (200), YourStory (200), bharat.digital funding lists | `<job> startup raises site:inc42.com` |
| Events / exhibitors | Drone International Expo droneinternationalexpo.com (406 to curl: browser only), Bharat Drone Mahotsav | exhibitor lists |
| Reviews | Capterra India capterra.in (403, browser only; use `site:` snippets), SaaSworthy (403), bestsoftware.co.in, SoftwareDekho; Play Store reviews | `site:capterra.in <job>` |
| Registries / sizing | MCA (mca.gov.in 403, browser only), Tofler tofler.in (200), corptick.com | company name lookups |
| Ad spend | Meta Ad Library, Google Ads Transparency Center | never log in |
| Chatter (weakest) | YouTube (Hindi/Hinglish demos), Instagram reels, Reddit r/developersIndia | |

## Buying norms
- SMBs and rural service businesses pay by UPI (default payment rail, S14 eishwar.com) and expect GST invoices; Indian SMB billing apps sell at low annual INR prices (Vyapar ~₹2,873/yr on IndiaMART, S10).
- Discovery is via Play Store, WhatsApp, YouTube demos, dealers and OEM channels more than review sites; mobile-first Android.
- Regulation: drones need DGCA DigitalSky registration and certified remote pilots; agri-spraying follows Ministry of Agriculture SOPs and pesticide approvals (checked per idea under the `regulatory` layer). DPDP Act 2023 governs personal data.
