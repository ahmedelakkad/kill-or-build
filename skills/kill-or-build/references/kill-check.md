# Kill check: query matrix and flag definitions

## Query layers
The script checks that each required layer ran at least once per region:
- **global** needs `competitor`, `alternative`, `platform`, `failure`.
- **every other region** needs `competitor`, `alternative`, `workaround`, `marketplace`, `funding`, `regulatory`.

On top of that, every region/language cell needs `min_queries_per_language` successful searches (default 3). Use the pack's own words for product types: in Arabic, for example, برنامج / نظام / منصة / تطبيق.

| Layer (`searches.csv` layer) | Query patterns (adapt to the buyer's words, 2-6 words each) |
|---|---|
| `competitor` | `<job> software`, `<job> app`, `<job> tool for <buyer>`, `best <job> software <country>`, `AI <job> <buyer>` |
| `alternative` | `<top competitor> alternative`, `<top competitor> vs`, `<top competitor> pricing` |
| `workaround` | `<job> excel template`, `<job> manually`, `how do <buyer> <job>`, `<job> freelancer`, `<job> agency` |
| `platform` | `<platform> <job> feature` for each platform in `global.md` and the pack's local platforms that the buyer uses. **Always include the buyer's vertical system of record** (practice-management, PMS, POS, ERP or booking system for that trade), even though no pack lists them. A region's platform queries are worth running and logging even though only global requires the layer. |
| `marketplace` | the pack's app marketplaces and app stores, searched by job keyword. If none fit the buyer (common for health, legal or industrial buyers), use review directories (G2, Capterra and local equivalents) and the vertical system's partner or integration list. An API lookup against a store counts as `tool=search`. |
| `funding` | `<job> startup raises`, `<job> startup funding <year>`, plus the pack's funding and news sources |
| `failure` | `<job> startup shut down`, `<idea> startup failed`, `why <category> startups fail` |
| `regulatory` | `<job> license required <country>`, `<job> regulation <country>`, data-residency or sector rules |
| `demand` | the pack's tender, job-ad and paid-freelance sources (optional, feeds wedges and dissent) |
| `pain` | crowded ideas only: what customers still complain about with the rivals. `<rival> reviews`, `<rival> complaints`, `<rival> problems`, `<rival> site:reddit.com`, `<job> frustrating`, `switched from <rival>`, app store reviews, in each language. `pain_searches_per_language` per region/language cell (default 2). See "Pains" below |
| `discovery` | region discovery only; never counts toward coverage |

Before you declare a gap, rephrase at least 3 times (synonym, buyer's words, workaround words). A competitor known by a brand name is often invisible to category searches, so follow "alternative" and "vs" pages from each competitor you find.

Watch for keyword collisions (for example GEO the marketing term vs GeoAI the mapping field). Add a disambiguating word instead of logging noise as evidence.

### Early exit
If the first competitor queries already show at least 2× `saturation_threshold` live, same-buyer rivals with adoption evidence, you may stop adding competitor queries. Still finish every required layer once (platform, failure, regulatory and so on) and the minimum per language. Those layers can reveal a wedge, an edge or a real kill flag. Crowding alone gives UNKNOWN until coverage is complete, then CROWDED. The script returns KILL as soon as a real kill flag is confirmed, even with coverage missing, and says so in its notes. Treat that note as a to-do, not as permission to stop.

## `evidence.csv` kinds
| kind | Use for |
|---|---|
| `direct` | Sells the same job to the same buyer. Set `same_buyer` per `evidence-rules.md`. A half-agency, half-software vendor counts as `direct` if the buyer can sign up and pay for the software. |
| `indirect` | People doing the job by hand: agencies, freelancers, BPO. |
| `adjacent` | Serves the same buyer with a different job and could add this one. |
| `diy` | ChatGPT, a spreadsheet, a template, a group chat, an in-house employee. |
| `platform_native` | A feature inside a platform the buyer already uses. `source_type=official` if the URL is the platform's own page. |
| `failure` | A startup that tried this and shut down or pivoted. |
| `regulatory` | A law, licence or mandate that blocks or forces demand. |
| `demand` | Behavioural demand: tenders, job ads for the manual role, paid freelance requests, complaints after paying. |
| `funding` | A funding round, acquisition or valuation. |
| `edge` | Proof of the **founder's own** advantage: existing customers or orders, a supply or cost advantage, an audience, a signed distribution partner. The URL can be public or `file:<path>` for a private document in the workspace. Cite it in `check.json` `edge`. |
| `other` | Anything else worth keeping. Also use it for official proof that a platform does **not** ship the feature (logging that as `platform_native` would show a false partial overlap). |

## Flags
Set every flag to `confirmed`, `not_found` or `unknown`. Confirmed flags must cite evidence ids (`E…`), or `IDEA` where noted. `not_found` may cite ids or be left empty; add a one-line `note`.

### Hard flags
Any confirmed kill flag (`platform_native`, `dominant_incumbent`, `done_for_you_labour`, `regulatory_blocker`) gives KILL. `saturated` is computed and gives CROWDED, never KILL on its own.

| Flag | Confirm when |
|---|---|
| `platform_native` | A platform the target buyer already uses ships this job as a feature, free or bundled in the plan most of these buyers are on, and it is generally available. Needs one official row with `kind=platform_native` and `same_buyer=yes`. "Most of these buyers" means the platform covers a clear majority of the buyer group. In a split vertical market (the top system holds well under half), a feature in one system is a partial case, not a kill. See partial cases below. |
| `saturated` | **Computed by the script. Leave it as it is.** Confirmed when there are at least `saturation_threshold` live, same-buyer direct rivals (one per company) and at least `min_traction_rivals` of them show adoption in `scale` from a source other than the vendor itself. It means the market is crowded and gives CROWDED (or PIVOT with a wedge), not KILL. Lots of rivals with no independent adoption evidence is a research to-do (find reviews, ratings or funding news), and UNKNOWN only if that proof isn't public. When `same_buyer=unclear` rivals could push the count over the threshold, the script adds a "close call" note: settle them before trusting the verdict. |
| `dominant_incumbent` | One player owns the job for this buyer: a clear leader with large visible adoption (10k+ customers, top of the local marketplace by reviews, most-cited by the buyer). Needs 2 sources on different domains. Funding alone, with no adoption among this buyer, is `not_found` with a note. Many rivals with none clearly ahead is `not_found`: that market is fragmented, which is CROWDED, not owned. |
| `done_for_you_labour` | The value is delivered by the founder's own hours per client, not by software, so revenue scales with headcount. Cite `IDEA` if the idea text itself shows it. |
| `regulatory_blocker` | A licence, ban or certification the founder cannot realistically obtain stands in the way. If founder resources are Unknown, confirm it only for an outright ban or a licence no newcomer can get; anything that depends on who the founder is stays `unknown`. |

#### Partial platform coverage
- Check both sides of the job. A feature the merchant can switch on counts only if the idea's buyers (and, for two-sided jobs, their customers) in the idea's regions can use it today. A channel limited to other countries ("you must sell to customers in the United States") is `unknown` or `not_found` for this region, whatever the merchant side says.
- Read the feature's verbs. "Sets up the cart, the shopper pays on your site" is not checkout; "on by default for new installs" is not on for existing users.
- "A clear majority" comes from one market-share source that covers the idea's own countries. Check what a regional figure adds up: a "Middle East" total that includes countries outside the pack is the wrong population. Adding several platforms together to reach a majority only works if each one ships the whole job, generally available and free or bundled; otherwise it's a partial case.
- Ships only part of the job, only for one channel, or only in a top tier most buyers aren't on: `not_found`, explain in `note`, keep the row as `platform_native` evidence. The leaderboard shows it as a partial overlap.
- Sold as a paid add-on: `not_found` with a note, but treat the platform as a `direct` rival too (`company` = the platform).
- Ships in a smaller platform the buyer could switch to, but not in the buyer's current platform: `not_found`; record that platform as `direct`. Set `same_buyer` by the normal rules in `evidence-rules.md` (a platform that clearly targets this buyer in this region is `yes`).
- Missing the idea's key angle (language, region) or still beta: `unknown` until you find the platform's own docs on it.
- Available only in "select countries" or to "select businesses", and the official pages don't name the idea's regions: `unknown`, with a note quoting the restriction. Search once for a regional launch announcement before you settle on it.
- A platform that is also the category leader may confirm both `platform_native` and `dominant_incumbent`. Cite the feature page for the first and adoption sources for the second.

### Soft flags (warnings, shown on the leaderboard)
Soft flags never kill, so they need no minimum number of sources. Still cite at least one id (or `IDEA`) for each confirmed soft flag. Leaving a soft flag `unknown` is fine and never changes the verdict. `unreachable_buyer` **must** stay `unknown` when founder resources are Unknown: the script rejects any other status.

| Flag | Confirm when |
|---|---|
| `tarpit` | The idea matches the tarpit list below and has no evidenced "why now". Cite `IDEA` plus one or two rival rows that show the pattern. |
| `precedent_failure` | Startups tried this and died or pivoted away for a reason that still applies. A seller explaining why it avoided the model, or one unhappy buyer, is evidence of kind `other`, not a failure. |
| `platform_dependency` | The whole product depends on one platform's API or policy (WhatsApp, Instagram, an app store) and there is no fallback. |
| `ai_commodity` | A **general** AI assistant (ChatGPT, Claude, Gemini, Copilot) does the job well enough with a prompt, and the product adds no data, workflow or distribution advantage. AI inside a tool the buyer already uses (Canva, HubSpot) belongs under `platform_native`. |
| `unreachable_buyer` | You can't name a channel the founder has that reaches 50 of these buyers without paid ads. Use only `## Founder resources`. Confirm it only when the user was asked about their reach to this buyer and named none; "not stated" is not "doesn't have". |

### Tarpit list (match before anything else)
- A generic AI wrapper for a vertical ("ChatGPT for X") with no proprietary data or workflow.
- Social-media post/caption generators, generic AI writing assistants, AI logo makers.
- To-do apps, habit trackers, note-taking apps, personal finance trackers.
- "Uber for X" two-sided marketplaces with no supply advantage.
- Restaurant/event discovery apps; "LinkedIn for X" social networks.
- A cheaper, nicer-looking version of a well-funded incumbent with no new mechanism.
- A feature that funded vertical incumbents already sell (often inside the buyer's main system), rebuilt as a standalone product with no new mechanism.
- A vertical CRM or inbox that is a landing-page variant of a horizontal tool, with no new mechanism.

Weak differentiation does not count as a wedge or an edge: "cheaper", "cleaner UI", "uses AI", "more features", "all-in-one". The script adds a note when the edge claim sounds like this.

## Wedge rules
A wedge is valid only if all of these hold:
- It names a specific segment (language, region, buyer size, vertical, compliance need, channel).
- It cites at least one **gap signal**. The script accepts:
  - an `empty_verified` search id (`S…`) for that segment, after at least 3 rephrasings;
  - a `demand` row (paid requests, job ads, tenders for that segment);
  - a review row: any evidence row with `source_type` `review` (incumbents' users complaining about that gap). Its `kind` stays what the row is about, usually `direct` or `other`; there is no `review` kind. The row's `claim` must quote the specific complaint. A rating summary or a theme count such as "Expensive (39)" is not a gap signal.
  Citing only a competitor row does not count.
- Incumbents can't close the gap by flipping a setting.

Before writing "no wedge", search for one properly: at least 2 searches for complaints about the main rivals (review sites, app stores, forums), 1 search for demand from a specific segment (paid requests, job ads, tenders), and 1 segment you test with 3 rephrasings. A gap nobody asks for is not a wedge: record it under Adjacent opportunities instead.

Before claiming a segment is unserved, search that segment's own incumbents too (the local billers, banks, wallets, marketplaces or system vendors it already uses) for the feature in the local language, and use the buyer's own words: the same person may be a "nanny", "babysitter", "au pair" or "childminder". An incumbent shipping it, even as a vendor claim, means "incumbents can't flip a setting" doesn't hold.

No wedge: leave `segment` empty and write one line in `why_unserved` explaining why every segment you tried is already served. It appears on the leaderboard. "No wedge" is not "no room": a crowded idea with no wedge is CROWDED, and the edge and next test decide it. If the idea is neither crowded nor owned (it survives), leave the whole wedge block empty.

### Pains (CROWDED and PIVOT)
A crowded market proves people pay. It doesn't prove they're happy. Before you look for angles, find out what the rivals' customers still struggle with.

- **Where to look:** review sites (G2, Capterra, Trustpilot and local ones), app store reviews (sort by lowest rating and most recent), forums, Reddit, Facebook groups, YouTube comments, "switched from X" posts, and the rivals' own community or feature-request boards. Search in every language of the idea's regions, and in the buyer's words. Log each search with layer `pain`.
- **What counts:** a review row (`source_type` `review`) whose `claim` quotes the customer, or a `demand` row. Quote the complaint itself ("'It can't send the invoice in Arabic, so we still use Word'"), with the rival in `company`. A forum or Reddit post about a rival is a review row with the rival in `company` and the forum in `url`. A news article quoting a buyer's complaint is a `demand` row. A rating, a star average or a theme count ("Expensive (39)") is not a pain.
- **Read the 1 to 3 star reviews of the biggest rivals first.** Prefer complaints from the last 12 months: an old complaint may be fixed. If a rival's changelog or docs show the fix, it's not a pain any more.
- **List them** in `check.json` `pains`: `[{"pain": "<the complaint in the customers' words>", "evidence": ["R12", "R15"]}]`. A pain cited from two or more rivals' customers is `shared` in `verdict.json`: no one has solved it, so it's the strongest lead. Only review rows about companies logged as rivals count toward `shared`; a forum, a news site or a demand post is a source, not a rival.
- **Not pains:** "it's expensive" alone (every market says it), wishes nobody would pay for, and complaints about support staff. Keep a price complaint only when it names who is priced out ("too expensive for a 2-person firm"): that is a segment.
- If the searches find no recurring complaint, write what you found in `no_pains`. The pain searches still have to run.

### Angles (CROWDED and PIVOT)
An angle is a narrower or shifted version of the idea where the room may be. Build angles from the pains first, then from the other leads in the idea's own evidence. Never invent one.

- **Leads the script accepts:** a review row, a `demand` row, a `failure` row (why a venture died points at a different model), an `empty_verified` search, or a row whose claim says `region gap`.
- **Each angle changes one thing**, set in `change`:
  - `segment`: a narrower buyer the rivals serve badly ("firms with overseas clients", "operators doing subsidised jobs").
  - `buyer`: a different payer for the same capability.
  - `job`: the unsolved job next to this one, for the same buyer (often the pain itself).
  - `region`: a market the rivals don't reach, or reach with a region gap.
  - `model`: a different way to buy it (one-off instead of subscription, usage-based, bundled with hardware, marketplace instead of software).
- **Not angles:** the same product on a new channel (same job for the same buyer is still direct), cheaper, nicer, faster or "with AI" (rivals copy that in a release), and done-for-you labour when the founder's rules say products.
- **No founder assumptions.** An angle is about the market. Don't pick one because "the founder knows these buyers" unless `## Founder resources` says so.
- List 3 to 5 in `check.json` `angles`: `{"angle": "...", "change": "segment", "buyer": "...", "evidence": ["R12", "E40"], "why": "...", "slug": ""}`. Put the strongest first: a shared pain beats a single complaint, a demand row beats a review, and an angle that rivals can't close by flipping a setting beats one they can.

**Validate the strongest ones.** The first `angles_to_validate` (default 2) get a full check as ideas of their own:
1. `kob.py new <workspace> --pivot-of <parent folder> --title "<angle>" --buyer "<angle's buyer>"`. It sets `pivot_of` and uses the parent's regions and `languages` unless you pass `--regions`. It copies the parent's founder resources and adds "Reach to this angle's buyer: Unknown (not provided)"; if the parent's are Unknown, the angle's are plain `Unknown (not provided)`.
2. In the new `idea.md`, write under "Idea as stated" that this is an angle generated from `<parent>`, which pains or leads it came from, and the evidence ids. Don't stop to ask the user: the angle's buyer and job are your best guesses, recorded under `## Assumptions`.
3. Run the whole procedure on it: region packs, the full query matrix, flags, wedge, next test, verdict. Re-use the parent's findings, but classify each parent rival again against the angle's job and buyer: a rival that already does the angle's job for that buyer is `direct`; one that sells the parent's job to the same buyer is `adjacent` (it could add this, so say how easily in the note). Log them as new rows with today's `checked_on`.
4. Put the new folder name in the angle's `slug`, then run the parent's verdict again.

The parent's label never changes: a CROWDED idea stays CROWDED, and `verdict.json` lists each angle with its own verdict. `best_angle` is picked like the leaderboard: best verdict, then fewer confirmed warnings (a tarpit or a past failure), then fewer direct rivals. A SURVIVES angle can still have a tiny buyer pool: the script doesn't measure market size, so say it in the dissent and the report. An angle doesn't need angles of its own. Report the best angle first: it's usually the real answer to "what should I build here?".

If there is no lead at all (no complaints, no demand, nothing empty), fill `no_angles` with why and 2+ search ids you tried. That isn't allowed while `pains` lists anything.


## Founder edge (crowded ideas)
A wedge is a segment nobody serves. An edge is a reason **this founder** wins in a segment others already serve. In a crowded market, the edge is the real question.

- `edge.claim`: one line, specific and hard to copy. Good: "40 businesses of this type already buy a related product from us", "500 of these buyers on my newsletter", "exclusive supply agreement with X". Not an edge: "cheaper", "better UX", "uses AI", "faster".
- `edge.evidence`: at least one row with `kind=edge`. Without it the claim is ignored and the script notes it.
- The edge changes ranking, never the verdict label. A CROWDED idea with an evidenced edge ranks above one without.
- Only from `## Founder resources`, i.e. what the user told you. Leave it empty if they have nothing relevant. If resources are Unknown, there is no edge. Never invent one, and never treat a company you found in research as the user's without them saying so.

## Next test (required for CROWDED and PIVOT)
`next_test`: the single cheapest test that would settle whether to build, with a pass mark. It must be doable in days, cost little, and test the edge or the wedge, not the market (the market is already proven). Examples:
- "15 calls with landlords already using a tracker; build only if 5+ name the same unsolved step."
- "Landed cost of the 50 best-selling items (purchase + freight + duty) vs what buyers pay today; build only if ≥15% cheaper."
- "Pre-sell 3 annual plans to the segment before writing code."

If founder resources are Unknown, or they don't say the founder reaches this buyer, the test must work for anyone, or be conditional on what they turn out to have: "if your network includes customs brokers, start with 10 of them; if not, ...". A listed asset ("an agency", "a regional network") is not reach to a specific buyer. Don't invent a budget, a price, a skill or a language for the test ("a capped 1,000 ad test", "make the guides in Spanish"): use what the user stated, or write it as a placeholder for them to fill ("an ad budget you choose"). Don't name a partner the evidence shows is building the same thing.

## Physical and consumer goods
The layer matrix above is written for software. For goods (an online shop, a subscription box, imported products), adapt it:
- `marketplace` and `platform`: the big marketplaces and quick-commerce apps the buyer already shops on, searched by product. `platform_native` is usually `not_found`: a marketplace selling the same goods is a `direct` or `indirect` rival, depending on the purchase model the intake settled.
- `workaround`: the DIY version (raw ingredients, a generic product plus a free guide, buying abroad and carrying it home).
- `regulatory`: both the buyer region's import rules (product registration, health or origin certificates, labelling language, trade licence for selling goods, and who may hold that licence) and the supply country's export and foreign-investor rules (some origin countries reserve exporting to local firms or set capital minimums). Prefer the governments' own pages. Log both under the buyer's region. A licence the founder can avoid by buying from an already-licensed importer or exporter is a hurdle, not a `regulatory_blocker`, but only if the user's model allows it: never swap the founder's stated model ("roast there and ship") for an easier one to clear the flag. If the answer depends on the founder's nationality or residency and you don't know it, the flag stays `unknown` and you ask.
- `next_test`: usually a landed-cost and transit sheet (product + freight + duties + taxes, production-to-door days) against the local entry price, with a pass mark. Log the freight, duty and tax figures as evidence rows.
- A gap that is empty for a structural reason (the product degrades in transit, the unit economics don't work) is not a wedge. Write the reason and its evidence ids in `why_unserved`.

## Open questions (the only way to UNKNOWN)
`check.json` `open_questions` lists what blocks a verdict after research. Each entry:
- `cause`: the key from the script's to-do, e.g. `flag:platform_native`, `flag:saturated`, `coverage:mena/ar`.
- `type`: `ask_user` (only the user knows: their platform, country, licence, customers, budget) or `not_public` (you searched and it isn't online).
- `question`: one plain sentence a non-expert understands. Good: "Does Meta's WhatsApp Business Agent work for businesses in Saudi Arabia?" Bad: "platform_native unknown".
- `tried`: for `not_public`, at least 2 search ids that show you looked.
- `answer`: leave empty. When the user answers, apply the answer and delete the entry.

One question per entry. If the platform's own docs say a feature is "Limited", "pilot" or "Unavailable" in the region, that is the answer: set the flag `not_found` with a partial note, not `not_public`. `not_public` is only for facts nobody publishes.

Snippet-only rivals, missing reviews and missing searches are never open questions: open the pages and run the searches.

Questions about the founder (what they have, who they already reach, budget, team) never block a verdict, so they have no to-do cause. Add them with `"cause": "founder"`, `"type": "ask_user"` and the `question`. They appear in `questions_for_user` and the report must ask them.

## Reverse premortem and dissent (both required for KILL or PIVOT)
- `premortem`: 3 strong reasons in past tense: "We skipped this idea. A year later someone else won with it. Why?" Then one line on why the verdict still stands, or change the evidence and run again.
- `dissent`: the strongest case for the opposite verdict, using only the founder resources the user stated. Both are optional but useful for CROWDED.
