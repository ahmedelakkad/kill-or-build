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
3. **Prove each source works.** Open each URL once, for example:
   `curl -sL -o /dev/null -w "%{http_code}\n" -A "Mozilla/5.0" --max-time 15 <url>`
   Keep sources that return 200. Mark 403, captcha or login walls as `browser only`, or drop them. A keyword URL that returns unrelated recent items instead of an empty result is not a working search; note that too. Done when every kept row has a URL that loaded.
4. **Buying norms:** record how SMB and enterprise buyers pay (card, invoice, bank transfer, mobile wallet), the dominant sales channel, and data or sector regulation. Use 1-3 sources.
5. **Save and use.** A draft pack works for verdicts, but the leaderboard notes it as unverified. Change to `status: verified` only after a full kill check has run with it and its sources returned results.

Never copy a pack from another region and rename it. Local sources are the whole point.
