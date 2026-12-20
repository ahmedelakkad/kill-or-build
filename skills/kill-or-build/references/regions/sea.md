---
region: sea
name: Southeast Asia (Indonesia, Philippines, Vietnam, Thailand, Malaysia)
countries: [ID, PH, VN, TH, MY]
languages: [en, id, vi, th, ms, tl]
currency: IDR, PHP, VND, THB, MYR
status: verified
---

# Southeast Asia pack

## Languages and search words
Each country searches in its own language. English is common for software and startup terms, and less common among micro and small business owners.

| Country | B2B buyers search in | Notes |
|---|---|---|
| Indonesia | `id`, then `en` | SMEs (UMKM) search in Indonesian. Software sites, startup news and many job titles also use English. |
| Philippines | `en`, then `tl` | B2B software, job ads and tenders are in English. Filipino or Taglish shows up in chatter and micro-business groups. |
| Vietnam | `vi`, then `en` | Almost all SME buying happens in Vietnamese. English is for startup news and IT jobs. |
| Thailand | `th`, then `en` | SMEs search in Thai. English shows up in startup news and some enterprise software. |
| Malaysia | `en` and `ms` | Both are used for B2B. Many SME owners also read Chinese. Add `zh` in the idea if that is the buyer. |

- For a single-country idea, list only that country's languages in the idea's frontmatter, for example `languages: [id, en]` for Indonesia or `languages: [vi, en]` for Vietnam. The script then checks coverage for those languages instead of all six. Say why under `## Notes` in `idea.md`.
- Product words and phrasing:
  - Indonesian: aplikasi, software, sistem, platform. Best-of: `aplikasi <job> terbaik`, `software <job> untuk UMKM`. Alternative: `alternatif <rival>`. Workaround: `template excel <job>`, `jasa <job>`, `jasa pengurusan <permit>`.
  - Vietnamese: phần mềm, ứng dụng, nền tảng, công cụ. Best-of: `phần mềm <job> tốt nhất`. Alternative: `phần mềm thay thế <rival>`. Workaround: `mẫu excel <job>`, `dịch vụ <job>`.
  - Thai: โปรแกรม, แอป, ซอฟต์แวร์, ระบบ. Best-of: `โปรแกรม<job> ที่ดีที่สุด`. Alternative: `<rival> ทางเลือก`. Workaround: `แบบฟอร์ม excel <job>`, `รับทำ<job>` (freelancers offering the job).
  - Malay: perisian, aplikasi, sistem. Best-of: `perisian <job> terbaik Malaysia`. Alternative: `alternatif <rival>`. Workaround: `templat excel <job>`, `khidmat <job>`.
  - Filipino / Taglish: use for chatter only, for example `app para sa <job>`, `paano mag-<job>`. Run the real layers in English.
- Indonesian and Malay share words but not terms. For example, Indonesia says `sertifikasi halal` and Malaysia says `pensijilan halal`. Do not count a Malaysian result as Indonesian evidence.
- Use the buyer's own words: `UMKM` / `UMK` (Indonesia), `MSME` (Philippines), `SME` / `PKS` (Malaysia), `SME` / `เอสเอ็มอี` (Thailand), `doanh nghiệp nhỏ và vừa` / `hộ kinh doanh` (Vietnam).

## Local platforms to check for native features (layer `platform`)
| Area | Platforms |
|---|---|
| Government systems the buyer must use | Indonesia: OSS (business licence), Coretax (tax), SIHALAL (halal). Malaysia: MyInvois. Philippines: BIR EIS. Vietnam: GDT e-invoice portal. Thailand: RD e-Tax Invoice. Check these first for compliance ideas: they are free and every buyer already uses them. |
| Commerce | Shopee, Tokopedia and TikTok Shop, Lazada, Tiki (VN), LINE SHOPPING (TH) |
| Accounting / ERP | Indonesia: Mekari Jurnal, Accurate, Kledo, Paper.id. Vietnam: MISA, Base.vn, 1Office. Thailand: PEAK, FlowAccount. Malaysia: SQL Account, AutoCount, Bukku, QNE. Also Xero and Odoo. |
| POS | Indonesia: Moka, majoo, Qasir, Olsera, Pawoon, ESB. Vietnam: KiotViet, Sapo, Haravan. Malaysia: StoreHub. Thailand: Wongnai for business. |
| Payments | QRIS, GoPay, OVO, DANA, Xendit (ID); GCash, Maya (PH); MoMo, ZaloPay, VietQR (VN); PromptPay, 2C2P (TH); DuitNow / PayNet (MY) |
| Messaging and super-apps | WhatsApp Business (ID, MY, PH), Zalo OA (VN), LINE OA (TH), Grab and GoFood merchant tools, Facebook groups and pages |
| HR / payroll | Mekari Talenta, GajiHub (ID); Hiredly and JobStreet employer tools; Base.vn (VN) |

