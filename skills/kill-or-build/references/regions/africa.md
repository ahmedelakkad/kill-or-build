---
region: africa
name: Africa (Nigeria, Kenya, South Africa; Ghana as notes)
countries: [NG, KE, ZA]
languages: [en, sw]
currency: NGN, KES, ZAR
status: verified
---

# Africa pack

Covers Nigeria, Kenya and South Africa. Ghana appears only as notes. Egypt is covered by the `mena` pack, so use `mena` for Egyptian ideas.

## Languages and search words
- Run every `R` layer in English. B2B software sites, job ads and tax pages in all three countries are in English.
- Add Swahili (`sw`) for Kenya. Kenyan SMB vendors often have Swahili pages, so Swahili queries find real rivals.
  - Product words: programu (app, software), mfumo (system), app, POS.
  - Job words: risiti (receipt), ankara (invoice), hesabu (accounts, records), stoki or stock, mauzo (sales), madeni (credit owed), duka (shop), biashara (business).
  - Best-of: `programu bora ya <job>`, `mfumo wa <job> kwa duka`. Alternative: `mbadala wa <rival>`. Workaround: `jinsi ya <job>`, `kitabu cha hesabu ya duka`.
- For a single country, set `languages:` in the idea's frontmatter: `[en, sw]` for Kenya, `[en]` for Nigeria or South Africa. Say why under `## Notes`.
- Other languages in SMB chatter. Add them per idea only when the buyer is informal or local and you first find vendor pages in that language:
  - Nigerian Pidgin (`pcm`): common on Nairaland, X and WhatsApp. Useful for buyer wording, rarely for finding software.
  - Yoruba (`yo`, Lagos and the south-west) and Hausa (`ha`, the north): used by market traders. Add only for ideas aimed at informal traders in those areas.
  - Sheng: Kenyan street mix of Swahili and English. Some Kenyan POS apps advertise it. Search it as `sw` phrasing, not as a separate code.
  - Afrikaans (`af`): farm, agri and small-town buyers in South Africa. Worth adding for agri ideas.
  - Zulu (`zu`): consumer chatter. B2B software sites are English, so it is rarely worth adding.
- Add country words to English queries: `Kenya`, `Nairobi`, `Nigeria`, `Lagos`, `South Africa`, `SA`, `Joburg`. Use local terms: `duka`, `agrovet`, `spaza shop`, `POS` (in Nigeria POS also means a card terminal agent, so add `software` or `inventory`).

