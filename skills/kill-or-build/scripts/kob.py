#!/usr/bin/env python3
"""kill-or-build helper: create idea folders, compute verdicts from evidence, build the leaderboard.

Verdicts are computed from files, never typed by the model:
  KILL > UNKNOWN > PIVOT > CROWDED > SURVIVES  (INCOMPLETE when required inputs are missing)
A crowded market alone is never a KILL: it gives CROWDED (demand is proven, you need an edge).

Usage:
  python3 kob.py init    <workspace>
  python3 kob.py new     <workspace> --title "..." --regions global,us [--buyer "..."] [--pivot-of <parent>]
  python3 kob.py verdict <workspace>/ideas/<slug> [--workspace W] [--check]   (--check = read-only progress check)
  python3 kob.py board   <workspace>
  python3 kob.py log-search   <idea_dir> --region R --language L --layer X --query Q --tool search|fetch --status S
  python3 kob.py log-evidence <idea_dir> --kind K --company C --url U [--same-buyer yes|no|unclear] ...
  python3 kob.py edit    <idea_dir> S4 results_kept=3   (change fields of an existing row)

Exit codes: 2 for INCOMPLETE, 0 for every other verdict (including UNKNOWN).

Stdlib only. Python 3.8+ (3.9+ for the config "timezone" setting).
"""
import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

SKILL_DIR = Path(__file__).resolve().parent.parent
# Kill flags: any one confirmed is a KILL (dominant_incumbent can become PIVOT with an evidenced wedge).
KILL_FLAGS = ["platform_native", "dominant_incumbent", "done_for_you_labour", "regulatory_blocker"]
# "saturated" is computed from the evidence and means the market is crowded. It never kills on its own.
HARD_FLAGS = ["platform_native", "saturated", "dominant_incumbent", "done_for_you_labour", "regulatory_blocker"]
SOFT_FLAGS = ["tarpit", "precedent_failure", "platform_dependency", "ai_commodity", "unreachable_buyer"]
PIVOTABLE = {"dominant_incumbent"}
# Differentiation that does not count as an edge on its own.
WEAK_EDGE = re.compile(r"\b(cheaper|lower price|better (ui|ux|design)|nicer|cleaner|easier|more features|all-in-one|"
                       r"uses ai|ai-powered|faster)\b", re.I)
# Rivals copy these in a release, so they don't make a new angle.
WEAK_ANGLE = re.compile(r"\b(cheaper|lower[- ]priced?|better (ui|ux|design)|nicer|cleaner|more features|all-in-one|"
                        r"uses ai|ai-powered|with ai)\b", re.I)
# A next test, dissent or premortem that leans on the founder's own channels. Fine when the user said
# they reach this buyer; an assumption when it's unknown, unless the sentence is written as a condition.
FOUNDER_REACH = re.compile(r"\b(?:(?:your|founder'?s?|our)\s+(?:own\s+|existing\s+|personal\s+|informal\s+)?"
                           r"(?:[\w+&/-]+\s+){0,2}?|via\s+(?:[\w+&/-]+?\s*){0,2}?)"
                           r"(?:network|contacts|connections|clients|customers|audience|"
                           r"agency|partners?|list|community|followers|relationships)\b", re.I)
CONDITIONAL = re.compile(r"\b(?:if|whether|unless|in case)\b", re.I)
# "Not stated" is not "doesn't have": a claim that the founder lacks something needs the user to have said so.
FOUNDER_LACKS = re.compile(r"\b(?:the\s+founder|founders?|you)\s+(?:has|have|had)\s+no\b|"
                           r"\b(?:the\s+founder|founders?|you)\s+(?:lacks?|do(?:es)?n'?t\s+have)\b", re.I)
FLAG_STATUSES = {"confirmed", "not_found", "unknown"}
OK_SEARCH = {"ok", "empty_verified"}
SEARCH_STATUSES = OK_SEARCH | {"failed", "blocked"}
KINDS = {"direct", "indirect", "adjacent", "diy", "platform_native", "failure", "regulatory", "demand", "funding",
         "edge", "other"}
SAME_BUYER = {"yes", "no", "unclear"}
STAGES = {"live", "prelaunch", "dead", "unknown"}
TOOLS = {"search", "fetch"}
LAYERS = {"competitor", "alternative", "workaround", "platform", "marketplace", "funding", "failure",
          "regulatory", "demand", "discovery", "pain"}
GLOBAL_LAYERS = ["competitor", "alternative", "platform", "failure"]
REGION_LAYERS = ["competitor", "alternative", "workaround", "marketplace", "funding", "regulatory"]
REDIRECT_HOSTS = ("google.com/goto", "google.com/url", "bing.com/ck", "duckduckgo.com/l/", "//t.co/", "lnkd.in/")
TIER = {"SURVIVES": 1, "PIVOT": 2, "CROWDED": 3, "UNKNOWN": 4, "KILL": 5, "INCOMPLETE": 6}
DEFAULT_CONFIG = {
    "default_regions": ["global"],
    "saturation_threshold": 5,
    "min_traction_rivals": 1,
    "min_queries_per_language": 3,
    "stale_days": 30,
    "timezone": "",
    "angles_to_validate": 2,
    "pain_searches_per_language": 2,
}
# How an angle differs from the idea it came from. A channel alone is not an angle: same job, same buyer is direct.
ANGLE_CHANGES = {"segment", "buyer", "job", "region", "model"}
EVIDENCE_COLS = ["id", "kind", "company", "name", "url", "region", "same_buyer", "stage", "source_type",
                 "claim", "price", "scale", "checked_on", "query_id"]
SEARCH_COLS = ["id", "region", "language", "layer", "query", "tool", "status", "results_kept"]


FILLER = {"a", "an", "and", "at", "by", "for", "from", "in", "of", "on", "or", "the", "to", "with"}
ZERO_SCALE = re.compile(r"^\s*(0+(?:[.,]0+)?(?![\d.,])|(?:zero|none|no|n/?a)\b)", re.I)
# The lowest app-store install buckets (1+, 5+, 10+, 50+) say almost nobody uses the app.
TINY_SCALE = re.compile(r"^\s*(?:1|5|10|50)\s*\+?\s*(?:downloads?|installs?)\b", re.I)


def real_scale(row):
    """Adoption evidence that is actually there: not empty, not '0 ratings' or 'n/a', not '10+ downloads'."""
    s = (row.get("scale") or "").strip()
    return bool(s) and not ZERO_SCALE.match(s) and not TINY_SCALE.match(s)


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    if len(s) > 60:
        head = s[:61]
        cut = head.rsplit("-", 1)[0] if "-" in head else ""  # cut at a word boundary
        s = cut if len(cut) >= 20 else s[:60]
        while True:  # don't end a cut slug on a filler word ("...-tracker-for")
            head, _, last = s.rpartition("-")
            if last not in FILLER or len(head) < 20:
                break
            s = head
    return s.strip("-") or "idea"


def domain_of(url):
    try:
        host = urlparse(url.strip()).netloc.lower()
    except ValueError:
        return ""
    host = host.split("@")[-1].split(":")[0]
    return host[4:] if host.startswith("www.") else host


def norm(text):
    return re.sub(r"[^a-z0-9\u0600-\u06ff]+", "", (text or "").lower())


def read_frontmatter(path):
    """Minimal YAML-ish frontmatter reader: key: value, lists as [a, b]."""
    text = Path(path).read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    meta = {}
    for line in text[3:end].strip().splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            meta[k.strip()] = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
        else:
            meta[k.strip()] = v.strip("'\"")
    return meta, text[end + 4:]


