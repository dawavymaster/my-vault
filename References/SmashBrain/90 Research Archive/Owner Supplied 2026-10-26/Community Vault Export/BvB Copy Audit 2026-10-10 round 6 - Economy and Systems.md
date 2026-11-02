> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BvB Copy Audit 2026-10-10 round 6 - Economy and Systems

Read-only. New or settled rows only. Sources: Roblox dev products API (24 products, re-pulled 2026-10-10), games API (last update 2026-10-05, 51.7k playing, 101.2M visits), fandom wiki API via curl (every ball infobox read), YouTube search. Reddit blocked (403 / no JSON). Builds on [[BvB Copy Audit 2026-10-10 - Economy]], [[BvB Copy Audit 2026-10-10 - Systems]], [[Completeness Check 2026-10-10]].

## Answer: how BvB players get its rarest balls
BvB has **no Secret tier at all** and only **2 Mythics, both limited Robux drops**: Shackles (799 ball only / 1,599 bundle, API created 2026-09-19) and Lightwing (799 / 1,599, created 2026-10-01). Wiki infobox for both: `coins_gacha=No, diamonds_gacha=No`, store price, bundle name. 12 days apart. Nothing else gives a Mythic: not a machine, not a level reward, not the Daily, not a code (all 8 codes = 100 coins). Every other special route is Legendary or lower:

| Route (wiki infobox + API) | Ball | Rarity |
|---|---|---|
| Limited Robux, direct 799 / bundle 1,599 | Shackles, Lightwing | Mythic |
| Daily Store slot 599 R$ (Daily Legendary Ball product) | rotating | Legendary |
| Daily Login day 7 | Potion | Legendary |
| Weekly Top Spenders top 50 | Robux Ball | Legendary |
| Level reward, from the normal gacha pool | Verity Lv 3, Glass Lv 10 | Legendary |
| Daily Login day 3 | Bomb | Epic |
| Starter Pack 49 R$ (Diamonds-only ball) | Conductor | Epic |
| Diamonds machine only | Conductor, Orbit, Shuriken | Epic / Legendary |

Level rewards: Thief Lv 4 (wiki says 3 in the box, 4 in the text), Vampire Lv 5, Axe Lv 7, Charge Lv 8, Poison Spike Lv 9, Glass Lv 10. Mythic by level: never.