Local POS and accounting vendors often sell compliance help as a paid service, not a software feature (for example, majoo sells halal certification help through majoo expert). Log that as `indirect` with the vendor as `company`, not as `platform_native`.

## Access notes (tested 2026-12-20 with a plain HTTP fetch)
- These load: BPJPH (bpjph.halal.go.id), JDIH BPJPH, OSS, AHU, Coretax DJP, pajak.go.id, ISB LKPP, Opentender, Kalibrr (id and com), Karir.com home, Fastwork.id, Sribu, Freelancer.co.id, Mekari Jurnal integrations, Accurate, Moka, majoo, Qasir, Olsera, Kledo, Paper.id, Shopee (all five countries), Lazada (all five countries), GoPay, OVO, QRIS, GoFood merchant help, Grab merchant pages (ID, PH, MY, VN, TH), DailySocial, KrASIA, DealStreetAsia sections, Katadata, CNBC Indonesia, Kaskus, PhilGEPS notices, BIR and BIR EIS, DTI BNRS, OnlineJobs.ph, GCash, Maya, BusinessWorld, Rappler, Muasamcong (now muasamcong.mof.gov.vn), GDT and the e-invoice portal, VietnamWorks, CareerViet, Vieclam24h, MISA, KiotViet, Haravan and the Haravan app store, Sapo and the Sapo app store, Zalo OA, MoMo, ZaloPay, VnExpress, CafeBiz, CafeF, Tinhte, dangkykinhdoanh.gov.vn, Thai e-GP, RD and e-Tax Invoice, JobThai, JobBKK, LINE for Business, Bank of Thailand, 2C2P, Techsauce, Bangkok Post, Pantip, NSO, MyProcurement (myprocurement.treasury.gov.my), MyInvois and its SDK, LHDN e-Invois, Hiredly, Maukerja, Mudah, SSM and SSM e-Info, PayNet / DuitNow, JAKIM halal portal, MIHAS, THAIFEX, Food Ingredients Asia, Vietnam Foodexpo, The Star, Vulcan Post, Digital News Asia, DOSM, MDEC, Lowyat forum pages, Bukku, SQL Account, StoreHub, PEAK, FlowAccount, Google Play, the iTunes Search API, Google Ads Transparency, TikTok Ad Library, VietQR, Xero, Odoo, the tender aggregators duniatender.com and reviutender.com, cmsbl.halal.go.id, halohalal.id, Food & Hotel Thailand, Wongnai, LINE SHOPPING seller, Base.vn, 1Office, GajiHub, ESB and Pawoon.
- These block plain fetches (403): INAPROC and SPSE INAPROC, JobStreet (ID, PH, MY), Jobsdb (TH), Glints, Loker.id, Projects.co.id, Xendit, BPS, Tech in Asia, e27, SEC Philippines and Check with SEC, PSA, ePerolehan (MY), SME Corp, Bank Negara, BSP, TopCV, ITviec, vLance, voz.vn, Tiki, MeInvoice, Fastwork.co (TH), Blognone, depa, DICT, Upwork, Reddit, Capterra and GetApp, and Meta Ad Library. Use `site:` searches or a browser.
- These timed out from outside the region and may be geo-filtered: halal.go.id, info.halal.go.id, LPSE instances (lpse.*.go.id), SiRUP, e-Katalog LKPP, LKPP, Kemenkop UKM, Tokopedia, GoBiz, DANA, DBD Thailand (503), GSO Vietnam, MPI, PromptPay.io, LPPOM MUI, Mekari Talenta, AutoCount, aihalal.halal.go.id. Treat them as browser only and unreliable.
- SIHALAL (ptsp.halal.go.id) and Zalo business tools load only a login page. Never log in.
- BPJPH files load from cmsbl.halal.go.id: official SIHALAL user manuals, SJPH templates and decrees as PDF. Use them as `official` rows when you check what the government system already does. aihalal.halal.go.id timed out on a plain fetch but opened with a page-extraction tool.
- Keyword URLs that work: Kalibrr (`kalibrr.id/id-ID/home/te/<term>`, `kalibrr.com/home/te/<term>`), JobThai (`/th/jobs?keyword=`), JobBKK (`?keyword=`), Hiredly (`/jobs?search=`), OnlineJobs.ph (`?jobkeyword=`), VietnamWorks (`/viec-lam?q=`), CareerViet, Fastwork.id (`/search?q=`), Pantip (`/search?q=`), Google Play (`gl=<CC>&hl=<lang>`), the iTunes Search API (`country=id|ph|vn|th|my`).
- Keyword URLs that do NOT work (they return the same generic page for any term): Freelancer.co.id `?keyword=`, DailySocial `?s=`, KrASIA `?s=`, the Sapo app store `?q=`. Karir.com search returns a script-only shell. Use `site:` searches instead.
- LPSE packages are easiest to reach through tender aggregators that copy SPSE data: duniatender.com and reviutender.com both load and show agency, ceiling value, winner and bidder count.

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders (strongest demand) | ID: INAPROC / SPSE and LPSE (browser only), Opentender (opentender.net), tender aggregators duniatender.com and reviutender.com. PH: PhilGEPS (notices.philgeps.gov.ph). VN: Muasamcong (muasamcong.mof.gov.vn). TH: e-GP (gprocurement.go.th, process3 search). MY: MyProcurement (myprocurement.treasury.gov.my), ePerolehan (browser only). | `tender <job> UMKM dinas`, `site:reviutender.com <term>`, `site:duniatender.com <term>`. In Indonesia, a dinas or ministry often buys the service on behalf of SMEs: record issuer, ceiling (pagu / HPS), winner and bidder count, and note that the payer is the government, not the SME. |
| Mandates / approved providers | ID: Coretax and e-Faktur (coretaxdjp.pajak.go.id, pajak.go.id, PJAP partners), BPJPH halal rules and SIHALAL (bpjph.halal.go.id, jdih.halal.go.id, manuals on cmsbl.halal.go.id), OSS licences. MY: LHDN MyInvois (myinvois.hasil.gov.my, sdk.myinvois.hasil.gov.my, hasil.gov.my/e-invois). PH: BIR EIS (eis-cert.bir.gov.ph, bir.gov.ph/eis). VN: e-invoice under Decree 70/2025 (hoadondientu.gdt.gov.vn, gdt.gov.vn). TH: RD e-Tax Invoice (etax.rd.go.th). Halal in MY: JAKIM (halal.gov.my). | Read the official rule and the latest amendment. Rules move fast in this region: deadlines get deferred and requirements change. Always search `<rule> <current year>` and log the newest change as `regulatory`. Check whether the government gives the service free to SMEs (for example a free quota) before assuming SMEs will pay. |
| Job ads (manual work = pain) | ID: Kalibrr (kalibrr.id), Karir.com, JobStreet and Glints (browser only), Loker.id (browser only). PH: Kalibrr (kalibrr.com), OnlineJobs.ph, JobStreet (browser only). VN: VietnamWorks, CareerViet, Vieclam24h, TopCV (browser only). TH: JobThai, JobBKK, Jobsdb (browser only). MY: Hiredly, Maukerja, Mudah jobs, JobStreet (browser only). | Local job titles, for example `staf administrasi halal`, `admin pajak`, `nhân viên kế toán`, `เจ้าหน้าที่บัญชี`, `eksekutif halal`. Job-board copies on small aggregator sites often link back to JobStreet. |
| Paid freelance requests | ID: Fastwork.id (service listings with prices), Sribu, Projects.co.id (browser only), Freelancer.co.id. PH: OnlineJobs.ph (employer posts with pay). TH: Fastwork.co (browser only). VN: vLance (browser only). | `site:fastwork.id <term>`. Fastwork listings are sellers offering the job with prices. That shows supply and price, not buyer demand. |
| App marketplaces | ID: Mekari Jurnal integrations (jurnal.id/id/integrasi), Accurate, majoo, Moka. VN: Haravan app store (apps.haravan.com), Sapo app store (apps.sapo.vn), MISA, KiotViet. TH: LINE OA tools. MY: StoreHub, SQL Account, Bukku. All: Shopee, Lazada and TikTok Shop seller centres. | Browse the store category pages. Record app count, top apps, price and rating. |
| App stores | iTunes Search API with `country=id`, `ph`, `vn`, `th`, `my`; Google Play with `gl=ID&hl=id`, `gl=VN&hl=vi`, `gl=TH&hl=th`, `gl=MY&hl=ms`, `gl=PH&hl=en` | Run local-language and English terms. Read install counts on the Play listing page. Many keyword results are consumer apps: filter them out before counting. |
| Funding / news | Regional: DealStreetAsia (country sections), KrASIA, Tech in Asia and e27 (browser only). ID: DailySocial, Katadata, CNBC Indonesia. PH: BusinessWorld, Rappler. VN: CafeBiz, CafeF, VnExpress, VietnamNet tech. TH: Techsauce, Bangkok Post. MY: Vulcan Post, Digital News Asia, The Star. | `site:dailysocial.id <term>`, `site:techinasia.com <term> startup`, `<category> startup raises Indonesia OR Vietnam OR Thailand OR Philippines OR Malaysia`, `startup <kategori> pendanaan`, `startup <lĩnh vực> gọi vốn`. |
| Events / exhibitors | MIHAS (Malaysia halal), THAIFEX (Thailand food), Food Ingredients Asia, Vietnam Foodexpo, Food & Hotel Thailand, Tech in Asia events (browser only) | Exhibitor lists find B2B vendors that rank poorly in search. |
| Reviews | Google Play reviews, Pantip (TH), Kaskus (ID), Lowyat forum (MY), Tinhte (VN), Facebook groups, local blogs by SME owners | `<rival> keluhan`, `<rival> error`, `<rival> lỗi`, `<rival> ปัญหา`, `<rival> masalah`. Government portals get many complaints in news and SME blogs. Those are usable `review` rows when they quote the specific problem. |
| Registries / sizing | ID: AHU (ahu.go.id), OSS. PH: DTI BNRS, SEC (browser only). VN: dangkykinhdoanh.gov.vn. TH: DBD (often down), NSO. MY: SSM and SSM e-Info, DOSM. Provincial news often gives SME counts per program. | Buyer counts and named buyer lists only, not demand proof. |
| Ad spend | Meta Ad Library (country ID, PH, VN, TH, MY; browser only), Google Ads Transparency (`?region=ID` loads), TikTok Ad Library (library.tiktok.com/ads) | Count advertisers and how long ads have run. Never log in. |
| Chatter (weakest) | Kaskus, Pantip, Lowyat, Tinhte, Reddit r/indonesia, r/Philippines, r/malaysia (browser only), Facebook groups | Only for buyer wording and hypotheses, never as payment evidence. |