def load_config(ws):
    cfg = dict(DEFAULT_CONFIG)
    p = Path(ws) / "config.json"
    if p.exists():
        cfg.update(json.loads(p.read_text(encoding="utf-8")))
    return cfg


def local_today(cfg):
    tz = cfg.get("timezone")
    if tz:
        try:
            from zoneinfo import ZoneInfo
            return dt.datetime.now(ZoneInfo(tz)).date()
        except Exception:  # unknown zone or Python < 3.9: fall back to the host clock
            pass
    return dt.date.today()


def read_csv(path):
    p = Path(path)
    if not p.exists():
        return []
    with p.open(encoding="utf-8", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in row.items() if k} for row in csv.DictReader(f)]


def region_languages(ws, region):
    """Languages for a region pack: workspace draft first, then shipped pack."""
    for base in (Path(ws) / "regions", SKILL_DIR / "references" / "regions"):
        p = base / f"{region}.md"
        if p.exists():
            meta, _ = read_frontmatter(p)
            langs = meta.get("languages") or ["en"]
            return (langs if isinstance(langs, list) else [langs]), meta.get("status", "verified"), str(p)
    return None, None, None


def section_text(path, heading):
    """Text under '## <heading>' in a markdown file, without HTML comments. Empty if missing."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return ""
    m = re.search(r"^##\s+" + re.escape(heading) + r"\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if not m:
        return ""
    return re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S).strip()


def compute(idea_dir, ws=None, today=None):
    idea_dir = Path(idea_dir).resolve()
    ws = Path(ws).resolve() if ws else idea_dir.parent.parent
    cfg = load_config(ws)
    today = today or local_today(cfg)
    errors, notes = [], []

    if not (idea_dir / "idea.md").exists():
        return {"slug": idea_dir.name, "title": idea_dir.name, "verdict": "INCOMPLETE",
                "errors": ["idea.md missing"], "notes": []}
    meta, _ = read_frontmatter(idea_dir / "idea.md")
    if not (meta.get("buyer") or "").strip():
        errors.append("idea.md has no buyer: run intake (ask who pays) and set 'buyer:' in the frontmatter")
    # Founder resources: only what the user stated. Never inferred.
    founder_text = section_text(idea_dir / "idea.md", "Founder resources")
    if not founder_text:
        errors.append("idea.md '## Founder resources' is empty: ask the user what they have for this idea "
                      "(skills, team, budget, customers, supply, audience), or write 'Unknown (not provided)'. "
                      "Never infer it")
    founder_known = bool(founder_text) and not founder_text.lower().startswith("unknown")
    # Partly known: a profile (config.json) plus things the user never answered for this idea.
    unanswered = re.compile(r"\bunknown\b|\bnot (?:stated|provided|known)\b|^\W*no\b.*\bstated\W*$", re.I)
    sentences = [re.sub(r"^[\s>*-]+", "", s).strip() for s in re.split(r"(?<=[.;])\s+|\n+", founder_text)]
    founder_gaps = [s for s in sentences if founder_known and (unanswered.search(s) or re.search(r"\bno stated\b", s, re.I))]
    founder_said = " ".join(s for s in sentences if not unanswered.search(s)).lower()
    # An angle is a narrower or shifted idea generated from a crowded parent. It never needs angles of its own.
    pivot_of = str(meta.get("pivot_of") or "").strip()
    if pivot_of and not (ws / "ideas" / pivot_of / "idea.md").exists():
        errors.append(f"pivot_of '{pivot_of}' is not an idea in this workspace: use the parent's folder name")
    regions = meta.get("regions") or cfg["default_regions"]
    if isinstance(regions, str):
        regions = [regions]
    regions = list(dict.fromkeys(["global"] + [r for r in regions if r]))
    # Optional per-idea language override for regional packs, e.g. a Germany-only idea
    # in the multi-country uk-eu pack: "languages: [de, en]" in idea.md frontmatter.
    lang_override = meta.get("languages") or []
    if isinstance(lang_override, str):
        lang_override = [x.strip() for x in lang_override.split(",") if x.strip()]

    evidence = read_csv(idea_dir / "evidence.csv")
    searches = read_csv(idea_dir / "searches.csv")
    check_p = idea_dir / "check.json"
    check = json.loads(check_p.read_text(encoding="utf-8")) if check_p.exists() else {}
    if not check:
        errors.append("check.json missing or empty")

    # ---- validate evidence rows
    ev_by_id = {}
    for row in evidence:
        rid = row.get("id", "")
        if not rid:
            errors.append("evidence row without id")
            continue
        if rid in ev_by_id:
            errors.append(f"duplicate evidence id {rid}")
        if row.get("kind") not in KINDS:
            errors.append(f"evidence {rid}: kind '{row.get('kind')}' not in {sorted(KINDS)}")
        url = row.get("url", "")
        if row.get("kind") == "edge" and url.startswith("file:"):
            pass  # the founder's own asset may be a private document in the workspace
        elif not url.startswith("http"):
            errors.append(f"evidence {rid}: url missing")
        elif any(h in url for h in REDIRECT_HOSTS):
            errors.append(f"evidence {rid}: redirect URL ({domain_of(url)}); open it and record the real page")
        sb = row.get("same_buyer", "")
        if sb not in SAME_BUYER:
            errors.append(f"evidence {rid}: same_buyer '{sb}' not in {sorted(SAME_BUYER)}")
        if row.get("stage", "") and row["stage"] not in STAGES:
            errors.append(f"evidence {rid}: stage '{row['stage']}' not in {sorted(STAGES)}")
        ev_by_id[rid] = row

    # ---- validate searches
    s_by_id = {}
    for s in searches:
        sid = s.get("id", "")
        s_by_id[sid] = s
        if s.get("status") not in SEARCH_STATUSES:
            errors.append(f"search {sid}: status '{s.get('status')}' not in {sorted(SEARCH_STATUSES)}")
        if s.get("layer") not in LAYERS:
            errors.append(f"search {sid}: layer '{s.get('layer')}' not in {sorted(LAYERS)}")
        if s.get("tool") not in TOOLS:
            errors.append(f"search {sid}: tool '{s.get('tool')}' not in {sorted(TOOLS)}")

    def counts(s):
        return s.get("tool") == "search" and s.get("status") in OK_SEARCH and s.get("layer") != "discovery"

    # ---- coverage: per region/language query counts + required layers per region
    coverage, missing_cells, lang_cells = {}, [], []
    for region in regions:
        langs, status, _ = region_languages(ws, region)
        if langs is None:
            errors.append(f"no region pack for '{region}' (run discovery, save regions/{region}.md in the workspace)")
            continue
        if status == "draft":
            notes.append(f"region pack '{region}' is an unverified draft")
        if lang_override and region != "global":
            if set(lang_override) != set(langs):
                notes.append(f"languages for '{region}' set by idea.md: {', '.join(lang_override)} "
                             f"(pack lists {', '.join(langs)})")
            langs = lang_override
        for lang in langs:
            lang_cells.append((region, lang))
            n = sum(1 for s in searches if s.get("region") == region and s.get("language") == lang and counts(s))
            coverage[f"{region}/{lang}"] = n
            if n < cfg["min_queries_per_language"]:
                missing_cells.append(f"{region}/{lang} ({n}/{cfg['min_queries_per_language']} queries)")
        need = GLOBAL_LAYERS if region == "global" else REGION_LAYERS
        for layer in need:
            if not any(s.get("region") == region and s.get("layer") == layer and counts(s) for s in searches):
                missing_cells.append(f"{region} layer '{layer}'")
    failed = [s.get("id") for s in searches if s.get("status") in {"failed", "blocked"}]

    # ---- direct rivals: same buyer, not prelaunch/dead, one per company
    def label(r):
        return r.get("company") or r.get("name", "")

    direct = {}
    snippet_only = {}
    for row in evidence:
        if (row.get("kind") == "direct" and row.get("same_buyer") == "yes"
                and row.get("stage", "unknown") not in ("prelaunch", "dead") and row.get("url", "").startswith("http")):
            key = norm(row.get("company")) or domain_of(row["url"])
            if "(snippet)" in row.get("claim", "").lower():
                snippet_only.setdefault(key, row)
                continue
            prev = direct.get(key)
            if prev is None or (real_scale(row) and not real_scale(prev)):
                direct[key] = row
    snippet_only = {k: r for k, r in snippet_only.items() if k not in direct}
    if snippet_only:
        notes.append(f"{len(snippet_only)} rival(s) were only seen in search snippets and don't count until you open "
                     f"their page: {', '.join(sorted(label(r) for r in snippet_only.values()))}")
    traction_ids = {}
    vendor_only = set()
    for row in evidence:
        key = norm(row.get("company")) or domain_of(row.get("url", ""))
        if key not in direct or not real_scale(row):
            continue
        if row.get("source_type") == "vendor_claim":
            vendor_only.add(key)
        else:
            traction_ids.setdefault(key, row.get("id"))
    vendor_only -= set(traction_ids)
    traction = [direct[k] for k in traction_ids]
    # One entry per counted rival for the report. Price and adoption are often on another row
    # for the same company (a review, a store listing, a funding row), so fall back to those.
    by_key = {}
    for row in evidence:
        key = norm(row.get("company")) or domain_of(row.get("url", ""))
        if key in direct:
            by_key.setdefault(key, []).append(row)
    direct_rivals = []
    for key, row in direct.items():
        same = by_key.get(key, [row])
        price_row = row if (row.get("price") or "").strip() else next(
            (r for r in same if (r.get("price") or "").strip()), None)
        if key in traction_ids:
            scale_row = next(r for r in same if r.get("id") == traction_ids[key])
        elif real_scale(row):
            scale_row = row
        else:
            scale_row = next((r for r in same if real_scale(r)), None)
        used = [r.get("id", "") for r in (row, price_row, scale_row) if r is not None]
        direct_rivals.append({
            "name": label(row),
            "url": row.get("url", ""),
            "price": price_row["price"].strip() if price_row else "",
            "scale": scale_row["scale"].strip() if scale_row else "",
            "adoption_counts": key in traction_ids,
            "evidence_ids": [i for n, i in enumerate(used) if i and i not in used[:n]],
        })
    if vendor_only:
        notes.append(f"{len(vendor_only)} rival(s) show adoption only in their own marketing, which does not count: "
                     f"{', '.join(sorted(label(direct[k]) for k in vendor_only))}. "
                     "Find an independent source (reviews, store ratings, funding news) to count them")
    unclear = {norm(r.get("company")) or domain_of(r["url"]) for r in evidence
               if r.get("kind") == "direct" and r.get("same_buyer") == "unclear"
               and r.get("stage", "unknown") not in ("prelaunch", "dead") and r.get("url", "").startswith("http")}
    unclear -= set(direct)
    if unclear and len(direct) < cfg["saturation_threshold"] <= len(direct) + len(unclear):
        notes.append(f"close call: {len(direct)} same-buyer rivals (threshold {cfg['saturation_threshold']}) plus "
                     f"{len(unclear)} with same_buyer=unclear. Settling those could flip the verdict")
    unverified = sorted(label(r) for r in direct.values() if r.get("stage", "unknown") in ("", "unknown"))
    if unverified:
        notes.append(f"{len(unverified)} counted rival(s) have stage=unknown and count as live: {', '.join(unverified)}. "
                     "Mark them prelaunch or dead if that is what they are")
    prelaunch = sorted({label(r) for r in evidence if r.get("kind") == "direct" and r.get("stage") == "prelaunch"})

    # ---- flags
    flags_in = check.get("flags", {})
    flags = {}
    for name in HARD_FLAGS + SOFT_FLAGS:
        f = flags_in.get(name, {})
        st = f.get("status", "unknown")
        if st not in FLAG_STATUSES:
            errors.append(f"flag {name}: status '{st}' not in {sorted(FLAG_STATUSES)}")
            st = "unknown"
        ids = f.get("evidence", []) or []
        bad = [i for i in ids if i != "IDEA" and i not in ev_by_id]
        if bad:
            errors.append(f"flag {name}: unknown evidence ids {bad}")
        flags[name] = {"status": st, "evidence": ids, "note": f.get("note", "")}

    # Saturation is computed, never claimed.
    thr, min_tr = cfg["saturation_threshold"], cfg["min_traction_rivals"]
    claimed = flags["saturated"]["status"] == "confirmed"
    rival_ids = [r["id"] for r in direct.values()]
    if len(direct) >= thr and len(traction) >= min_tr:
        flags["saturated"] = {"status": "confirmed", "evidence": rival_ids,
                              "note": f"{len(direct)} live same-buyer rivals, {len(traction)} with adoption evidence (threshold {thr})"}
    elif len(direct) >= thr:
        flags["saturated"] = {"status": "unsupported", "evidence": rival_ids,
                              "note": f"{len(direct)} rivals but none with adoption evidence in 'scale'"}
        notes.append("saturation unsupported: rivals found but none shows adoption (reviews, customers, funding)")
    elif len(direct) + len(snippet_only) >= thr:
        flags["saturated"] = {"status": "unsupported", "evidence": rival_ids + [r["id"] for r in snippet_only.values()],
                              "note": f"{len(direct)} confirmed rivals plus {len(snippet_only)} seen only in snippets "
                                      f"(threshold {thr}). Open their pages to settle it"}
    else:
        if claimed:
            notes.append(f"saturated was set by hand but only {len(direct)} live same-buyer rivals are on file (threshold {thr})")
        flags["saturated"] = {"status": "not_found", "evidence": rival_ids,
                              "note": f"{len(direct)} live same-buyer rivals (threshold {thr})"}

    def supported(name):
        f = flags[name]
        ids = [i for i in f["evidence"] if i in ev_by_id]
        if name == "done_for_you_labour":
            return "IDEA" in f["evidence"] or bool(ids)
        if name == "platform_native":
            return any(ev_by_id[i].get("source_type") == "official" and ev_by_id[i].get("kind") == "platform_native"
                       and ev_by_id[i].get("same_buyer") == "yes" for i in ids)
        if name == "saturated":
            return True
        return len({domain_of(ev_by_id[i]["url"]) for i in ids}) >= 2

    confirmed_hard, unsupported_hard = [], []
    for name in HARD_FLAGS:
        st = flags[name]["status"]
        if st == "confirmed" and supported(name):
            confirmed_hard.append(name)
        elif st in ("confirmed", "unsupported"):
            flags[name]["status"] = "unsupported"
            unsupported_hard.append(name)
    unknown_hard = [n for n in HARD_FLAGS if flags[n]["status"] == "unknown"]
    soft = [n for n in SOFT_FLAGS if flags[n]["status"] == "confirmed"]
    crowded = "saturated" in confirmed_hard
    confirmed_kill = [n for n in confirmed_hard if n in KILL_FLAGS]
    if "dominant_incumbent" in confirmed_kill:
        market_shape = "concentrated"
    elif crowded:
        market_shape = "fragmented"
    else:
        market_shape = ""

    # Platform features: the ones behind a confirmed kill vs partial overlaps.
    plat_ids = set(flags["platform_native"]["evidence"]) if "platform_native" in confirmed_hard else set()
    platform_native = sorted({label(ev_by_id[i]) for i in plat_ids
                              if i in ev_by_id and ev_by_id[i].get("kind") == "platform_native"})
    platform_overlap = sorted({label(r) for r in evidence if r.get("kind") == "platform_native"} - set(platform_native))

    # ---- wedge: needs a gap signal, not just any row
    wedge = check.get("wedge", {}) or {}
    w_ids = wedge.get("evidence", []) or []
    bad_w = [i for i in w_ids if i not in ev_by_id and i not in s_by_id]
    if bad_w:
        errors.append(f"wedge: unknown ids {bad_w}")
    gap_signal = any(
        (i in s_by_id and s_by_id[i].get("status") == "empty_verified")
        or (i in ev_by_id and (ev_by_id[i].get("kind") == "demand" or ev_by_id[i].get("source_type") == "review"))
        for i in w_ids)
    wedge_ok = bool(wedge.get("segment")) and gap_signal
    if wedge.get("segment") and not gap_signal:
        notes.append("wedge named but not evidenced: cite an empty_verified search, a demand row or a review row")
    premortem = (check.get("premortem") or "").strip()
    dissent = (check.get("dissent") or "").strip()
    next_test = (check.get("next_test") or "").strip()

    # ---- founder edge: the founder's own advantage, proven by kind=edge rows. It ranks, it never relabels.
    edge_in = check.get("edge", {}) or {}
    e_ids = edge_in.get("evidence", []) or []
    bad_e = [i for i in e_ids if i not in ev_by_id]
    if bad_e:
        errors.append(f"edge: unknown ids {bad_e}")
    edge_claim = (edge_in.get("claim") or "").strip()
    edge_ok = bool(edge_claim) and any(ev_by_id.get(i, {}).get("kind") == "edge" for i in e_ids)
    if not founder_known and founder_text:
        if edge_claim or any(r.get("kind") == "edge" for r in evidence):
            errors.append("founder resources are Unknown, so there can be no founder edge: ask the user what they "
                          "have, record it under '## Founder resources', or remove the edge and edge rows")
        if flags["unreachable_buyer"]["status"] != "unknown":
            errors.append("unreachable_buyer depends on the founder's channels, which are Unknown: set it to "
                          "'unknown' or ask the user")
        notes.append("founder resources unknown: no edge, reach or capability was judged. Ask the user before "
                     "acting on this verdict; the next test should start by confirming what they have")
    if edge_claim and not edge_ok:
        notes.append("edge named but not evidenced: cite at least one evidence row with kind=edge "
                     "(proof of your own customers, supply, audience or distribution)")
    if edge_claim and WEAK_EDGE.search(edge_claim):
        notes.append("edge sounds like weak differentiation (cheaper, nicer, uses AI, more features): "
                     "incumbents can copy it. Name what they can't copy")
    # Leaning on the founder's channels when the user never said they reach this buyer is an assumption.
    angle_text = " ".join(str(a.get("why") or "") for a in (check.get("angles") or []) if isinstance(a, dict))
    if not founder_known or founder_gaps:
        for field in ("next_test", "dissent", "premortem", "angles"):
            text = angle_text.strip() if field == "angles" else (check.get(field) or "").strip()
            hits = [s.strip() for s in re.split(r"(?<=[.;!?])\s+|\n+", text)
                    if FOUNDER_REACH.search(s) and not CONDITIONAL.search(s)]
            if hits:
                quote = FOUNDER_REACH.search(hits[0]).group(0)
                notes.append(f"{field} leans on \"{quote}\", but '## Founder resources' doesn't say it reaches this "
                             "buyer: write it as a condition (\"if your network includes ...; if not, ...\") or ask")
            def unstated_lack(s):
                m = FOUNDER_LACKS.search(s)
                if not m or CONDITIONAL.search(s):
                    return False
                # Fine when the user said they lack it ("not really", "no licence"): the thing is in what they said.
                words = [w for w in re.findall(r"[a-z][a-z-]{2,}", s[m.end():].lower())
                         if w not in {"and", "the", "any", "for", "with", "beyond", "real", "own", "existing"}][:2]
                said = set(re.findall(r"[a-z][a-z-]{2,}", founder_said))
                return not any(w in said or w.rstrip("s") in said for w in words)
            lacks = [s.strip() for s in re.split(r"(?<=[.;!?])\s+|\n+", text) if unstated_lack(s)]
            if lacks:
                notes.append(f"{field} says the founder lacks something (\"{lacks[0][:80]}\"), but the user never said "
                             "so: 'not stated' is not 'doesn't have'. Ask, or write it as a condition")

    # ---- open causes: what stands between this idea and a real verdict, in plain words.
    causes = {}
    for cell in missing_cells:
        causes[f"coverage:{cell}"] = f"searches are missing for {cell}: run them"
    for n in unsupported_hard:
        if n == "saturated" and snippet_only and len(direct) < thr:
            names = ", ".join(sorted(r.get("company") or r.get("name", "") for r in snippet_only.values())[:8])
            causes[f"flag:{n}"] = (f"{len(snippet_only)} rivals were only seen in search snippets, so only {len(direct)} "
                                   f"count: open their pages and log them ({names})")
        elif n == "saturated":
            causes[f"flag:{n}"] = (f"{len(direct)} rivals found, but none has proof of customers from someone other "
                                   "than the vendor: find reviews, app ratings or funding news for the biggest ones")
        else:
            causes[f"flag:{n}"] = (f"{n} rests on one source: find a second source on another domain"
                                   + (" or the platform's own page" if n == "platform_native" else ""))
    for n in unknown_hard:
        causes[f"flag:{n}"] = f"{n} is undecided: " + (flags[n].get("note") or "find evidence either way")

    # check.json open_questions: causes research could not settle. ask_user = only the user knows;
    # not_public = searched for and not findable (cite 2+ searches tried).
    open_q, resolved, founder_q = [], set(), []
    for i, q in enumerate(check.get("open_questions") or []):
        if not isinstance(q, dict):
            errors.append(f"open_questions[{i}]: must be an object")
            continue
        cause, qtype, text = q.get("cause", ""), q.get("type", ""), (q.get("question") or "").strip()
        tried = [t for t in (q.get("tried") or []) if t in s_by_id]
        if cause == "founder" or cause.startswith("founder:"):
            # What the founder has never blocks a verdict, but the user should still be asked.
            if qtype != "ask_user" or not text:
                errors.append(f"open_questions[{i}]: a founder question needs type ask_user and one plain sentence")
            elif (q.get("answer") or "").strip():
                errors.append(f"open_questions[{i}]: the user answered. Record it under '## Founder resources' "
                              "and remove the question")
            else:
                founder_q.append(text)
            continue
        if qtype not in ("ask_user", "not_public"):
            errors.append(f"open_questions[{i}]: type must be ask_user or not_public")
        elif not text:
            errors.append(f"open_questions[{i}]: write the question in one plain sentence")
        elif (q.get("answer") or "").strip():
            errors.append(f"open_questions[{i}]: the user answered. Apply the answer (evidence, flags, idea.md) "
                          "and remove the question")
        elif qtype == "not_public" and len(tried) < 2:
            errors.append(f"open_questions[{i}]: not_public needs 2+ search ids in 'tried' that show you looked")
        elif cause not in causes:
            notes.append(f"open question for '{cause}' no longer matches an open cause: remove it")
        else:
            resolved.add(cause)
            open_q.append({"cause": cause, "type": qtype, "question": text, "tried": tried})
    unresolved = [k for k in causes if k not in resolved]
    questions_for_user = [q["question"] for q in open_q if q["type"] == "ask_user"] + founder_q
    if not founder_known and founder_text:
        questions_for_user.append("What do you or your company already have for this idea: skills, team, budget, "
                                  "customers, supply, audience or partners?")
    elif founder_gaps and not founder_q:
        buyer = (meta.get("buyer") or "these buyers").strip()
        questions_for_user.append(f"For this idea: do you already sell to or know {buyer} (roughly how many could "
                                  "you contact directly), and what budget, team, supply or licences do you have for it?")

    # ---- verdict: KILL > UNKNOWN > PIVOT > CROWDED > SURVIVES
    if errors:
        verdict = "INCOMPLETE"
    elif confirmed_kill:
        if not premortem or not dissent:
            verdict = "INCOMPLETE"
            errors.append("a kill flag is confirmed: fill check.json 'premortem' (reverse premortem) and 'dissent'")
        elif set(confirmed_kill) <= PIVOTABLE and wedge_ok:
            verdict = "PIVOT"
        else:
            verdict = "KILL"
        if missing_cells and verdict in ("KILL", "PIVOT"):
            notes.append("decided before full search coverage (early exit allowed for a confirmed kill flag); "
                         "missing: " + ", ".join(missing_cells))
    elif unsupported_hard or unknown_hard or missing_cells:
        verdict = "UNKNOWN"
        if crowded and missing_cells:
            notes.append("the market is crowded, but crowding is not a kill: finish coverage before reporting")
        if unresolved:
            verdict = "INCOMPLETE"
            errors.append("UNKNOWN is not earned yet. Research these, or, if you can't, add them to check.json "
                          "'open_questions' as ask_user (then ask the user) or not_public (cite 2+ searches tried): "
                          + " | ".join(f"[{k}] {causes[k]}" for k in unresolved))
    elif crowded:
        verdict = "PIVOT" if wedge_ok else "CROWDED"
    else:
        verdict = "SURVIVES"
    if verdict == "SURVIVES":
        # A narrow classification rule ("direct only if it does A and B") can make an idea survive by definition.
        # A rival that sells the core job to this buyer is direct; the add-on it lacks is the wedge.
        near = {}
        for r in evidence:
            key = norm(r.get("company")) or domain_of(r.get("url", ""))
            if (r.get("kind") in ("adjacent", "indirect") and r.get("same_buyer") == "yes"
                    and r.get("stage", "unknown") not in ("prelaunch", "dead") and key not in direct):
                near.setdefault(key, []).append(r)
        not_direct = check.get("not_direct") or {}
        if not isinstance(not_direct, dict):
            errors.append("check.json 'not_direct' must be an object: {\"<company or evidence id>\": \"why\"}")
            not_direct = {}
        explained = {norm(k): str(v).strip() for k, v in not_direct.items() if str(v).strip()}
        if len(near) >= thr:
            missing = sorted(label(rows[0]) for key, rows in near.items()
                             if key not in explained and not any(norm(r.get("id")) in explained for r in rows))
            if missing:
                verdict = "INCOMPLETE"
                errors.append(f"SURVIVES rests on the classification rule: {len(near)} live same-buyer rivals were "
                              "classed adjacent or indirect. A rival that sells the core job to this buyer is direct, "
                              "even without your add-on (that add-on is your wedge). Reclassify those as direct, or "
                              "say in check.json 'not_direct' why each of these isn't: " + ", ".join(missing))
            else:
                notes.append(f"SURVIVES with {len(near)} same-buyer rivals explained as not direct in 'not_direct'. "
                             "Say so in the report")
        # Rivals left same_buyer=unclear that could flip the count must be looked up, not left to marketing.
        if verdict == "SURVIVES" and unclear and len(direct) + len(unclear) >= thr:
            unsettled = sorted({label(r) for r in evidence
                                if (norm(r.get("company")) or domain_of(r.get("url", ""))) in unclear
                                and r.get("kind") == "direct"}
                               - {label(r) for r in evidence
                                  if re.search(r"not stated|region gap", r.get("claim") or "", re.I)})
            if unsettled:
                verdict = "INCOMPLETE"
                errors.append("close call: same_buyer=unclear rivals could flip SURVIVES to CROWDED. Open each one's "
                              "supported-countries, terms or shipping page and set same_buyer yes or no, or write "
                              "'countries not stated' or 'region gap: <what buyers here can't use>' in its claim: "
                              + ", ".join(unsettled))
    if verdict == "PIVOT" and crowded and not confirmed_kill and (not premortem or not dissent):
        verdict = "INCOMPLETE"
        errors.append("PIVOT: fill check.json 'premortem' (reverse premortem) and 'dissent'")
    if verdict in ("CROWDED", "PIVOT") and not next_test:
        errors.append(f"{verdict}: fill check.json 'next_test' with the one cheap test that would settle it "
                      "(e.g. 10 buyer calls, a landed-cost sheet, a pre-sale)")
        verdict = "INCOMPLETE"

    # ---- pains: in a crowded market, what rivals' customers still complain about. Angles grow from these.
    def is_complaint(i):
        r = ev_by_id.get(i)
        return bool(r) and (r.get("source_type") == "review" or r.get("kind") == "demand")

    pains_in = check.get("pains") or []
    if not isinstance(pains_in, list):
        errors.append("check.json 'pains' must be a list of objects")
        pains_in = []
    pains_out, pain_problems = [], []
    # A rival is a company logged as selling this or a nearby job, on a row that isn't itself a review.
    rival_keys = {norm(r.get("company")) for r in evidence
                  if r.get("kind") in ("direct", "adjacent", "indirect") and r.get("source_type") != "review"
                  and norm(r.get("company"))} | set(direct)
    for i, p in enumerate(pains_in):
        if not isinstance(p, dict):
            pain_problems.append(f"pains[{i}] must be an object")
            continue
        text = (p.get("pain") or "").strip()
        ids = p.get("evidence") or []
        if isinstance(ids, str):
            ids = [x.strip() for x in ids.split(",") if x.strip()]
        name = text[:60] or f"pains[{i}]"
        if not text:
            pain_problems.append(f"pains[{i}]: say the pain in the customers' words, in one line")
        bad = [x for x in ids if x not in ev_by_id]
        if bad:
            pain_problems.append(f"pain '{name}': unknown ids {bad}")
        quotes = [x for x in ids if is_complaint(x)]
        if not quotes:
            pain_problems.append(f"pain '{name}' cites no complaint: cite review rows (source_type review) whose "
                                 "claim quotes a customer, or demand rows")
        # Shared = customers of 2+ different rivals say it. Forums, news and demand posts are sources, not rivals.
        about = {}
        for x in quotes:
            r = ev_by_id[x]
            if r.get("source_type") == "review" and norm(r.get("company")) in rival_keys:
                about.setdefault(norm(r.get("company")), r.get("company").strip())
        pains_out.append({"pain": text, "evidence": ids, "rivals": sorted(about.values()), "shared": len(about) >= 2})
    pain_cells = []
    for region, lang in lang_cells:
        n = sum(1 for s in searches if s.get("region") == region and s.get("language") == lang
                and s.get("layer") == "pain" and counts(s))
        if n < cfg.get("pain_searches_per_language", 2):
            pain_cells.append(f"{region}/{lang} ({n}/{cfg.get('pain_searches_per_language', 2)})")

    # ---- angles: a crowded idea gets new angles drawn from its own gap evidence, and the strongest get checked.
    def is_lead(i):
        if i in s_by_id:
            return s_by_id[i].get("status") == "empty_verified"
        r = ev_by_id.get(i)
        return bool(r) and (r.get("kind") in ("demand", "failure") or r.get("source_type") == "review"
                            or bool(re.search(r"region gap", r.get("claim") or "", re.I)))

    angles_in = check.get("angles") or []
    if not isinstance(angles_in, list):
        errors.append("check.json 'angles' must be a list of objects")
        angles_in = []
    angles_out, angle_problems = [], []
    for i, a in enumerate(angles_in):
        if not isinstance(a, dict):
            angle_problems.append(f"angles[{i}] must be an object")
            continue
        text = (a.get("angle") or "").strip()
        name = text[:60] or f"angles[{i}]"
        ids = a.get("evidence") or []
        if isinstance(ids, str):
            ids = [x.strip() for x in ids.split(",") if x.strip()]
        slug = (a.get("slug") or "").strip()
        if not text:
            angle_problems.append(f"angles[{i}]: name the angle in one line")
        if a.get("change") not in ANGLE_CHANGES:
            angle_problems.append(f"'{name}': 'change' must be one of {sorted(ANGLE_CHANGES)} (a new channel alone is "
                                  "not an angle: same job for the same buyer is still a direct rival)")
        bad = [x for x in ids if x not in ev_by_id and x not in s_by_id]
        if bad:
            angle_problems.append(f"'{name}': unknown ids {bad}")
        if not any(is_lead(x) for x in ids):
            angle_problems.append(f"'{name}' cites no lead from this idea's evidence: a review row quoting a "
                                  "complaint, a demand row, a failure row, an empty_verified search or a 'region gap' row")
        if WEAK_ANGLE.search(text):
            angle_problems.append(f"'{name}' sounds like cheaper, nicer or AI-powered: rivals copy that, so it is "
                                  "not an angle. Change the buyer, segment, job, region or business model")
        out = {"angle": text, "change": a.get("change", ""), "buyer": (a.get("buyer") or "").strip(),
               "evidence": ids, "slug": slug, "verdict": "", "direct_same_buyer": None, "next_test": ""}
        if slug and not pivot_of:
            cdir = ws / "ideas" / slug
            cmeta = read_frontmatter(cdir / "idea.md")[0] if (cdir / "idea.md").exists() else None
            if cmeta is None:
                angle_problems.append(f"'{name}': no idea folder '{slug}'. Create it with "
                                      f"kob.py new <workspace> --pivot-of {idea_dir.name} ...")
            elif str(cmeta.get("pivot_of") or "").strip() != idea_dir.name:
                angle_problems.append(f"'{name}': ideas/{slug}/idea.md needs 'pivot_of: {idea_dir.name}'")
            else:
                c = compute(cdir, ws, today)
                out.update(verdict=c["verdict"], direct_same_buyer=c.get("direct_same_buyer"),
                           next_test=c.get("next_test", ""), warnings=c.get("warnings", []))
                if c["verdict"] == "INCOMPLETE":
                    angle_problems.append(f"angle '{slug}' isn't finished: " + "; ".join(c.get("errors", [])[:2]))
        angles_out.append(out)
    no_angles = check.get("no_angles") or {}
    if not isinstance(no_angles, dict):
        errors.append("check.json 'no_angles' must be an object: {\"why\": \"...\", \"tried\": [\"S12\", \"S13\"]}")
        no_angles = {}
    need_angles = verdict in ("CROWDED", "PIVOT") and not pivot_of
    if need_angles:
        # Rivals prove people pay. What their customers still complain about is where the room is.
        if pain_cells:
            errors.append(f"{verdict}: look for the pains customers still have with the rivals. Search reviews, app "
                          "store comments, forums and social posts about the main rivals, in each language, and log "
                          "them with layer 'pain'. Missing: " + ", ".join(pain_cells))
        no_pains = (check.get("no_pains") or "").strip() if isinstance(check.get("no_pains"), str) else ""
        if pain_problems:
            errors.extend(pain_problems)
        elif not pains_out and not no_pains:
            errors.append(f"{verdict}: list the pains in check.json 'pains': each one a complaint that keeps coming "
                          "up, in the customers' words, citing the review or demand rows that quote it. If the pain "
                          "searches found none, say so in 'no_pains'")
        elif pains_out and len({r for p in pains_out for r in p["rivals"]}) < 2 and len(direct) >= 2:
            notes.append("every pain comes from one rival's customers: check the others' reviews too")
        want = max(0, int(cfg.get("angles_to_validate", 2) or 0))
        done = [o for o in angles_out if o["verdict"] and o["verdict"] != "INCOMPLETE"]
        tried = [t for t in (no_angles.get("tried") or []) if t in s_by_id]
        if not angles_in:
            if pains_out:
                errors.append(f"{verdict}: turn the pains into angles: list 3 to 5 in check.json 'angles' (a segment, "
                              "buyer, job, region or business model where that pain goes unsolved), citing the "
                              "pain's evidence ids")
            elif (no_angles.get("why") or "").strip() and len(tried) >= 2:
                notes.append("no angles: " + no_angles["why"].strip())
            else:
                errors.append(f"{verdict}: come up with angles. From this idea's own evidence (rivals' review "
                              "complaints, demand rows, failures, empty_verified searches, region gaps), list 3 to 5 "
                              "in check.json 'angles', each a new segment, buyer, job, region or business model. If "
                              "there is truly no lead, fill 'no_angles' with why and 2+ search ids you tried")
        elif angle_problems:
            errors.extend(angle_problems)
        elif len(done) < min(want, len(angles_out)):
            errors.append(f"{verdict}: validate the {min(want, len(angles_out))} strongest angles: for each, run "
                          f"kob.py new <workspace> --pivot-of {idea_dir.name} --title ... --buyer ..., do the full "
                          "check on it, and put its folder name in the angle's 'slug'. Validated so far: "
                          f"{len(done)}")
        if want == 0 and angles_in:
            notes.append("angles listed but not validated (config angles_to_validate is 0)")
        pain_ids = {x for p in pains_out for x in p["evidence"]}
        if pain_ids and angles_in and not any(set(o["evidence"]) & pain_ids for o in angles_out):
            notes.append("no angle builds on a listed pain: the pains customers still have are the best leads")
        if errors:
            verdict = "INCOMPLETE"
    elif angle_problems and angles_in:
        notes.extend(angle_problems)
    # Same order as the leaderboard: verdict, then fewer confirmed warnings (tarpit, past failures), then fewer rivals.
    best = sorted((o for o in angles_out if o["verdict"] and o["verdict"] != "INCOMPLETE"),
                  key=lambda o: (TIER[o["verdict"]], len(o.get("warnings") or []), o["direct_same_buyer"] or 0))

    dates = [r.get("checked_on") for r in evidence if r.get("checked_on")]
    checked = check.get("checked_on") or (max(dates) if dates else "")
    stale = False
    try:
        stale = (today - dt.date.fromisoformat(checked)).days > cfg["stale_days"]
    except ValueError:
        pass

    return {
        "slug": idea_dir.name,
        "title": meta.get("title", idea_dir.name),
        "regions": regions,
        "verdict": verdict,
        "confirmed_kill_flags": confirmed_kill,
        "crowded": crowded,
        "market_shape": market_shape,
        "unsupported_kill_flags": unsupported_hard,
        "unknown_kill_flags": unknown_hard,
        "warnings": soft,
        "direct_same_buyer": len(direct),
        "direct_with_traction": len(traction),
        "direct_names": [label(r) for r in direct.values()],
        "direct_rivals": direct_rivals,
        "prelaunch_rivals": prelaunch,
        "platform_native": platform_native,
        "platform_overlap": platform_overlap,
        "coverage": coverage,
        "coverage_missing": missing_cells,
        "failed_searches": failed,
        "wedge": wedge.get("segment", "") if wedge_ok else "",
        "no_wedge_reason": "" if wedge_ok else (wedge.get("why_unserved") or ""),
        "founder_resources": "known" if founder_known else ("unknown" if founder_text else "missing"),
        "open_questions": open_q,
        "questions_for_user": questions_for_user,
        "todo": [causes[k] for k in unresolved],
        "edge": edge_claim if edge_ok else "",
        "next_test": next_test,
        "classification_rule": check.get("classification_rule", ""),
        "pivot_of": pivot_of,
        "pains": pains_out,
        "angles": angles_out,
        "best_angle": best[0]["slug"] if best else "",
        "checked_on": checked,
        "stale": stale,
        "errors": errors,
        "notes": notes,
        "flags": flags,
    }


def cmd_init(a):
    ws = Path(a.workspace)
    (ws / "ideas").mkdir(parents=True, exist_ok=True)
    (ws / "regions").mkdir(exist_ok=True)
    cfg = ws / "config.json"
    if not cfg.exists():
        data = dict(DEFAULT_CONFIG)
        data["founder"] = {"skills": [], "assets": [], "rules": ["Products, not done-for-you client labour"]}
        cfg.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"workspace": str(ws), "config": str(cfg)}))


def cmd_new(a):
    ws = Path(a.workspace)
    slug = a.slug or slugify(a.title)
    d = ws / "ideas" / slug
    if d.exists():
        print(json.dumps({"exists": str(d)}))
        return
    parent = None
    if getattr(a, "pivot_of", ""):
        parent = ws / "ideas" / a.pivot_of
        if not (parent / "idea.md").exists():
            print(json.dumps({"error": f"no idea '{a.pivot_of}' in {ws / 'ideas'}"}))
            return 2
    a.regions_from_parent = a.regions is None and parent is not None
    if a.regions is None:
        a.regions = ", ".join(read_frontmatter(parent / "idea.md")[0].get("regions") or []) if parent else "global"
    d.mkdir(parents=True)
    regions = [r.strip() for r in a.regions.split(",") if r.strip()]
    tpl = (SKILL_DIR / "templates" / "idea.md").read_text(encoding="utf-8")
    tpl = (tpl.replace("{{title}}", a.title.replace('"', "'")).replace("{{slug}}", slug)
              .replace("{{regions}}", ", ".join(regions)).replace("{{buyer}}", a.buyer or "")
              .replace("{{created}}", local_today(load_config(ws)).isoformat()))
    if parent:
        # Same founder, so their stated resources carry over. Reach to this angle's buyer is never assumed.
        tpl = tpl.replace("pivot_of:\n", f"pivot_of: {a.pivot_of}\n", 1)
        langs = read_frontmatter(parent / "idea.md")[0].get("languages") or []
        if langs and a.regions_from_parent:
            tpl = tpl.replace("languages: []\n", f"languages: [{', '.join(langs)}]\n", 1)
        said = section_text(parent / "idea.md", "Founder resources")
        if not said or said.lower().startswith("unknown"):
            block = "Unknown (not provided)"
        else:
            block = (f"Copied from {a.pivot_of}:\n{said}\n"
                     f"Reach to this angle's buyer ({a.buyer or 'see buyer'}): Unknown (not provided)")
        tpl = re.sub(r"(## Founder resources\n<!--.*?-->\n)", lambda m: m.group(1) + block + "\n", tpl,
                     count=1, flags=re.S)
    (d / "idea.md").write_text(tpl, encoding="utf-8")
    for name, cols in (("evidence.csv", EVIDENCE_COLS), ("searches.csv", SEARCH_COLS)):
        with (d / name).open("w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow(cols)
    (d / "check.json").write_text((SKILL_DIR / "templates" / "check.json").read_text(encoding="utf-8"), encoding="utf-8")
    print(json.dumps({"created": str(d)}))


def set_status(idea_dir, verdict):
    """Mirror the computed verdict into idea.md frontmatter (status: kill/pivot/...)."""
    p = Path(idea_dir) / "idea.md"
    if not p.exists():
        return
    text = p.read_text(encoding="utf-8")
    end = text.find("\n---", 3) if text.startswith("---") else -1
    if end == -1:
        return
    head, rest = text[:end], text[end:]
    new_head, n = re.subn(r"(?m)^status:.*$", f"status: {verdict.lower()}", head)
    if n:
        p.write_text(new_head + rest, encoding="utf-8")


def cmd_verdict(a):
    d = Path(a.idea_dir).resolve()
    res = compute(d, a.workspace)
    if not a.check:
        (d / "verdict.json").write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        set_status(d, res["verdict"])
    print(json.dumps({k: v for k, v in res.items() if k != "flags"}, indent=2, ensure_ascii=False))
    return 0 if res["verdict"] != "INCOMPLETE" else 2


def cmd_board(a):
    ws = Path(a.workspace).resolve()
    rows = []
    for d in sorted((ws / "ideas").glob("*/")):
        if (d / "idea.md").exists():
            r = compute(d, ws)
            (d / "verdict.json").write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            set_status(d, r["verdict"])
            rows.append(r)
    # Within a tier, an evidenced founder edge ranks first; it never changes the verdict itself.
    rows.sort(key=lambda r: (TIER[r["verdict"]], 0 if r.get("edge") else 1, r.get("direct_same_buyer", 0),
                             len(r.get("warnings", [])), r["title"].lower()))
    today = local_today(load_config(ws)).isoformat()
    out = ["# Idea leaderboard", "",
           f"Generated {today} by kill-or-build. Verdicts are computed from each idea's evidence files.", "",
           "| # | Idea | Verdict | Regions | Direct rivals (same buyer) | Already in a platform | Warnings | Why / wedge | Checked |",
           "|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        v = r["verdict"]
        if v in ("KILL", "PIVOT", "CROWDED"):
            why = ", ".join(r["confirmed_kill_flags"] + (["crowded"] if r.get("crowded") else []))
            if r.get("market_shape"):
                why += f" ({r['market_shape']})"
            if r.get("edge"):
                why += f"; edge: {r['edge']}"
            checked_angles = [a for a in r.get("angles") or [] if a.get("verdict")]
            if checked_angles:
                why += "; angles: " + ", ".join(f"{a['slug']} {a['verdict']}" for a in checked_angles)
            pains = sorted(r.get("pains") or [], key=lambda p: not p.get("shared"))
            if pains:
                why += f"; top pain: {pains[0]['pain'][:90]}"
            if r.get("next_test") and v in ("CROWDED", "PIVOT"):
                why += f"; next test: {r['next_test']}"
            if r["wedge"]:
                why += f"; wedge: {r['wedge']}"
            elif r.get("no_wedge_reason"):
                why += f"; no wedge: {r['no_wedge_reason']}"
        elif v == "UNKNOWN":
            qs = r.get("open_questions") or []
            why = "open: " + " / ".join(("ask you: " if q["type"] == "ask_user" else "not public: ") + q["question"]
                                        for q in qs) if qs else "; ".join(filter(None, [
                "unsupported: " + ", ".join(r["unsupported_kill_flags"]) if r["unsupported_kill_flags"] else "",
                "unknown: " + ", ".join(r["unknown_kill_flags"]) if r["unknown_kill_flags"] else "",
                "coverage: " + ", ".join(r["coverage_missing"]) if r["coverage_missing"] else ""]))
        elif v == "INCOMPLETE":
            why = "; ".join(r["errors"][:2])
        else:
            why = "no kill flag confirmed"
        names = r.get("direct_names", [])
        rivals = f"{len(names)}" + (f" ({', '.join(names[:3])}{'…' if len(names) > 3 else ''})" if names else "")
        def first(items, n=2):
            return ", ".join(items[:n]) + (f" +{len(items) - n} more" if len(items) > n else "")
        plat = first(r.get("platform_native", [])) or "-"
        if r.get("platform_overlap"):
            plat += f" · partial: {first(r['platform_overlap'])}"
        warn = ", ".join(r.get("warnings", [])) or "-"
        if any("draft" in n for n in r.get("notes", [])):
            warn += " · draft region pack"
        if r.get("founder_resources") == "unknown":
            warn += " · founder resources unknown"
        if r.get("questions_for_user"):
            warn += f" · {len(r['questions_for_user'])} question(s) for you"
        checked = r.get("checked_on", "") + (" ⚠ stale" if r.get("stale") else "")
        if r.get("pivot_of"):
            why = f"angle of {r['pivot_of']}; {why}"
        why = why.replace("|", "/")
        if len(why) > 320:
            why = why[:317] + "..."
        out.append(f"| {i} | [{r['title']}](ideas/{r['slug']}/idea.md) | **{v}** | {', '.join(r.get('regions', []))} | "
                   f"{rivals} | {plat} | {warn} | {why} | {checked} |")
    out += ["", "Order: SURVIVES, PIVOT, CROWDED, UNKNOWN, KILL, INCOMPLETE; then ideas with an evidenced founder edge, "
            "then fewer direct rivals, then fewer warnings.",
            "SURVIVES means no kill flag was confirmed. It is not a GO: it earns deep validation and customer conversations.",
            "CROWDED means buyers already pay rivals for this. Not dead: it only works with an edge, and the next test "
            "says how to find out cheaply. Its angles (new segments, buyers, jobs, regions or models found in its "
            "evidence) are checked as their own ideas and marked 'angle of'."]
    (ws / "LEADERBOARD.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


def next_id(rows, prefix):
    nums = [int(m.group(1)) for r in rows for m in [re.fullmatch(prefix + r"(\d+)", r.get("id", ""))] if m]
    return f"{prefix}{max(nums, default=0) + 1}"


ENUMS = {"searches.csv": {"status": SEARCH_STATUSES, "layer": LAYERS, "tool": TOOLS},
         "evidence.csv": {"kind": KINDS, "same_buyer": SAME_BUYER, "stage": STAGES}}
REQUIRED_ENUMS = {"status", "layer", "tool", "kind"}


def row_problems(name, row):
    """Bad values in enum columns, caught when the row is written instead of at verdict time."""
    out = []
    for col, allowed in ENUMS[name].items():
        v = row.get(col, "")
        if (v or col in REQUIRED_ENUMS) and v not in allowed:
            out.append(f"{col} '{v}' not in {sorted(allowed)}")
    return out


def write_csv(p, cols, rows):
    tmp = p.with_name(p.name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    tmp.replace(p)


def cmd_edit(a):
    """Change fields of an existing row: kob.py edit <idea_dir> E12 kind=adjacent same_buyer=no"""
    d = Path(a.idea_dir)
    name, cols = (("searches.csv", SEARCH_COLS) if a.row_id.upper().startswith("S")
                  else ("evidence.csv", EVIDENCE_COLS))
    p = d / name
    rows = read_csv(p) if p.exists() else []
    hit = [r for r in rows if r.get("id") == a.row_id]
    if not hit:
        print(json.dumps({"error": f"no row {a.row_id} in {name}"}))
        return 1
    changes = {}
    for pair in a.changes:
        k, sep, v = pair.partition("=")
        k = k.strip().replace("-", "_")
        if not sep or k not in cols or k == "id":
            fields = [c for c in cols if c != "id"]
            print(json.dumps({"error": f"bad change '{pair}': use field=value, one of {fields}"}))
            return 1
        changes[k] = v
    new = dict(hit[0], **changes)
    bad = row_problems(name, new)
    if bad:
        print(json.dumps({"error": f"{a.row_id}: " + "; ".join(bad) + ". Nothing was written"}))
        return 1
    write_csv(p, cols, [new if r is hit[0] else r for r in rows])
    print(json.dumps({"edited": a.row_id, "file": name, "changes": changes}))
    return 0


def cmd_log(a):
    """Append one row to searches.csv or evidence.csv with the csv module (safe quoting, consistent line endings)."""
    d = Path(a.idea_dir)
    name, cols, prefix = (("searches.csv", SEARCH_COLS, "S") if a.cmd == "log-search"
                          else ("evidence.csv", EVIDENCE_COLS, "E"))
    p = d / name
    if not p.exists():
        print(json.dumps({"error": f"{p} not found; run `kob.py new` first"}))
        return 1
    row = {c: (getattr(a, c, None) or "") for c in cols}
    if name == "evidence.csv" and not row["checked_on"]:
        row["checked_on"] = local_today(load_config(d.resolve().parent.parent)).isoformat()
    row["id"] = row["id"] or next_id(read_csv(p), prefix)
    if row["id"] in {r.get("id") for r in read_csv(p)}:
        print(json.dumps({"error": f"id {row['id']} already exists in {name}"}))
        return 1
    bad = row_problems(name, row)
    if bad:
        print(json.dumps({"error": "; ".join(bad) + ". Nothing was written"}))
        return 1
    with p.open("a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerow([row[c] for c in cols])
    print(json.dumps({"logged": row["id"], "file": name}))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init"); s.add_argument("workspace"); s.set_defaults(fn=cmd_init)
    s = sub.add_parser("new"); s.add_argument("workspace"); s.add_argument("--title", required=True)
    s.add_argument("--regions", default=None, help="extra region codes, comma-separated (default: global, "
                   "or the parent's regions with --pivot-of)")
    s.add_argument("--buyer", default=""); s.add_argument("--slug", default="")
    s.add_argument("--pivot-of", dest="pivot_of", default="",
                   help="folder name of the crowded idea this angle came from; copies its founder resources")
    s.set_defaults(fn=cmd_new)
    s = sub.add_parser("verdict"); s.add_argument("idea_dir"); s.add_argument("--workspace", default=None)
    s.add_argument("--check", action="store_true",
                   help="read-only: print the result without writing verdict.json or idea.md status")
    s.set_defaults(fn=cmd_verdict)
    s = sub.add_parser("board"); s.add_argument("workspace"); s.set_defaults(fn=cmd_board)
    for cmd, cols in (("log-search", SEARCH_COLS), ("log-evidence", EVIDENCE_COLS)):
        s = sub.add_parser(cmd, help="append one row; the id is assigned if omitted")
        s.add_argument("idea_dir")
        for c in cols:
            s.add_argument("--" + c.replace("_", "-"), dest=c, default="")
        s.set_defaults(fn=cmd_log)
    s = sub.add_parser("edit", help="change fields of an existing row, e.g. edit <idea_dir> S4 results_kept=3")
    s.add_argument("idea_dir"); s.add_argument("row_id"); s.add_argument("changes", nargs="+")
    s.set_defaults(fn=cmd_edit)
    a = p.parse_args(argv)
    return a.fn(a) or 0


if __name__ == "__main__":
    sys.exit(main())
