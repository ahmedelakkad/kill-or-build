---
region: latam
name: Latin America (Brazil, Mexico, Argentina, Colombia, Chile, Peru)
countries: [BR, MX, AR, CO, CL, PE]
languages: [pt, es, en]
currency: BRL, MXN, ARS, COP, CLP, PEN, USD
status: verified
---

# Latin America pack

## Languages and search words
- Run every `R` layer in Portuguese (Brazil) and Spanish (the rest). Add English only for global vendors that sell into the region with English pages.
- For a single country, set `languages:` in the idea's frontmatter: `[pt, en]` for Brazil, `[es, en]` for a Spanish-speaking country. Say why under `## Notes`.
- Always add the country to Spanish queries (`México`, `Colombia`, `Argentina`, `Chile`, `Perú`). Without it, results mix in Spain and other countries.
- Watch the voice of a Spanish page. Argentine and Uruguayan vendors write `manejá`, `cargá`, `mandás` and show +54 or +598 phone numbers. They do not target a Mexican or Colombian buyer unless they say so.
- **pt (Brazil):** `sistema`, `software`, `programa`, `plataforma`, `aplicativo`/`app`. ERP: `sistema de gestão`. Best-of: `melhor sistema de <job>`, `sistema para <buyer>`. Alternative: `alternativa ao <rival>`, `<rival> preço`/`planos`. Workaround: `planilha de <job>`, `planilha <job> excel grátis`, `consultoria <job>`.
- **es (Spanish LatAm):** `sistema`, `software`, `programa`, `plataforma`, `aplicación`/`app`. POS: `punto de venta`. Best-of: `mejor software de <job> México`, `sistema para <buyer>`. Alternative: `alternativa a <rival>`, `<rival> vs <rival>`, `<rival> precios`. Complaints: `<rival> opiniones quejas`. Workaround: `plantilla excel <job> gratis`, `cómo hacer <job> libreta WhatsApp`.
- Buyer words differ by country. Hardware store: `ferretería` everywhere, `tlapalería` in central Mexico, `corralón` in Argentina, `loja de material de construção` in Brazil. Corner shop: `tiendita`/`abarrotes` (MX), `bodega` (PE), `almacén`/`kiosco` (AR), `mercadinho` (BR). Stock clerk: `almacenista` (MX, CO), `bodeguero` (CL), `estoquista` (BR), `repositor` (AR).
- WhatsApp is the main B2B channel in every country here. Search `<job> por WhatsApp` / `<job> pelo WhatsApp` as its own query. Many rivals sell the WhatsApp angle as a feature.
- Keyword collisions seen: `SICAR` is both a Mexican POS and Brazil's rural land register. Add `punto de venta` or `sicar.mx`.

## Local platforms to check for native features (layer `platform`)
| Area | Platforms |
|---|---|
| Messaging | WhatsApp Business app and Platform. Default B2B channel in all six countries. Catalogs and carts exist, stock and supplier tools do not. |
| Commerce | Mercado Libre / Mercado Livre, Nuvemshop / Tiendanube, VTEX, Shopify, Amazon MX/BR, Rappi (MX, CO) |
| Payments | Pix (BR), Mercado Pago (its POS app has basic stock), PagBank, Stone, Clip (MX), CoDi (MX), Nequi, Bold and Wompi (CO), Yape (PE) |
| Small-shop POS (MX) | eleventa, SICAR, MyBusiness POS, Pulpos, Kladi, Contpaqi Comercial. eleventa already builds supplier purchase orders from low stock. |
| Accounting / ERP | BR: Bling, Omie, Conta Azul, Tiny (Olist), TOTVS. MX: Contpaqi, Aspel (now Siigo), Bind ERP, Alegra. CO: Siigo, Alegra. CL: Bsale, Defontana, Nubox. |
| Supplier and distributor apps | For trade retail, check the main brands' and distributors' own ordering apps. Example: Truper's 95/24 México Clientes and TruPedido apps, and distributor portals such as Dinamovil, already let hardware stores send orders. |
| E-invoicing (every sale passes through it) | NF-e / NFS-e (BR), CFDI 4.0 via a PAC (MX), ARCA ex AFIP factura electrónica (AR), DIAN factura electrónica (CO), SII DTE (CL), SUNAT CPE (PE) |
| HR | Gupy (BR) |

