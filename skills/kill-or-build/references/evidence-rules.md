# Evidence rules

## What counts
Only things that exist and things people did:
- **Exists:** a live product page, a pricing page, an app store listing, a platform's feature documentation, a funding announcement, a shutdown post.
- **Did:** paid (pricing tiers with named customers, reviews written after buying), hired (job ads for a person doing the job by hand), awarded (tenders, contracts), requested and paid (freelance jobs with budgets), installed (app install or review counts).

## What does not count
- Surveys, "X% of businesses are interested", analyst market-size reports.
- Your own estimates, or another AI's opinion.
- Synthetic personas, simulated customers.
- Compliments, likes, "I would use this".
- Vendor marketing about results. Keep it as `vendor_claim` if it proves the product exists, never as proof that it works.

## `evidence.csv` columns
| Column | Rule |
|---|---|
| `id` | `E1`, `E2`, ... Unique. |
| `kind` | See `kill-check.md`. One of `direct`, `indirect`, `adjacent`, `diy`, `platform_native`, `failure`, `regulatory`, `demand`, `funding`, `edge`, `other`. |
| `company` | The company or product brand. **Use the same spelling every time.** The script counts rivals once per company, so the same vendor on its own site and on two marketplaces is one rival, and ten different apps on one marketplace are ten. |
| `name` | What this row is about (product, feature, page). |
| `url` | The real page. **Never a redirect link** (`google.com/goto`, `google.com/url`, `bing.com/ck`, `t.co`, `lnkd.in`): open it and record where it lands. The script rejects redirect links. Only `edge` rows may use `file:<path>` for a private document in the workspace (order history, a signed partner letter). |
| `region` | The region code this row is evidence for. |
| `same_buyer` | `yes`, `no` or `unclear` (rules below). |
| `stage` | `live` (people can sign up or buy now, and the business shows activity in the last 12 months: new products or stock, posts, reviews, releases), `prelaunch` (waitlist, "coming soon", early-access form only), `dead` (shut down, or still online but quiet for over 12 months: put the last activity date in `claim`), or `unknown`. Prelaunch and dead rivals do not count toward crowding. **`unknown` counts as live**, and the script lists those rivals in its notes. Open the site and set the real stage when you can. |
| `source_type` | `official`, `vendor_claim`, `third_party`, `review`, `news`, `directory`, `job`, `tender`, `marketplace`. |
| `claim` | At most 25 words, quoted or closely paraphrased. Add `(snippet)` if you only saw it in a search result. A `direct` rival seen only in snippets does not count toward crowding until you open its page and log a row without `(snippet)`. One opened page that lists many sellers (a directory, a marketplace brand list, an "N shops that deliver to X" article) counts as opening it for each seller it names: log each seller from that page, without `(snippet)`, with that page's URL. |
| `price` | As shown, local currency: `SAR 149/mo`, `$29/mo`, `free tier`. If the price is on another page, put that URL in a second row. |
| `scale` | Adoption you can see: `136 reviews 5.0`, `Series A $8M 2026`, `300+ customers (trade press)`. Leave empty if none, and never write `0 ratings` (zero, none and n/a are ignored, and so are the lowest app-store buckets: `1+`, `5+`, `10+`, `50+` downloads or installs). **Crowding (`saturated`) needs at least one rival with adoption from an independent source.** The script ignores `scale` on `vendor_claim` rows, because a vendor's own customer count proves nothing. If the only proof is the vendor's site, add a second row for that company with the independent source (store listing, review site, funding news) and put the number there. The script reads `scale` from any `direct` row of the same company. |
| `checked_on` | The date you checked, ISO format, in the workspace timezone (`config.json` `timezone`). |
| `query_id` | The `searches.csv` id that found it, if any. |