## Buying norms (for wedge and buyer-reach judgments)
- Micro and small businesses pay by bank transfer, QR (QRIS, PromptPay, DuitNow, VietQR) and e-wallets (GoPay, OVO, DANA, GCash, Maya, MoMo). Cards are less common. Read local pricing pages before you guess a price: SME plans are often quoted per package or per year, in local currency.
- Sales run through WhatsApp (ID, MY, PH), Zalo (VN) and LINE (TH), plus resellers, POS and accounting partners, and marketplace seller centres. Cold paid ads are weak for B2B.
- Governments run large free programs for SMEs (free certification quotas, facilitation tenders, government superapps). These programs can make a paid SME tool unnecessary. Search for them in the `regulatory` and `demand` layers.
- Many "software" rivals are half agency, half platform: a dashboard plus a consultant. A buyer who can sign up and use the dashboard makes them `direct`.
- Compliance deadlines are often deferred. Verify the current date of any mandate before you use it as a "why now". Example: Indonesia moved the halal deadline for micro and small food producers from October 2026 to October 2028, and halal certificates no longer expire. A "renewal tracker" idea built on the old rules has no trigger.
- For compliance ideas, the mandatory government system is usually the first `platform_native` check. Read its official user manual and third-party how-to guides (for example halohalal.id for SIHALAL) to see what it already automates.
- Small compliance tools in this region often show only a few hundred users or a few downloads. Open the store listing and record the real install bucket; do not treat a landing page as adoption.
- Data rules: Indonesia PDP Law, Malaysia PDPA, Philippines Data Privacy Act, Thailand PDPA, Vietnam PDPD. Government buyers need local vendor registration.