## Access notes (tested 2026-12-20 with a plain HTTP fetch)
- These load (200): Compras.gov.br, the PNCP info pages on gov.br, COMPR.AR, Colombia Compra búsqueda pública, the SECOP II open-data API on datos.gov.co, Mercado Público and the ChileCompra API, the OECE page on gob.pe, Receita Federal, the CNPJ lookup, ARCA/AFIP factura electrónica, the DIAN proveedores tecnológicos page and its xlsx list, SII, SUNAT, Vagas.com.br, Gupy, elempleo, Chiletrabajos, LinkedIn Jobs guest search (MX and AR), 99Freelas, GetNinjas, the Nuvemshop and Tiendanube app stores, VTEX apps, Odoo apps, Omie integrations, Alegra, Contpaqi, Bind, eleventa, Pulpos, Kladi, MyBusiness POS, Bsale, the iTunes Search API, Google Play search and listing pages, LAVCA, LatamList, Startupi, Distrito, Contxto article pages, Mexico Business News, Entorno, FundingData, Bloomberg Línea, Expansión, El Economista, El Financiero, Forbes México, iProUP, La República, B2B Stack, appvizer BR, INEGI DENUE, DataMéxico, DANE, INDEC, Expo Nacional Ferretera, FEICON, Web Summit Rio and Google Ads Transparency.
- These block plain fetches (403): Catho, InfoJobs BR, Indeed BR and MX, OCC Mundial, Computrabajo (all countries), Bumeran AR, ZonaJobs, Workana, Reclame Aqui, Capterra BR/MX/AR/CO, GetApp MX, Trustpilot, SECOP II community portal, SUNAT CPE, OECE open contracting, Siigo/Aspel, SICAR, Stone, Rappi, IBGE, Reddit and Meta Ad Library. Use `site:` searches or a browser. A page-extraction tool did load Capterra MX and Trustpilot product pages that curl could not.
- Mercado Libre and Mercado Livre (all domains, including `listado.` search pages) return 200 but redirect to an account-verification wall. Browser only.
- Bumeran MX, Bumeran PE, Laborum and Compras MX return 200 but only a JavaScript shell with no results. Browser only.
- SAT (sat.gob.mx) timed out, including the CFDI PAC list. The NF-e portal, Peru's SEACE and pncp.gov.br failed TLS checks. Browser only, or use `site:` searches.
- Not a working keyword search: `?q=` on the Nuvemshop and Tiendanube app stores (ignored, browse categories instead), Freelancer.mx `?keyword=` (unrelated jobs), Contxto search (redirects to a login page). Bloomberg Línea's old `/startups/` and some 2022 article URLs return 404 or redirect.
- Dropped: CompraNet (retired, DNS fails), apps.mercadolibre.com, apps.nuvemshop.com.br, the Conta Azul marketplace and pagseguro.uol.com.br (DNS fails), Bling's integrations page (404), the old SAT CFDI 3.3 PAC page (loads with no list), Colombia 4.0 (DNS fails). descubre.vc rate-limited the fetch (429). RUES returned an empty page.

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders | BR: PNCP (pncp.gov.br, browser) and Compras.gov.br. MX: Compras MX (comprasmx.buengobierno.gob.mx, browser, replaced CompraNet). AR: COMPR.AR (comprar.gob.ar). CO: SECOP II via open data (datos.gov.co dataset p6dx-8zbt). CL: Mercado Público (mercadopublico.cl, plus the ChileCompra API). PE: SEACE via OECE (browser). | CO works without a browser: `https://www.datos.gov.co/resource/p6dx-8zbt.json?$q=<term>&$limit=20`. Others: `site:pncp.gov.br <term>`, `site:comprasmx.buengobierno.gob.mx <term>`. Record buyer, value, date. Small-shop B2B ideas rarely show up in tenders. |
| Mandates / approved providers | BR: NF-e portal and Receita Federal (SPED). MX: SAT list of authorised CFDI certification providers (PACs, browser). AR: ARCA (ex AFIP) factura electrónica (afip.gob.ar/fe). CO: DIAN proveedores tecnológicos (micrositios.dian.gov.co, plus a dated xlsx on dian.gov.co). CL: SII DTE. PE: SUNAT CPE (OSE and PSE lists). | Read the official list and count providers. That is a ready-made saturation count for invoicing-driven ideas. |
| Job ads (manual work = pain) | BR: Vagas.com.br, Gupy, Catho and InfoJobs (browser). MX: LinkedIn Jobs, OCC Mundial, Computrabajo, Bumeran, Indeed (all browser except LinkedIn). AR: LinkedIn Jobs, Bumeran, ZonaJobs (browser). CO: elempleo, Magneto, Computrabajo (browser). CL: Chiletrabajos, Laborum (browser). | `https://www.vagas.com.br/vagas-de-<task>`, `https://www.elempleo.com/co/ofertas-empleo/?trabajo=<task>`, `https://www.linkedin.com/jobs/search?keywords=<task>&location=Mexico`, `site:linkedin.com/jobs <task> <country>`, `site:computrabajo.com <task>`. Small shops rarely post ads; expect hits from larger firms. |
| Paid freelance requests | 99Freelas (BR, search works), GetNinjas (BR, local services), Workana (largest in LatAm, browser or `site:`), Soy Freelancer | `https://www.99freelas.com.br/projects?q=<term>`, `site:workana.com/job <term>`. Record budgets and number of proposals. |
| App marketplaces | Nuvemshop / Tiendanube app store, VTEX apps, Odoo apps, Omie integrations, Alegra and Contpaqi add-ons, Mercado Libre developer partners | Browse categories, or `site:nuvemshop.com.br/loja-aplicativos-nuvem <term>`, `site:tiendanube.com/tienda-aplicaciones-nube <term>`, `https://apps.odoo.com/apps/modules/browse?search=<term>`. Physical-store buyers rarely use these; use Google Play and review sites instead. |
| App stores | Google Play with `gl=MX&hl=es` or `gl=BR&hl=pt`; iTunes Search API with `country=br`, `mx`, `ar`, `co`, `cl`, `pe` | `site:play.google.com <term> México`, then open the listing: it shows downloads and rating counts, the best independent adoption proof for SMB apps here. `https://itunes.apple.com/search?term=<term>&country=mx&entity=software&limit=50` mostly returns tiny apps with almost no ratings, since small shops run Android. |
| Funding / news | Regional: LAVCA (`?s=` works), LatamList (`?s=` works), Bloomberg Línea, Contxto (article pages). BR: Startupi (`?s=` works), Distrito, StartSe, NeoFeed, Brazil Journal. MX: Mexico Business News, Entorno, Expansión, El Economista, El Financiero, Forbes México. AR: iProUP, Infobae. CO: La República, Colombia Fintech. Round databases: FundingData (market pages by country). | `https://www.lavca.org/?s=<term>`, `https://latamlist.com/?s=<term>`, `https://startupi.com.br/?s=<term>`, `<job> startup levanta ronda México`, `<job> startup capta rodada`. |
| Failure | Bloomberg Línea layoff coverage, startup autopsy sites (for example unicornburn.com, plain fetch 404, use a page-extraction tool), news on market exits | `<category> startup cierra operaciones <country>`, `<rival> despidos`, `<category> B2B Latin America shut down layoffs` |
| Events / exhibitors | Web Summit Rio, FEICON (BR construction and hardware), Expo Nacional Ferretera (MX, Guadalajara, yearly), AMVO (MX e-commerce) | Exhibitor lists show the vendors that sell to a trade but rank poorly in search. |
| Reviews | Reclame Aqui (BR complaints, browser), B2B Stack (BR, search works), Capterra and GetApp local sites (browser), Trustpilot in Spanish (es.trustpilot.com, browser), Google Play reviews, appvizer BR, Portal Software | `site:b2bstack.com.br <category>`, `site:capterra.mx <category>`, `<rival> opiniones quejas`, `<rival> reclamação`. Trustpilot filters like `?stars=1` give quotable complaints. |
| Registries / sizing | BR: Receita Federal CNPJ, dados.gov.br, IBGE (browser). MX: INEGI DENUE (counts by SCIAN activity code, plus an API), DataMéxico. AR: INDEC. CO: RUES (browser), DANE. CL: INE. PE: INEI. | Buyer counts only, never demand proof. Third-party directories built on DENUE publish counts per activity, for example 52,604 ferreterías and tlapalerías. |
| Ad spend | Meta Ad Library (browser) with country BR / MX / AR / CO, Google Ads Transparency Center (region filter) | Count advertisers and how long ads have run. Never log in. |
| Chatter (weakest) | Reddit r/brasil, r/mexico, r/Emprendedores (browser), Foros del Web, trade Facebook and WhatsApp groups (not searchable) | Buyer wording and hypotheses only. |

