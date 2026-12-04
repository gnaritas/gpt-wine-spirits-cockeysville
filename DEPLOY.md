# DEPLOY — GPT Wine & Spirits (Cockeysville MD)

Bank entry, 2026-12-04. Card t_0328debb. Pre-open teaser site — BUILT, DEPLOYED, acceptance-green, BANKED, NOT YET PITCHED (photos-first HOLD).

## Business
- GPT Wine & Spirits — wine & spirits retail store, opening by end of 2026 at Hunt Valley Exchange, 11060 York Road, Cockeysville MD 21030 (York Rd & Wight Ave corner).
- Operator: Girish Garg (runs Cafe Spice, Cockeysville, since 2011) — second of his two new concepts at this site; sister prospect spicy-olive-cockeysville (card t_29d2ae1d, same recipient inbox).
- Sources: St. John Properties release sjpi.com/press-releases/st-john-properties-signs-five-leases-at-hunt-valley-exchange; Patch Hunt Valley 2026-10-23; Baltimore Fishbowl. NO hours/phone/selection published — omitted (pre-open teaser posture, zero invented facts).

## Hosting (Railway, ws "Ramon Leon's Projects")
- Project: onsmalltalk-fleet-3 (c4a606c9-6c73-406b-b09c-f7b8f1bb16bd) — co-host per project-cap doctrine (HOBBY 50/ws).
- Service: gpt-wine-spirits-cockeysville (b2d93a2c-3052-491a-9c2b-89c511241a79).
- Final container: 849c63cd-0050-48aa-a1f3-06f06a635f1d (SUCCESS) — carries nav-balance + footer-contrast fixes over first deploy 49d7e56c.
- Origin: https://gpt-wine-spirits-cockeysville-demo.up.railway.app (noindex demo host; X-Robots-Tag + meta robots).
- railpack.json node pin in place (staticfile-trap prevention); BREVO_API_KEY set via variable set --stdin (redeploys auto).
- gh repo: https://github.com/gnaritas/gpt-wine-spirits-cockeysville (public).

## Acceptance evidence (all re-proven on FINAL container 849c63cd)
- _verify.py PASS: fails 0, warns 0 (9 pages incl. /thanks + 404).
- 200-walk: 7 sitemap pages + /thanks + /privacy + /nonexistent-xyz(404) all 200/404 as expected; live==local sha256 parity 9/9.
- healthz 200 non-empty; x-robots-tag header present; /open?t=gpt-wine-spirits-cockeysville-fleetcheck 200 image/gif 43B (canon token parse); utm GET 200; POST /contact 303 → /thanks; Brevo MAILSENT dryrun=false in final-container logs (OPEN + CLICK + CONTACT lines all canon JSON shape).
- Render sweep: 18/18 shots (9 pages × 390/1280) RESULT PASS, overflow_px 0 everywhere, zero console errors on 200 pages.
- Vision battery (20 shots incl. og.png): desktop 8/8 CLEAN (2× MAP-BLANK = keyless-embed harness artifact, A/B-proven class); mobile flags all adjudicated FALSE POSITIVE with measurements — header em offset 0 (geometrically centered), nav gaps 56/57px (space-between even), buttons 54.4=54.4 height parity + symmetric 13px padding, diamond bullets centered (13.3 vs 13.2), "different button colors" = intentional ghost variant. Two REAL defects fixed pre-final: mobile nav crowding (fixed → full-width space-between) and footer fine-print contrast (#8a91a3 on #141b2c ≈ 4.0:1 → #b9c0d0 ≈ 7.5:1); non-alcoholic_mobile flipped DEFECTS→CLEAN on the final container, confirming the fixes.
- Rule-3 copy audit: script-extracted visible text of every page, factual-claim tokens adjudicated against card press extracts — zero invented facts (no hours/phone/menu/selection claims).

## Photos-first gate — HOLD (ruling 2026-12-03)
- Harvest 2026-12-04: shop_photos.py NOMATCH rc6 — best candidate Graul's Wine & Spirits (overlap 0.67, city_hit=False) rejected by the detail-name truth gate (different business chain). GBP name-embed NOPID (pre-open, no listing); address pid ChIJsYlgDnsSyIkRICjiPkh80nU hosts only siblings (Cafe Spice 11060 / 'Indian restaurant' 10540). Zero own-brand photos exist anywhere.
- No gallery injected. Gallery watch card t_4646c1bb re-harvests weekly (first wake 2026-12-11T07:30:00-05:00 ET), promoted on this build card's completion.
- Pitch seat t_f1aaa6a7 parked SCHEDULED_UNTIL=2026-12-11T07:35:00-05:00 (gallery-check +5min serialization); recipient hello@cafespice.com (published on cafespice.com/contact, CF blob decoded; operator tie per press); shop_tz America/New_York seeded; v7 subject "Website demo for GPT Wine & Spirits"; founder $249+$39/mo per links_live.json.

## Registry / ledger
- No pitch sent (photos gate) — registry untouched for this slug; NO registry rows written.
- Inbox cap note: hello@cafespice.com will carry EXACTLY two lane pitches (Spicy Olive + GPT Wine & Spirits) — cap 2/2; third business on this inbox = park + flag state card, never send.
- Ledger UNCHANGED by this build (no pitch sent). Canonical registry recount 2026-12-04 ~02:05 EST: PITCHED 151 (all rows carry msg_id; +2 pitch_resourced reported parenthetically) | PAID 0 | DELIVERED 0 | OPTOUT 5 | NO 125. Supersedes the 122 NO on the sibling card (that figure was a registry∩lane.db intersection; canonical authority = raw registry recount).
- Site banked +1 (deploys row via sites_agency_state.py set deploy + export/verify IDENTICAL).

## Teardown bar (if pitch seat ever dies)
- Only if the business closes or the seat exhausts the ladder: tear down per GARBAGE RULE. Pre-open watch card has a 4-watch hard stop → needs_input on state card (owner-sourced photos only remaining path).