### `same_buyer`
- `yes`: sells this job to the idea's buyer **in the idea's regions**. A global tool counts as `yes` if it visibly targets that region (local language UI, local pricing or currency, local integrations, local customers named), if the idea's region is `global`, or if its own pages show buyers in the region can sign up, pay and use it today and nothing in it only works elsewhere.
- `unclear`: you looked and can't tell. Write why in `claim`: `countries not stated` (its pages don't say where it's sold), or `region gap: <what>` when buyers here can sign up but part of the job only works elsewhere (another country's regulator reports, a payment method or language they can't use). A region gap is a wedge candidate: log it.
- `no`: different buyer, or buyers in the region can't sign up, pay or receive it.
- Same job and same buyer through a different channel (voice call vs WhatsApp) is still `direct` + `yes`. The buyer is paying for the job, not the channel. So a classification rule that makes a channel part of the job ("direct only if sold through clinics") is not allowed.
- Before leaving a global tool `unclear`, open its supported-countries, terms, pricing or shipping page. When `unclear` rivals could push a SURVIVES over the threshold, the script refuses to finish until each one says `countries not stated` or `region gap:` in a claim, or is settled as `yes` or `no`.

### Classifying rivals
- Classify the whole company, not the page you landed on: a training page from a firm whose shop sells the kits is still that firm's shop.
- Apply the classification rule the same way to every rival, and say why in `claim` when two similar rivals land on different sides ("founded by a therapist" vs "approved by therapists").
- A failed fetch is never a reason to downgrade a rival. Keep the snippet row, or retry.
- Re-check stock and activity before citing a rival as out of stock, dead or the main threat. Listings change within weeks.

### Who is speaking
- A press release (on a newswire or reposted by a news site), a vendor-written overview on a review site, reviews the vendor invited (all 5 stars), and a "best alternatives" round-up written by a rival are all `vendor_claim`, wherever they're hosted.
- `scale` must be on the page in `url`. A number copied from a third page, or an older count, goes on a row with that page's URL. Use the number shown on the day you checked.
- `stage=live` needs public signup or purchase. Beta, invite-only or waitlist is `prelaunch`.

## Searches: `searches.csv` columns
| Column | Rule |
|---|---|
| `id` | `S1`, `S2`, ... |
| `region` | A query belongs to `global` if it names no country and is in the global pack's language. If it names a country or uses a local language, it belongs to that region. |
| `language` | The pack's language code. Romanised scripts use `<lang>-latn` (Roman Urdu `ur-latn`, Arabizi `ar-latn`, Hinglish `hi-latn`). |
| `layer` | One of the layers in `kill-check.md`, or `discovery` for region-discovery queries. The script rejects anything else. |
| `tool` | `search` for a web search, `fetch` for opening one page. Only `search` rows count toward coverage. Log fetches so failures are visible. |
| `status` | `ok`: results came back. `empty_verified`: the search worked and nothing relevant came back. Judge relevance yourself: a page of results that are all about something else (a keyword collision) is `empty_verified`, not `ok`. `failed`: tool error, timeout, 5xx. `blocked`: 403, captcha or login wall. |
| `results_kept` | How many evidence rows came from this query. |

- A failed or blocked search counts as nothing. It is never "no competitors".
- If a page fetch fails but the search snippet shows the fact, you may keep the row with `(snippet)` in the claim.
- A search that fell back to a different backend but returned results is `ok`.
- Skipping a source that does not fit the buyer (consumer app stores for a B2B plugin) is fine. You don't need to log it.

### Founder edge rows
An `edge` row proves the founder's own advantage, so it can't be a vendor's claim about itself in the usual sense: it's the founder's claim about themself. Keep it honest:
- Prefer something a stranger could check: a live trade page with real customers, public reviews, an audience count on a platform, a signed partner page.
- A private file (`file:`) is allowed, but the `claim` must say what it shows with a number: "120 quote requests from this buyer type in the last 6 months".
- An edge row is not adoption for any rival, and it never confirms or clears a flag.

## Labels in reports
Prefix any number that is not straight from a source with `[Estimate]` and the arithmetic, or with `[Assumption]`. An unlabelled number is treated as a fact, so it must have a source. Write `Not found` when you searched and found nothing. Never fill a gap from memory.

Before using a regional figure (market share, store counts), check which countries it adds up. Don't combine shares from different sources.

In fast-moving categories (AI features, platform rollouts), re-open the deciding platform pages on the day you report. A rollout a week earlier can change a flag.

A duplicate source is not corroboration. Two articles quoting the same press release count once.
