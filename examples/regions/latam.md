---
region: latam
name: Latin America (Brazil-first draft)
countries: [BR, MX, AR, CO, CL, PE]
languages: [pt, es, en]
currency: BRL, MXN, ARS, COP, CLP, PEN, USD
status: draft
---

# Latin America pack (draft, Brazil-first)

Drafted 2026-12-20 by region discovery for a Brazil-only idea. Brazilian sources were found and load-tested;
Spanish-speaking countries have only a thin set (Mexico tenders, Computrabajo). Before using this pack for a
Spanish-language idea, run discovery again for that country. A Brazil-only idea should set
`languages: [pt, en]` in its idea.md.

## Languages and search words
- **pt (Brazil):** software = `software`, `sistema`, `programa`, `plataforma`, `aplicativo`/`app`; ERP = `sistema de gestão`/`ERP`.
  Phrasing: `melhor sistema de <job>`, `sistema para <buyer>` (e.g. `sistema para cervejaria`), `<rival> alternativa`, `<rival> preço`/`planos`,
  `planilha de <job>` / `planilha <job> excel grátis` (workaround), `consultoria <job>` (agency workaround).
- **es (Spanish LatAm):** `software`, `sistema`, `programa`, `plataforma`, `aplicación`; `mejor software de <job>`, `<rival> alternativa`,
  `<rival> precios`, `plantilla excel <job>`.
- **en:** only for global vendors that sell into the region with English sites; local SMB buyers search in pt/es.

## Local platforms to check for native features
- Brazil ERP / accounting (SMB systems of record): Bling, Omie, Conta Azul, Tiny (Olist), TOTVS (Protheus/Winthor), Sankhya, Senior.
- Brazil commerce: Nuvemshop (Tiendanube), Mercado Livre / Mercado Pago, VTEX, Shopee BR, iFood (food/drink delivery).
- Payments: Pix (Banco Central), Stone, PagSeguro (PagBank), Cielo, Asaas.
- Messaging: WhatsApp (dominant B2B channel in Brazil).
- Government systems that are themselves "platforms": SEFAZ NF-e, SPED (EFD ICMS/IPI incl. Bloco K), MAPA SIPEAGRO (establishment/product registration).

## Access notes (tested 2026-12-20 with plain curl, Mozilla UA)
- Load (200): compras.gov.br, gov.br/pncp, vagas.com.br, 99freelas.com.br, nuvemshop.com.br app store, bloomberglinea.com.br/startups,
  b2bstack.com.br, brasilbrau.com, abracerva.com.br, iTunes Search API (country=br), Google Play (gl=BR&hl=pt), startse.com,
  distrito.me, mercadolivre.com.br, linkedin.com/jobs, comprasmx.buengobierno.gob.mx, computrabajo.com, gov.br/agricultura.
- Blocked (403, browser only / use `site:` searches): br.indeed.com, workana.com, capterra.com.br, reclameaqui.com.br.

## Sources by evidence type
| Evidence type | Sources | How to query |
|---|---|---|
| Tenders | BR: Portal Nacional de Contratações Públicas (gov.br/pncp), Compras.gov.br. MX: Compras MX (replaced CompraNet) | `site:pncp.gov.br <job>`; search Compras MX for objeto keywords |
| Mandates / approved providers | BR: SEFAZ / Receita Federal (NF-e, SPED, Bloco K), MAPA (gov.br/agricultura, SIPEAGRO) for food/beverage | `<job> obrigatório MAPA`, `<job> exigência Receita Federal` |
| Job ads | BR: LinkedIn Jobs, Indeed BR (site: only), Vagas.com.br, Catho, Gupy, InfoJobs. Spanish LatAm: Computrabajo | `site:vagas.com.br <task>`, `vaga <task> cervejaria` |
| Paid freelance requests | 99Freelas (largest BR-only), Workana (largest LatAm, 403 to curl), GetNinjas | `site:99freelas.com.br <job>` |
| App marketplaces | Nuvemshop app store (700+ apps), Bling/Omie/Conta Azul integration lists, VTEX app store | `site:nuvemshop.com.br/loja-aplicativos-nuvem <job>` |
| App stores | iTunes Search API `country=br`; Google Play `gl=BR&hl=pt` | `https://itunes.apple.com/search?term=<term>&country=br&entity=software` |
| Funding / news | Bloomberg Línea (rodadas da semana), StartSe, Distrito, Brazil Journal, Exame | `<job> startup capta`, `<job> rodada investimento` |
| Events / exhibitors | Web Summit Rio, Futurecom, Campus Party; vertical fairs (e.g. Brasil Brau for brewing, 95 exhibitors 2026) | exhibitor lists |
| Reviews | B2B Stack (largest BR B2B review site), Capterra Brasil (403), Portal Software, Reclame Aqui (403; complaints) | `site:b2bstack.com.br <category>` |
| Registries / sizing | IBGE, Receita Federal CNPJ data, MAPA sector yearbooks (e.g. Anuário da Cerveja) | buyer counts only |
| Ad spend | Meta Ad Library, Google Ads Transparency Center | never log in |
| Chatter (weakest) | Reddit r/brasil, sector associations (e.g. Abracerva), WhatsApp/Facebook groups (not searchable) | buyer wording only |

## Buying norms
- Brazilian SMBs pay SaaS by recurring credit card, Pix (incl. Pix Automático) or boleto; boleto common for the first B2B payment
  (sources: blog.b2bstack.com.br/pagamento-de-saas-no-brasil-pix-boleto-cartao/, brazildoor.com/pt/blog/como-vender-saas-no-brasil/).
- Software must issue/handle Brazilian fiscal documents (NF-e/NFS-e) and integrate with the accountant (contador); WhatsApp is the main sales/support channel.
- Data regulation: LGPD. Sector rules (MAPA for food/beverage, ANVISA for health) can force demand for compliance software.