## Local platforms to check for native features (layer `platform`)
| Area | Platforms |
|---|---|
| Tax and e-invoicing | Kenya: KRA eTIMS (free Online Portal, eTIMS Client, eTIMS Lite web/USSD *222#/app, Shuru WhatsApp chatbot). Nigeria: NRS Merchant Buyer Solution (MBS) e-invoicing. South Africa: SARS eFiling. These free state tools can cover the compliance half of an idea. |
| Mobile money and payments | M-Pesa (Daraja API, M-PESA for Business app, Pochi la Biashara), Airtel Money, Paystack, Flutterwave, Moniepoint, OPay, Yoco, PayFast, SnapScan |
| Accounting and POS | Zoho Books (Kenya edition is eTIMS-approved), QuickBooks, Sage (strong in South Africa), Xero, Odoo, many local Kenyan eTIMS POS vendors |
| Commerce | Jumia, Takealot, Jiji, Shopify, WooCommerce |
| Messaging | WhatsApp Business. It is the default sales and support channel in all three countries. |
| Banking apps | Equity and KCB (Kenya), Moniepoint business accounts (Nigeria), bank merchant apps in South Africa |

## Access notes (tested 2026-12-20 with a plain HTTP fetch)
- These load: South Africa eTenders opportunities, Nigeria BPP, KRA eTIMS pages and the KRA approved-integrator PDF, itax.ke integrator tracker, Nigeria MBS service-provider directory and NRS e-invoice portal, SARS, Information Regulator (POPIA), NDPC, CBN, Kenya ODPC, PCPB licensed premises, Jobberman, MyJobMag (Nigeria and Kenya), BrighterMonday, Corporate Staffing, JobWebKenya, PNet home, CareerJunction, LinkedIn Jobs, Fiverr search, Odoo Apps, Odoo partner lists, Zoho Books Kenya, Yoco partners, Flutterwave Kenya, Safaricom Daraja portal, M-Pesa Business Hub, OPay, SnapScan, Google Play with `gl=KE`, iTunes Search API, Disrupt Africa, The Condia (formerly Benjamindada), TechCentral, Techweez, TechTrendsKE, Ventureburn, IT News Africa, Bizcommunity, The Big Deal newsletter, The Standard and The Star business pages, Kenyans.co.ke, Business Daily, Africa Tech Summit, Seamless Africa, Connected Banking, HelloPeter, CAC home, Kenya BRS, Stats SA, Google Ads Transparency, Ghana GRA, Jobberman Ghana, Ghana Job Site.
- Browser only (403, bot challenge, login wall or JavaScript-only): Kenya PPIP tenders.go.ke (JavaScript app), NRS main site (bot challenge), CAC company search, eCitizen (login), Fuzu, Careers24, Indeed, Upwork, Jumia, Takealot, Jiji, Pigiame, Gumtree, Paystack, Safaricom main site, Moniepoint, PayFast, Sage South Africa, TechCabal, Techpoint Africa, Kenyan Wall Street, Capital FM, Nation, MyBroadband forum, Reddit, Capterra, G2, Meta Ad Library. Use `site:` searches; snippets count only with `(snippet)` in the claim.
- Dropped (timed out twice, 404 or broken search): NOCOPO, the old FIRS domain, PNet search URLs, QuickBooks South Africa and its app store, africathebigdeal.com (use the newsletter instead), CIPC, Nairaland, KNBS, Nigeria NBS, Ghana e-procurement, AfricaCom, Kuhustle, Kenya Central Bank site (redirect loop), Kenya Veterinary Board.
- Not working searches: Freelancer.com keyword search returns unrelated jobs. Business Daily search returns 404. Kenyans.co.ke search returns very few matches. Expired BrighterMonday listings redirect to a category page, so open listings soon after finding them.
- HelloPeter loaded on 2 of 4 tries. Retry before logging it as failed.
- The iTunes Search API with `country=ke` returns mostly KRA's own apps. Kenyan SMB apps are on Android, so use Google Play with `gl=KE`.

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders | South Africa eTenders (etenders.gov.za/Home/opportunities), Nigeria BPP notices (bpp.gov.ng), Kenya PPIP (tenders.go.ke, browser only) | Keyword search on eTenders. For PPIP use a browser or `site:tenders.go.ke <term>`. Record buyer, value, closing date. Government tenders rarely fit SMB tools. |
| Mandates / approved providers | KRA eTIMS pages and the KRA list of approved eTIMS third-party integrators (PDF on kra.go.ke, tracked at itax.ke/tools/etims-integrators); Nigeria MBS service-provider directory (mbs.gov.ng/service-providers-directory) and NRS e-invoice portal (einvoice.nrs.gov.ng); SARS; POPIA (inforegulator.org.za); NDPA (ndpc.gov.ng); Kenya Data Protection (odpc.go.ke); CBN; PCPB licensed premises for agro-dealers | Count listed providers. In late 2026 KRA listed 57 integrators. For mandate-driven ideas this is a ready-made saturation signal, but many POS vendors also reach eTIMS through middleware, so they are not all on the list. |
| Job ads | Jobberman (Nigeria, Ghana), MyJobMag (myjobmag.com, myjobmag.co.ke, .co.za), BrighterMonday (Kenya), Corporate Staffing, JobWebKenya, PNet and CareerJunction (South Africa), LinkedIn Jobs | `https://www.jobberman.com/jobs?q=<task>`, `https://www.brightermonday.co.ke/jobs?q=<task>`, `https://www.myjobmag.co.ke/search/jobs?q=<task>`. Search the manual role: stock controller, invoicing clerk, bookkeeper. |
| Paid freelance requests | Fiverr search, Upwork (browser only) | `https://www.fiverr.com/search/gigs?query=<term>`. Kenyan sellers offer eTIMS and bookkeeping gigs. Few local freelance boards load. |
| App marketplaces | Odoo Apps (apps.odoo.com), Odoo partner lists (kenya-110, nigeria-157, south-africa-239), Zoho Books Kenya, Yoco partners, Flutterwave, Safaricom Daraja, M-Pesa Business Hub | `https://apps.odoo.com/apps/modules/browse?search=<term>` (about 20 eTIMS modules in 2026). Count apps and partners. |
| App stores | Google Play `gl=KE` / `NG` / `ZA` with `hl=en`; iTunes Search API with `country=ke`, `ng`, `za` | Google Play is the main store for SMB apps here. Record downloads and review counts from the listing. |
| Funding / news | Disrupt Africa, The Condia, TechCentral, Techweez, TechTrendsKE, Ventureburn, IT News Africa, Bizcommunity, The Big Deal newsletter (thebigdeal.substack.com); TechCabal and Techpoint Africa via `site:` | `https://disruptafrica.com/?s=<term>`, `https://techweez.com/?s=<term>`, `site:techcabal.com <category>`, `<category> startup raises Kenya OR Nigeria OR South Africa` |
| Events / exhibitors | Africa Tech Summit, Seamless Africa, Connected Banking | Exhibitor and speaker lists. Many local vendors do not exhibit. |
| Reviews | Google Play reviews (Kenya, Nigeria), HelloPeter (South Africa only), Capterra and G2 (browser only), vendor "vs" pages | `<rival> review`, `<rival> problems`, `<rival> vs`. Kenyan POS vendors publish many "vs" and "best POS" pages; treat them as vendor claims. |
| Registries / sizing | Kenya BRS, CAC Nigeria (search is browser only), CIPC (unreliable), Stats SA, PCPB licensed premises (agro-dealers) | Buyer counts and named buyer lists only, not demand proof. |
| Ad spend | Google Ads Transparency Center (loads), Meta Ad Library (browser only) | Count advertisers and how long ads have run. |
| Chatter (weakest) | X (Kenya and Nigeria), Facebook groups, WhatsApp, Nairaland and MyBroadband forum (browser only), Reddit r/Kenya, r/Nigeria, r/southafrica (browser only) | Buyer wording only, never payment evidence. |

## Buying norms
- Kenya: SMBs pay by M-Pesa (paybill or till) and expect monthly plans in KES. Software is often sold through POS hardware dealers, field agents and WhatsApp. Many vendors sell on Android phones and offline mode.
- Nigeria: bank transfer, USSD and card via Paystack or Flutterwave. "POS" often means a card terminal run by an agent, so add `software` or `inventory` to queries. Prices in NGN.
- South Africa: card, EFT and debit orders. Sage, Xero and Yoco are common SMB tools, so check them in the platform layer. POPIA terms are expected.
- Mandates create markets fast. KRA eTIMS applies to every business, including informal ones, and the Finance Act 2026 added a penalty and a no-invoice-no-deduction rule. By late 2026 Kenya had dozens of eTIMS POS vendors, many with hardware and agrovet editions. Nigeria's MBS directory already lists approved e-invoicing providers. Check the approved-provider lists before calling a mandate idea a gap.
- Many local vendor sites are thin. Look for independent adoption (Play downloads and reviews, news) before counting a rival as traction.
- Ghana notes: GRA (gra.gov.gh) loads, so check its tax rules per idea; Jobberman Ghana and Ghana Job Site load for job ads; the Ghana e-procurement portal timed out. Use this pack with care for Ghana and add a Ghana pack if ideas target it often.