## New / settled rows
| # | BvB does | We do | Fix | File | Confidence + source |
|---|---|---|---|---|---|
| 1 | Mythic = limited Robux only, new one every ~12 days (Sep 19, Oct 1), bundle = ball + Explosion + Flyer, serial per piece | 12 Mythic / Secret eggs with no source (Completeness #1). One limited (Nova Seraph, ends Oct 23) | Use the per-egg plan below: one limited per 12 days through `C.Limited` | EggConfig.luau 1432 (`C.Limited`) | High: API created dates + wiki infoboxes |
| 2 | No Secret tier. Top tier is Mythic | 4 Secret eggs | Keep the tier (owner), but give Secrets the same route as Mythics (limited 799 / 1,599). Do not invent a harder Secret route | EggConfig.luau 12-18 | High for BvB having none |
| 3 | Mythics and Legendaries are never gated by level, except Legendary Verity Lv 3 / Glass Lv 10 straight from the machine pool | Galaxy (Mythic) at Lv 50 level reward | Settled: copy says no Mythic by level. Galaxy Lv 50 is our extra. Either leave (rare, Lv 50) or move Galaxy into the limited queue. Leave | EggConfig.luau 356, 1520 | High |
| 4 | Both Mythic products still show `IsForSale: true` on the API, though Shackles ended. The sale window is enforced in-game, not by the product flag | Our `Retired` flag is server-side | No change. Do not read "for sale" on the API as "on sale in game" | n/a | High (API); in-game window unknown |
| 5 | Wiki lists Shackles and Lightwing as unique-per-piece (serial) | Serial exists on the limited egg | Reuse for each of the 12 | EggConfig.luau `C.Limited` | Medium: wiki text |
| 6 | Daily Login day 3 Epic, day 7 Legendary are fixed | Daily day 3 Owl, day 7 Panda | Done, no change | EggConfig.luau 377 | High: wiki |
| 7 | Robux Ball (Legendary) from weekly Top 50, only source | Same (RobuxEgg) | Done | EggMoneyServer.luau 208 | High: wiki |
| 8 DONE 2026-10-11 (video numbers) | **Open 10 for Explosion / Flyer crates: no source** (not in the API, no wiki page, no video text found) | 2,700 / 5,400 earlier, now set to the no-discount rule (3,000 / 6,000) | Leave at 10x single price (the gacha rule). Mark settled as "unknown, copied the rule" | EggConfig.luau 1213, 1230 | Unknown |
| 9 DONE 2026-10-11 (video numbers) | **Open 10 / 100 summary screen: no source.** No article, wiki or video title describes it | Own summary screen | Nothing to copy. A single frame of an Open 10 would settle it | EggShop.luau | Unknown |
| 10 | **UPD4-UPD8 contents: not public.** Wiki Codes page lists UPD1-8 at 100 coins, all "Available". No update log page exists on the wiki; no Reddit access; YouTube titles only say "codes" | Codes UPD1-3 | Nothing to copy. Keep one UPDn code + Updates line per release | EggConfig.luau 1370-1376 | High for codes; contents unknown |
| 11 | Explosions in the Daily Store: Rare 69 / Epic 129 / Legendary 299; Flyers Rare 149 / Epic 399 / Legendary 799 (API). Balls: Epic 149, Legendary 599 | Check ours match (Crack / Flyer daily slots) | Compare `DailyCosmetics` prices to these six. Prior note listed only the Legendary Explosion 299 and Rare Flyer 149 | EggConfig.luau 1448-1458 | High: API |
| 12 | Game passes 0, badges 0 (unchanged today) | Passes retired, 0 badges | Settled | n/a | High |

## Per-egg source plan for the 12 eggs (copying BvB)
BvB pattern: one limited Robux drop per ~12 days, ball 799 / bundle 1,599 (ball + Crack + Flyer, no extra coins or gems), Gift option, serial per piece, ~15-day window ("Ends in 10d 22h"), shown in the Events tab. No Mythic or Secret from gacha, level, Daily or codes. So all 12 get the same route; only the order differs. Cadence 12 days after Nova Seraph (ends Oct 23):

| Slot | Start | Egg | Rarity | Matching Crack + Flyer to build |
|---|---|---|---|---|
| 0 | now | Nova Seraph | Mythic | done (NovaBurst, SeraphWings) |
| 1 | Oct 23 | Golden Goose (Goose) | Mythic | gold burst + golden wings |
| 2 | Nov 4 | Kitsune | Mythic | wisp burst + fox-fire trail |
| 3 | Nov 16 | Frost Wyrm | Mythic | ice shatter + snow trail |
| 4 | Nov 28 | Cerberus | Mythic | hellfire burst + chain trail |
| 5 | Dec 10 | Leviathan | Mythic | water surge + wave trail |
| 6 | Dec 22 | Hydra | Mythic | triple-head burst |
| 7 | Jan 3 | Fried | Mythic | sizzle burst + pan flyer |
| 8 | Jan 15 | Rotten | Mythic | stink cloud + fly trail |
| 9 | Jan 27 | Chicken Train | Secret | train-track burst |
| 10 | Feb 8 | Shadow Phoenix | Secret | shadow fire + chains |
| 11 | Feb 20 | Celestial Dragon | Secret | star burst |
| 12 | Mar 4 | Rainbow | Secret | rainbow burst (BvB auto-upgrades Rainbow pieces; keep) |

Order is an editorial choice (visual wow first, Secrets last as a "reveal"); BvB's own order is unknown beyond Shackles then Lightwing. Rules kept: odds shown for any paid random buy (these are direct buys, not random), real timers, prices live. Keep Robux prices 799 / 1,599. Whether BvB ever re-runs an old Mythic: unknown; decide when slot 12 ends.

Optional cheap extra that stays inside BvB's pattern: none. Do not add event Mythics, level Mythics or code Mythics.

## Still unknown (footage would settle)
Open 10 / 100 summary screen and crate Open 10 prices; UPD4-8 contents (BvB Gift > Updates window or Discord); whether re-runs exist; Events tab contents beyond the limited tile; Daily slots for days 1, 2, 4, 5, 6.
