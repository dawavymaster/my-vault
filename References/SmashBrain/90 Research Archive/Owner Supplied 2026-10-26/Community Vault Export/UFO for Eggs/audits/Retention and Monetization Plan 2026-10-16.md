> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: plan
updated: 2026-10-16
status: DESIGN ONLY - nothing built, created on Roblox or sold without the owner
tags: [ufo-for-eggs, retention, monetization, analytics, ptr, design]
---
# Retention + Monetization + PTR plan (2026-10-16)
Read-only design. Sources: MTH Ball Knowledge, Design Rules (Prices, Catch a Crab, Build a Nest, Managed pricing), Throw an Egg Research (TAE), Steal An Egg Research (SAE), Clone to Steal Eggs Research (CTSE), [[MASTER_DIGEST]] + MASTER_PROMPT_FULL Parts 26-29 (lines 2219-2412), [[audits/TAE Copy Audit 2026-10-16 - Economy and Systems]], `Growth/Thumbnails and Icons.md`, code `.tools\UFOForEggs\` (UfoConfig, UfoServer, UfoRewardsServer, UfoSocialServer, UfoPlotServer, UfoRunServer).
Labels: every number below is ASSUMED (design), every "exists" claim is VERIFIED by code read (file:line) unless marked.

## 0. What exists today (code read)
| system | where | state |
|---|---|---|
| Daily 7-day (streak restarts after a missed day, VIP x2, day-7 Item), playtime Gifts (session minutes, up to 120), 3 daily Quests + bonus | UfoRewardsServer.luau, C.Daily/Gifts/Quests (UfoConfig:44-66) | installed, `C.Features.Rewards = false`; tables still TEMPLATE (Coins/Gems/ItemF); quests count Play/Win/Roll and NO game plug-in calls `F.questAdd` (unwinnable) |
| Codes, Online track, Group, Invite, Updates, stat boards + Spender boards | UfoSocialServer.luau, C.Codes..C.Leaderboards (UfoConfig:153-187) | `Features.Social = false`; rewards pay Gems (Gems off); boards Coins + Level; no `World.Leaderboards` built |
| Passes VIP/Coins2x/Luck2x, Products Gems1-5/Starter 36/Deal 15/ServerLuck/Store4/Gift* | UfoConfig:116-135 | all Id 0, template contents |
| Receipts, gifting, PolicyService (`noRandom`), `F.productKinds`, `F.luck`, `F.coinMult`, `F.funnel`, `F.onb`, `F.custom`, `F.econ` | UfoServer.luau:66, 178-223, 424-576, 632 | working core; `F.luck` not passed to the egg roll, `F.coinMult` not applied to pen income (audit C9) |
| Onboarding funnel | UfoPlotServer.luau:45 `F.ONB = Joined, FirstTrain, FirstLaunch, FirstEgg, FirstHatch` | 5 steps (Part 27.2 wants 10) |
| Skip-hatch seam | UfoPlotServer.luau:574-576 `F.skipHatch`, Grow All button hidden until `C.Products.GrowAll` | ready, no product |
| Offline income, Index (per-species reward + CLAIM ALL), Active slots, Pen cells, Sell, Growing panel | UfoPlotServer / UfoPlot / UfoIndex | built, offline capped 2 h x 25 % |
| Badges | none (no BadgeService code) | - |

Gate rules that apply: Part 28 retention = after the slice gate + owner OK per group; Part 29 monetization = Phase 8 + owner approves the product list; Part 26.3 = no shop / popups / like-group asks in the first session; 29.1 = never prompt during a run; never sell escapes, never paywall zones.

## 1. Retention plan - each item framed as "unfinished business"
Order = switch-on order. "Prep now" = data + hooks with the Feature flag still OFF (no player-visible change).

| # | system | shape (copied from) | reward (our numbers, ASSUMED) | unfinished business it leaves | when |
|---|---|---|---|---|---|
| R1 | Next-goal readability | SAE gate sign + CTSE zone card | world sign at each zone start "MOSSY HOLLOW - Need 2.5K Thrust" (C.ZONES NeedThrust/RecFlight), zone-entry title, TAE "NEW BEST! 812m" + `d.BestDist` | the next gate number is always on screen; "beat 812m" | prep + build NOW (core loop, not gated) |
| R2 | Offline /day | TAE "You make $X Offline A Day!" banner | cap 24 h, RATE lowered so a full day ~= 2-3 h of live income; banner over MY plot | "come back tomorrow, $X is waiting" | NOW (Part 28 #1 is already built; this is a retune) |
| R3 | Index milestones | TAE "Collect 25 for +25 % Money" | per zone: 3/7 found -> +5 % income, 7/7 -> +10 % + zone badge on the tab; global 10/20/35 found -> +5/+10/+20 % | "4/7 in Mossy Hollow" with silhouettes of the missing 3 | prep NOW, show after owner OK (it is progression, low risk) |
| R4 | Daily 7-day | template + Catch a Crab rule (missed day = Day 1) | d1 5 min of income, d2 x2 Thrust 15 min, d3 Farm Rare egg, d4 15 min of income, d5 Golden egg from your best zone, d6 Grow All token, **d7 exclusive UFO skin "Moonbeam Saucer"** (cosmetic, never sold, shown from day 1 on the DAILY card) | the Day-7 skin is visible from day 1 | after owner OK (Features.Rewards) |
| R5 | Playtime gifts (session, to 2 h) | TAE/CTSE grid, Build a Nest card window, purple gift icon | 2/5/10/15/25/40/60/90/120 min: income-minutes, x2 Thrust 10 min, Farm Uncommon egg, x2 Cash 10 min, Forest egg, Golden egg (best zone), Grow All token, Rare+ egg (best zone), **last card exclusive animal "Beamling"** (new Exclusive species, Rare-tier income of your best zone, model needed) | the 2 h exclusive pet + "Leaving resets progress!" (CTSE text, honest) | after owner OK |
| R6 | Daily quests (3/day, UTC) | template; MP 28 examples | pool: Launch 5 times, Get 2 GREAT+ launches, Get 1 PERFECT, Bring home 3 eggs, Bring home a Forest+ egg, Hatch 3 eggs, Train 60 s, Buy 2 upgrades; each = income-minutes or a boost; all 3 = Golden egg | "2/3 done - one more PERFECT for a Golden egg" | hooks NOW, visible after owner OK |
| R7 | Codes | template (case-insensitive) | WELCOME = 5 min income + x2 Thrust 10 min; RELEASE = Golden Farm egg; one code per update in What's New | new code each update | after owner OK (Social) |
| R8 | Leaderboards | owner titles style "TOP CASH/S", TAE Top Rebirths | TOP CASH/S, FURTHEST LAUNCH (BestDist, "m"), later TOP REBIRTHS; spender boards behind spawn | see players far ahead (MTH: "let me see players far ahead of me") | after owner OK; build World.Leaderboards now |
| R9 | Badges | TAE 3 badges | Welcome, First Legendary, First Secret (owner question Q3: standing rule = one badge) | "Got a Secret!" is rare (TAE godly 25 %) | owner creates them |
| R10 | Rebirth "Warp" | TAE rebirth (need Power x2 each, cash x1 -> x1.5 .. x6.5, resets speed/money/weights, Skip Rebirth 1-7) | need: reached Stomp Valley + Thrust >= 2 x Dino NeedThrust, then x2 per rebirth; reward cash x1.5, +0.5 per rebirth (x6.5 at 11) + Thrust training x1.25 each; resets Cash, Thrust, Flight Speed, trainer levels; keeps animals, Index, UFO tiers, pen, skins; REBIRTH tile with % badge that bounces when ready, REBIRTH! button at the top of the window, no popup/sound (Build a Nest rule) | "Rebirth 73 %" on the tile | after Phase 7 content + economy_sim + owner OK (Part 28 #7) |
| R11 | Events (later) | MP 28 #6 meteor shower | server luck window, never required | "next meteor shower in 12m" | IDEAS_BACKLOG |

Reward scaling: flat Cash breaks between zones, so cash rewards are "N minutes of your income" (min floor $250) - new reward kind `IncomeMin`.

## 2. Monetization list (pain point -> product), owner style
Style rules used: many cheap products 3-36 R$, passes 99/149/199/249, charm prices (end in 9, or tiny 3/5/6/9/12/15), bigger bundles ~10-17 % cheaper per unit, Starter + Daily Deal, a Gift product for every pass, thank-you card + rainbow chat line on pass buys/gifts only, prices on screen read from Roblox (never typed), PolicyService blocks paid-random/luck items + shows odds. Placement: shop (FEATURED > BOOSTS > SKIPS > CASH > PASSES), ONE cheap side offer on the HUD, Starter inside the shop with a NEW tag; no prompt in the first session, during a run, or before the first hatch.

### Passes (+ Gift product each, same price)
| pass | R$ | pain it solves | ref |
|---|---|---|---|
| 2x Cash | 149 | income feels slow between gates | TAE 149, SAE 399 |
| VIP | 249 | wants status + a bit of everything: x1.5 Cash, 2x daily rewards, gold name tag, VIP UFO trail (cosmetic) | TAE 199, CTSE 150 |
| 2x Luck | 199 | rare eggs feel out of reach (PolicyService-blocked, odds panel shows boosted odds) | TAE Super Luck 449 |
| Fast Hatch (eggs grow 2x faster) | 199 | waiting on 15-60 min eggs | SAE X2 GROWTH 467 |
| Auto Hatch | 99 | walking back to tap ready eggs | CTSE 40 |
| Bigger Pen (+3 egg cells past max) | 99 | pen full, eggs stuck in the queue | CTSE +2/+4 slots |
| +2 Active Pets | 149 | best animals sit benched | CTSE 95/185 |

### Developer products
| product | R$ | pain | ref |
|---|---|---|---|
| Starter Pack (once, real 24 h timer) | 19 | early grind: x2 Thrust 30 min + Golden Hoppity Hare egg (fixed - not random) + 10 min income (min $2.5K) + "Starter Saucer" skin | TAE 19, CTSE 10 |
| Daily Deal (UTC rotation, real reset timer) | 15 | rotates Grow All / x2 Cash 30 min / x2 Thrust 30 min / 20 min income | template |
| Skip Hatch by time left (1 egg) | 3 / 6 / 9 / 15 / 25 (<=1 m / 5 m / 15 m / 30 m / 1 h) | waiting | SAE Instant Hatch 9..299, TAE 3..219 |
| Grow All | 49 | many eggs waiting | SAE 199, TAE 299 |
| x2 Thrust 15 min (side offer on HUD) | 9 | next gate is close | SAE timed speed, CTSE potions 9 |
| x2 Cash 15 min | 9 | saving for an upgrade | CTSE 9 |
| x2 Luck 15 min / x2 Server Luck 15 min | 9 / 36 | rare egg chase (PolicyService-blocked) | CTSE 9, TAE 99 |
| Thrust Multiplier T1-T8 (permanent, training gain only, like SAE trails) | 5 / 9 / 19 / 29 / 49 / 79 / 129 / 199 (x1.5 / 2 / 3 / 4 / 6 / 8 / 12 / 16) | training to the next gate | SAE Speed Multiplier 3..1375, CTSE 2..1299 |
| Skip next Active slot (Robux beside the Cash price, CTSE dual price) | 5 / 9 / 15 / 25 / 36 / 49 / 79 / 99 / 149 | next slot is far | CTSE Number of Clones "10K$ or 15 R$" |
| Skip next Pen level (same pattern) | 9 / 15 / 25 / 36 / 49 / 79 / 99 / 149 | pen full | CTSE Skip Base Tier |
| x3 Offline claim (button on the offline card) | 12 | was away | TAE 3X Offline 12 |
| Claim All Gifts | 49 | playtime wait | TAE 219, CTSE 95 |
| UFO skins (cosmetic only, no stats) | 19 / 29 / 49 / 79 / 129 | self-expression | MP 29.2 |
| Cash packs (only if Q4 = yes) | 9 / 29 / 89 / 199 = 10 / 36 / 120 / 300 min of your income | impatience | TAE 9..499, SAE 49..799 |
| Skip Rebirth 1-N | later, after R10 | rebirth wall | TAE 129..6399 |

**Never sold (escape / victory):** Flight Speed in any form, shields or extra hits, guardian slow/stun, "keep the egg when caught" / revive, zone unlocks, flat +Thrust packs (they jump gates), auto-launch / auto-escape, timing assist (TAE Slow Mode stays free). Paid egg packs = paid random -> not proposed now (needs odds + Policy, Phase 8 question).
Config check to add: a Lune test fails if any product/pass key touches Flight, Shield, Guardian, Escape or Zone.

## 3. Funnels and events
Onboarding (`LogOnboardingFunnelStepEvent`, once per profile) - replace F.ONB (UfoPlotServer.luau:45) with Part 27.2's 10 steps: `Joined, FirstTrain, FirstThrustReady, FirstPadPrompt, FirstLaunch, FirstExtract, FirstEscape, FirstEggPlaced, FirstHatch, FirstUpgrade`.
Recurring (`F.funnel`, max 10):
| funnel | steps |
|---|---|
| Run (session = runId) | 1 Board, 2 Timing, 3 Launched, 4 Extracted, 5 Escaped, 6 Placed, 7 Hatched |
| Zones (session = userId, lifetime) | 1 Farm, 2 Forest, 3 Desert, 4 Frozen, 5 Dino (first egg secured there) |
| Progress (session = userId) | 1 ThrustUp, 2 FlightUp, 3 PenUp, 4 ActiveSlot, 5 UfoTier2, 6 Run10 |
| Daily (template) | Day 1..7 |
| Gifts | Gift 1..9 claimed |
| Quests | 1 Seen, 2 OneDone, 3 TwoDone, 4 AllDone, 5 BonusClaimed |
| Shop (template) | Opened, Prompted, Bought |
| Offer | Shown, Opened, Prompted, Bought (Starter / Deal / side offer) |
| Gift (template) | Opened, Prompted, Bought |
| Rebirth (later) | Ready, Opened, Rebirthed |
Custom events to add (existing ones VERIFIED in UfoRunServer/UfoPlotServer): `ZoneFirstReach_<zone>` (value = minutes since first join), `NewBest`, `QuitState_<RunState>` on leave, `SkipHatchShown`, `OfferShown_<key>`, `RebirthReady`. Economy: upgrade + slot + UFO tier spends as `F.econ` sinks (check each calls it), reward grants as sources with sku = reward kind.

## 4. Title / icon / thumbnail concepts (PTR)
Reference formula (SAE icon + thumb 1, CTSE thumb 1 viewed): bright blue sky + flat sand/grass floor, ONE huge glossy egg, ONE big angry or sleeping guardian, a tiny avatar for scale, 2-word rainbow egg name + green "$X/s", red "!!" or curved arrow, nothing at the bottom. Owner rules: no player avatar (our UFO is the "you"), true numbers only, 0-4 words, test the icon at 150 px, 3-5 thumbs active.
Titles (owner's call - public page):
1. `[🛸] UFO for Eggs!` (keep name, TAE-style emoji prefix that changes per update) - default
2. `Beam an Egg! 🛸` (verb-an-egg trend: Throw an Egg / Steal An Egg)
3. `UFO Egg Heist 🛸`
Icons:
1. Tin Saucer from above beaming a huge glowing Rainbow egg up a green tractor beam; angry Honkzilla flapping below, mouth open; blue sky.
2. Close-up Screechasaurus roaring at the camera, small UFO with a golden egg in the beam escaping past its teeth.
3. Giant cracked Rainbow egg, Starhoof Pony peeking out with sparkles, UFO shadow + beam from the top edge.
Thumbnails (all true game states, numbers from config):
1. SAE formula: Screechasaurus lying left with red "!!", UFO beaming a Meteor Rex egg right, rainbow "METEOR REX" + green "$1.08M/s" (Rainbow Huge Meteor Rex = 3000 x 40 x 5 x 1.8).
2. Owner's favourite before/after split: Tin Saucer + Wobblechick "$1/s" (yellow) | Nova Mothership + Rainbow Huge Meteor Rex rainbow "$1.08M/s", slanted white line.
3. Chase: UFO with egg flying at the camera down the red-walled lane, huge Honkzilla behind, zone bar at the top, one word "ESCAPE!".

## 5. Build tasks (file by file)
### NOW (no owner OK needed: plumbing, data, analytics, Features stay OFF, nothing on Roblox)
| file | task |
|---|---|
| UfoConfig.luau | rewrite C.Daily / Gifts / Quests / QuestBonus / Codes / OnlineTrack / GroupReward / InviteReward with UFO reward kinds (`IncomeMin`, `Egg {Zone|"Best", Rarity, Mutation}`, `Boost {Kind, Min}`, `Skin`, `Animal`); C.Leaderboards = CashPerSec + BestDist; C.INDEX.MILESTONES; `C.OFFLINE` /day shape; C.Passes / C.Products = section 2 list, all Id 0 (MonetizationConfig rule 29) |
| UfoPlotServer.luau | wrap `F.give` (call old first) for the new kinds; F.ONB 10 steps; `F.coinMult` + Index milestone mult in income; `d.CashPerSec` top-level field; `F.questAdd` (guarded `if F.questAdd`) Hatch / Upgrade; productKinds SkipHatch / GrowAll / SkipActive / SkipPen / OfflineX3 (inert with Id 0) |
| UfoRunServer.luau | `F.luck(p)` into `S.rollEgg`; `d.BestDist` + NewBest Fx; onb steps ThrustReady / PadPrompt / Extract / Escape; Run + Zones funnels; quests Launch / Great / Perfect / Secure / ZoneEgg; QuitState on leave |
| UfoTrainServer.luau | `F.thrustMult(p)` seam (boosts + multiplier tiers, 1 by default); quest Train; Progress funnel steps |
| UfoRun.luau / UfoHud.luau | NEW BEST label; DAILY / GIFTS / QUESTS tiles stay hidden while Rewards is off; send Opened keys + add them to F.OPENED |
| UfoWorldBuilder.luau | `World.Leaderboards` (CashPerSec, BestDist, Spenders, WeeklySpenders) behind spawn; zone gate signs (audit A7) |
| local/run_tests.luau | config suite: reward kinds valid, every quest Stat has a caller, no product touches Flight/Shield/Guardian/Escape/Zone, bundle per-unit price falls, odds rows sum 100; economy_sim with Thrust Multiplier T4 to show F2P targets unchanged |
### AFTER OWNER OK
1. Flip `C.Features.Rewards`, `Quests`, `Social` (after the slice gate) - Rewards/Social selftests in a fresh session. 2. Owner creates badges + products/passes (or OKs Claude creating them), fills Ids, picks managed pricing. 3. `C.Features.Shop` + shop window (Catch a Crab Exclusive Shop layout) + side offer. 4. Exclusive species "Beamling" + skins (UfoModelBuilder) and equipped-tier fix (audit A4) before skins. 5. Rebirth (C.REBIRTH, UfoTrainServer/UfoPlotServer, HUD tile) after Phase 7 + economy_sim. 6. Icon/thumbnails via Studio capture + PIL (`Marketing/UFOForEggs/`), title change.

## 6. Owner questions (each with a default)
1. Switch on Daily / Gifts / Quests / Codes / Leaderboards (and later Rebirth) right after the slice gate? **Default: yes, in that order; everything prepped now with flags off.**
2. Product list + prices in section 2 OK, and managed pricing ON or OFF? **Default: list as is, managed pricing OFF (exact prices, like Stack For Eggs).**
3. Badges: your rule is one badge; Throw an Egg has 3 (Welcome, First Legendary, First Secret). **Default: copy the 3.**
4. Sell cash packs (refs do; the master prompt warns they break economies)? **Default: yes, sized as minutes of your own income so they can't break it.**
5. Title: keep "UFO for Eggs" with a 🛸 tag, or rename to "Beam an Egg!"? **Default: keep `[🛸] UFO for Eggs!`.**
