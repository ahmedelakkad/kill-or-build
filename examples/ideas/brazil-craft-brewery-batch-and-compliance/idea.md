---
title: "Batch tracking and MAPA/tax compliance paperwork for small craft breweries in Brazil"
slug: brazil-craft-brewery-batch-and-compliance
regions: [latam]
languages: [pt, en]
buyer: Owner/brewmaster of a small Brazilian craft brewery (cervejaria artesanal, own plant, ~1-50 employees)
status: crowded
created: 2026-12-20
pivot_of:
---

# Batch tracking and MAPA/tax compliance paperwork for small craft breweries in Brazil

## Idea as stated
"kill-or-build, just run it: batch tracking and production records for small craft breweries in Brazil, in Portuguese, that also produces the paperwork Brazilian tax and MAPA rules require"

## One sentence
For owners/brewmasters of small Brazilian craft breweries who struggle to keep batch/production records and the MAPA and tax paperwork that depends on them, this helps them stay compliant with less admin by recording every batch in a Portuguese app that generates the required MAPA/fiscal records, unlike spreadsheets, paper logbooks or a general ERP plus an accountant.

## Assumptions
- User said "just run it", so no intake questions were asked; the items below are best guesses.
- Buyer: owner or head brewer of a small independent craft brewery in Brazil (cervejaria artesanal with its own plant, roughly 1-50 staff, registered with MAPA). Possibly also contract/gypsy brewers, but the core buyer runs a plant.
- Job: record batches (recipe, ingredients/lots, brew, fermentation, packaging, inventory) and produce the paperwork Brazilian rules require (MAPA establishment/product registration records, production/lot records and traceability; tax side: production/stock records feeding NF-e, SPED/Bloco K, IPI/ICMS/ST, SICOBE-type controls where applicable).
- Regions: Brazil only (region code `latam`, no shipped pack; draft pack in workspace regions/latam.md).
- Core: the product is batch/production tracking (brewery production management). The compliance paperwork is the differentiating add-on, not a separate product.
- Classification rule: a rival is `direct` if it sells brewery production/batch management software to Brazilian craft breweries (Portuguese, Brazil-targeted). It does not need to generate every MAPA/tax document to be direct, because the buyer pays for the production-records job; vendors that also claim MAPA/fiscal outputs are noted in the claim. Generic ERPs without a brewery module are `adjacent`; global brewery software without Brazil targeting is `direct` with same_buyer=unclear.
- Founder's angle: none given.
- Checking: batch/production record-keeping plus MAPA and tax paperwork for small craft breweries in Brazil (global + latam, pt/en).

## Founder resources
<!-- What the person or company running this check actually has for THIS idea: skills, team, time, budget, customers,
     supply, audience, partners, licences. Write only what the user told you, and say where (chat or config.json `founder`).
     Never infer it from the idea, a company name, a website or memory. If you don't know, ask during intake.
     If the user declines, said "just run it", or nobody can be asked, write exactly: Unknown (not provided) -->
Unknown (not provided)

## Notes
- Region code `latam` has no shipped pack. Drafted `regions/latam.md` (status: draft) via discovery, but this idea only targets Brazil, so `languages: [pt, en]` is set here to override the pack's Spanish requirement. Spanish-language markets are out of scope for this idea. English is kept because several global brewery-software vendors sell into Brazil with English sites.
- Breww and Foambyte were set same_buyer=yes only because they have a pt-BR UI (evidence-rules.md). Neither shows Brazilian fiscal support. Dropping them still leaves 10 Brazil-native direct rivals, so the verdict doesn't change.
- INEXSIS and DIV KEG have stage=unknown because they're demo-only with no customers shown. Excluding them changes nothing either.
- Wedges tried (IS small-producer paperwork, cigano brewers, Decreto 12.709 autocontrole, free/nano tier) are listed in check.json `why_unserved`.
- Pains (2026-12-30): no public complaints were found about the Brazilian brewery ERPs. E-Get, the maker of BeerSales, has no Reclame Aqui complaints (E52), and the Reclame Aqui searches for BierHeld and ArBrain were blocked (S130, S131). The complaints found are about US tools: Ekos users keep brewing data in Excel (E43, E44, E48), phone apps break (E41, E42, E47, E49), and small breweries cannot trace lots that distributors now ask for (E58).
- Angles: the one Brazilian demand row is a new brand looking for a licensed plant with a small minimum run (E54). That points to the cigano side of the market. Two angles were checked as their own ideas: contract-production records for host plants (SURVIVES, 2 direct rivals) and a brand-to-plant marketplace (SURVIVES, 0 direct rivals, but tarpit and precedent-failure warnings). kob.py lists the marketplace as best_angle because it has fewer rivals. The host-plant records angle is the safer next test, because the marketplace model already failed once at BrewBroker.

## Adjacent opportunities
<!-- Bigger or different ideas noticed during research. They do not change this idea's verdict. -->
- A tool for responsáveis técnicos / MAPA consultancies (E25, E26) who keep autocontrole records for many small beverage plants at once (multi-client). This is a different buyer and was not checked.
- Kombucha/mead/cider producers under MAPA (braumo.com/brasil was seen for kombucha, S54). Not checked.
