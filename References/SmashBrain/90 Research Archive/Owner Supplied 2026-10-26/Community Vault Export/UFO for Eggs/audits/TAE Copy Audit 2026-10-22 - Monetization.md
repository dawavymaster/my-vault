> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: monetization
seat: auditor (read-only, no code edited)
updated: 2026-10-22
---
# TAE Copy Audit 2026-10-22 - Monetization

Sources: `Revenue Scan 2026-10-22.md`, `references/Throw-an-Egg-Look.md`, `Throw-an-Egg-UI.md`, `Steal-An-Egg-Look.md`, DECISIONS (2026-10-16/17/18/22 rulings), code (UfoConfig / UfoShop / UfoHud / UfoServer), screenshots V92_Shop, V93_shop_featured, V93_event_strip, V95_18_shop_first_view_robux. No newer shop screenshot than V95_18 exists (V96 set has none) = UNKNOWN for the current shop.
Evidence caveat: TAE prices are not publicly verified (Revenue Scan); TAE rows below come from the owner's own video frames and the reference notes (VERIFIED from frames there), not from live play now.
Respected rulings: Egg Pass and Trails shop REJECTED; no escapes/speed/zone sales; no fake urgency; prices read live.

## Ranked rows
| # | Reference does | We do | Fix | file:line | Fits? | Confidence + source |
|---|---|---|---|---|---|---|
| 1 | TAE/SAE shop only shows what can be bought now | Four owner-approved products are not live: PassBundle Id 0, WeeklySkin Id 0 (both hidden, never prompted). Event Egg has a real-looking Id (3720444029) although its own comment says "Id = 0 until the owner OKs"; the scan said the tile showed "Coming soon". Whether that product exists in Creator Hub is not checked | Owner creates PassBundle + WeeklySkin in Creator Hub (after seeing icons); confirm EventEgg Id is real or reset to 0; fix the stale comment. Until then V93_shop_featured is a Studio preview, not shipped | UfoConfig.luau:160, 218, 1651-1653 | Yes | VERIFIED in code; Hub state UNKNOWN |
| 2 | TAE rotating offer (X2 / Starter / Pro) is ONE tap then the Roblox prompt | HUD chip tap = U.buy = Roblox prompt (VERIFIED code); this matches. But FirstCash chip (first in rotation) opens the Shop at Cash instead of buying: tap, find card, tap, confirm = 3 taps vs 2 | Keep (owner/lead ruled it), but have the Shop scroll to and pulse the Cash1 card with its "FIRST BUY +50%" tag so the 3rd step is not a search. Alternative: chip buys Cash1 directly | UfoHud.luau:454-460; UfoShop.luau:803 | Yes | VERIFIED code, not Play-tested |
| 3 | TAE "STARTER PACK / PRO PACK x VALUE" chips are loud but plain | Chips say "3X VALUE!!!" (Starter 49 R$) and "5X VALUE!!!" (Pro 99 R$). No in-game maths backs the number: Starter = Rare Golden Hare + 25 min x2 Cash + 5,000 Cash + trail + 1 spin; Pro = Epic Rainbow Honkling + 60 min x2 + 60 min income + skin + 3 spins. Honesty risk for kids | Either show the real sum in the pack card (what each part costs alone, from existing products, e.g. 25 min x2 Cash is 9 R$ per 15 min) and keep the tag only if true, or change the sub line to "WHAT'S INSIDE" / "BEST FIRST BUY". Copying TAE wording is not a defence if the number is false | UfoHud.luau:493-497 (OFFER_LOOK); UfoConfig.luau:1686-1687 | Fix, TAE wording stays only if true | VERIFIED wording (V93 screenshot); value maths UNVERIFIED |
| 4 | Limited cosmetic = real scarcity in BvB | Weekly skin banner says "FEATURED - THIS WEEK ONLY", a LIMITED ribbon, "Leaves in 2d 21h - yours forever". Timer is real (C.weeklyLeft). But the rotation is `ORDER[(week % #ORDER)+1]` so every skin comes back every N weeks | Say it honestly: "Back in N weeks" under the timer, or drop the LIMITED ribbon and keep "Leaves in ...". "Yours forever" is true and good | UfoShop.luau:523-544; UfoConfig.luau:327-330 | Yes | VERIFIED (code + V93_shop_featured) |
| 5 | TAE Shop = ONE vertical list, items in fixed sections; SAE Shop = same, PASSES section top | Matches: one scroll, sections Exclusives / Gamepasses / Booster Packs / Cash. First view in V95_18 is Server Luck (33 R$, paid random, odds card shown, honest) with Weekly skin + Pass Bundle slotted above it when their Ids exist. Good. Gaps: no Gift hint beyond the purple header button; Booster Packs section holds Starter/Pro/Event Egg/boosters in one long run | Order the Shop top to bottom: Weekly skin, Pass Bundle (top card of Gamepasses, hidden once all 3 owned, VERIFIED code), Event Egg only while an event is live, then Starter. Hide the Event Egg header when no event | UfoShop.lua:885 (SECTIONS), 523, 622 | Yes | VERIFIED code; layout in Play UNKNOWN |
| 6 | SAE: Robux "Instant Hatch" offer pops on the FIRST egg; TAE Welcome-back shows a Robux x3 offer | Hatch Now is sold (3-25 R$) and X2 Hatch chip appears while an egg grows (UfoHud:507). No first-egg Hatch Now popup was found. Welcome-back x3 offline offer exists (UfoPlot.luau:1111) | Do NOT add a popup: the owner removed pop-ups and kids are on a 15 s first hatch (Common hatch is 8 s now, so a skip is worth nothing). Keep the X2 Hatch chip only after the first hatch; first Hatch Now button shown only on eggs with at least 60 s left | UfoHud.luau:507; UfoServer.luau:1380-1420 | Partly (TAE yes, our hatch is too fast) | Timing UNKNOWN (no frame of the first-egg moment) |
| 7 | TAE prompt timing: offers off during tutorial, Starter appears after the first win | Offers hidden until tutorial done (VERIFIED UfoHud.luau:469); Starter after first hatch inside a real 24 h window; Pro after first rebirth; sound pulse only on first appearance, rotation quiet. Egg storage full is refused BEFORE the prompt so no paid dead-end (VERIFIED UfoServer:1411). This is better than the reference | Keep. One gap: the Shop shows Pro Pack as soon as the Starter window ends (`not starterLive`), while the HUD chip waits for the first rebirth. Pick one rule | UfoShop.luau:707; UfoHud.luau:500-506 | Yes | VERIFIED code |
| 8 | Kid-safety | Paid random shows odds and is hidden or swapped for non-random rewards for restricted players (Server Luck, wheel spins, Starter/Pro spins, Event Egg). Prompts come from the server, nothing sells escapes, speed or zones. Concern: purple "Gift" is the biggest header button and Robux amounts appear in 36 px lime on the chip. | Keep the rules. Ask the lead to add a one-line "Ask a parent first" under the header only if the owner wants it (not found in TAE frames, so not copied). Add "Pass Bundle" strike-through sum only as the TRUE total (447) - already so | UfoShop.luau:158, 477-483; UfoServer.luau:1405-1410 | Yes | VERIFIED code |
| 9 | Strike-through prices (not in TAE or SAE frames) | Pass Bundle card prints `<s>447 R$</s>` (true sum of three passes) | Fine because the sum is real and the cheapest approved bundle price is 349. Keep only while it stays the true sum if a pass price changes (prices are read live, ValueOf is a fixed number) | UfoConfig.luau:161; UfoShop.luau:622 | Yes with caution | VERIFIED code; stale-number risk |

## Not found / UNKNOWN
- Event Egg tile in Play (live event) and the Weekly skin with a real Id: UNKNOWN.
- Per-item Roblox prompt text (name + price): never opened (Monetization QA 2026-10-18 is partial).
- TAE's own prices and SAE's current offers: not verified in this run.
- "Next event in 13:25" visible in V95_18 although the owner removed the next-event timer: out of scope, check in the Hud audit.

## Fix table by file ownership
| Group (owner file) | Rows | Change |
|---|---|---|
| UfoHud.luau (HUD / offers) | 2, 3, 7 | scroll-to-Cash after FirstCash chip; tag text honesty for Starter / Pro; Pro rule one place |
| UfoShop.luau (client shop) | 2, 4, 5, 6, 7 | highlight Cash card, "back in N weeks" line, hide Event Egg header when no event, first Hatch Now only for eggs with long timers, Pro rule |
| UfoConfig.luau (config) | 1, 3, 4, 9 | EventEgg Id comment/Id, OFFER sub text data, ValueOf kept true |
| UfoServer.luau / UfoEventServer.luau | none | nothing to change; row 6/8 behaviours verified |
| Owner (Creator Hub, not code) | 1 | create PassBundle + WeeklySkin after seeing icons; confirm EventEgg product |