## Buying norms
- WhatsApp is the main sales, support and ordering channel for small businesses. Mexican POS vendors sell and support over WhatsApp, and some take payment by bank transfer or Mercado Pago with the receipt sent on WhatsApp and no automatic charges (pulsoenlinea.com).
- Mexican small shops still buy one-time POS licences. eleventa, SICAR and MyBusiness POS are sold as one-time payments (tasven.com comparison, SICAR from MXN 4,940). Cloud POS for a ferretería runs about MXN 89-859 a month (pulpos.com blog).
- Cash and short supplier credit dominate small Mexican retail. A study of 5,000+ shops found 43% of sales paid in cash and 8 in 10 supplier purchases paid on 1-7 day terms (mexicobusiness.news, techla.pro).
- Brazilian SMBs pay SaaS by card, Pix or boleto; boleto is common for the first B2B payment (blog.b2bstack.com.br).
- Every sale must produce a tax e-invoice (NF-e, CFDI 4.0, ARCA, DIAN, SII, SUNAT). CFDI 4.0 is the only valid format in Mexico since 2023. Software that touches sales or purchases is expected to work with it and with the accountant (contador).
- Data rules: LGPD (BR), LFPDPPP (MX, reformed in 2025), Ley 25.326 (AR), Ley 1581 (CO). WhatsApp Business Platform needs opt-in and approved templates for business-started messages, priced per message by country.
