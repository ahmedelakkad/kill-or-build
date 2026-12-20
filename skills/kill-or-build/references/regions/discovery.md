# Region discovery (for a region with no pack)

Goal: in about 10 minutes, build a draft pack so the kill check can search like a local. Save it to `<workspace>/regions/<code>.md` from `_template.md`, with `status: draft`. Log discovery queries in `searches.csv` with `layer=discovery`. They show the effort but never count toward coverage. Discovery replaces the one-query probe in step 4.

1. **Languages.** Find which languages B2B buyers in this region actually search in, including romanised scripts (`<lang>-latn`, for example Roman Urdu `ur-latn`) if sellers use them. Include English only if local software sites and job ads use it. Done when the `languages:` list is set.
2. **Find a local example for each evidence type in the template**, one or two per row:
   - `<country> government tender portal`, `<country> public procurement`
   - `<country> job board`, `most popular job sites <country>`
   - `<country> freelance platform`, local-language words for freelance
   - `<country> e-commerce platform` (local Shopify equivalents) and their app stores
   - `<country> startup funding news`, `<country> tech news`
   - `<country> software review site`
   - `<country> business registry`, `<country> statistics office`
   - `biggest tech conference <country>`
   - Local super-apps, payment providers and accounting software, for the platform check.
3. **Prove each source works.** Open each URL once and look at where it landed and what came back, not only the status code:
   `curl -sL -o page.html -w "%{http_code} %{url_effective} %{size_download}\n" -A "Mozilla/5.0" --max-time 15 <url>`
   Keep a source only if it returns 200, stays on the right site, and the page has real content. A 200 can still fail: a geo-redirect to another country's site, a redirect to a login or account-verification page, or a tiny JavaScript shell with no listings. For a keyword URL, check that the keyword appears in `page.html`. Mark 403, captcha, login walls and JavaScript-only pages as `browser only`, or drop them. A keyword URL that returns unrelated recent items instead of an empty result is not a working search; note that too. Government sites often block or time out from outside the country, so retry once and say so. Done when every kept row has a URL that loaded real content.
4. **Access notes:** write what you found in the pack's `## Access notes (tested <date> with a plain HTTP fetch)` section: what loads, what is browser only and why, what was dropped, and which keyword URLs work or don't.
5. **Buying norms:** record how SMB and enterprise buyers pay (card, invoice, bank transfer, mobile wallet), the dominant sales channel, and data or sector regulation. Use 1-3 sources.
6. **Save and use.** A draft pack works for verdicts, but the leaderboard notes it as unverified. Change to `status: verified` only after a full kill check has run with it and its sources returned results.

Never copy a pack from another region and rename it. Local sources are the whole point.
