> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Playtest - Systems 2026-10-09

Playtester B (economy, progression, systems). I didn't edit any game files. I played one ~5 min Studio session (with the lock) and read the scripts in `.tools/EggVsEgg/`.
- Selftest: **PASS 143**.
- Account 3744109040 **owns all 6 passes**: VIP, 2x Coins, Lucky Hatch, Free Reroll, Pick Any and Fast Hatch. So live coin numbers were x3 (VIP x1.5 times 2x Coins) and luck was x2. Every number below has been converted back to a **free player**.
- I ran `reset` on the owner's **Studio** profile (the `_Studio` DataStore only). Its coins, gems, eggs and codes are now a fresh test profile.

Related: [[Egg VS Egg]] · [[Ball VS Ball Research]] · [[Egg VS Egg Robux]] · [[Egg VS Egg Playtest Report 2026-10-09]]

## BUGS (with steps)

1. **The practice bot is an egg farm.** Steps: stand alone on a 1v1 pad. After 12 s a bot match starts. Win it (~67 s live) and you get the STEAL screen, then a free Common/Rare egg (I got a Spider, which is Rare). The steal also counts for the "Steal 2 eggs" quest. The notes say "bot wins give coins/XP only". Code: `F.stealPhase` uses `POOL.Bot` when `M.bot`. Result: 1 egg + 50 coins about every 70 s, forever, with nobody else needed.
2. **The Store > Eggs tab can't hatch away from the machines.** Steps: in the lobby, open Store (left button), go to the Eggs tab and tap Open 1. You get the toast "Walk up to the machine!". `H.Hatch` checks you are within 30 studs of `incParts`, and the Store tab uses the same menu (`U.shopTabs.Eggs = drawMenu`). I confirmed this in the code but didn't tap it live. Crates have no distance check, so the two behave differently. In BvB the store gacha works anywhere.
3. **Top Spenders never count game passes.** Only developer-product receipts reach `F.onReceipt`. A 249 R$ VIP buyer shows R$ 0. BvB has 0 passes, so its boards count all spending. Ours has 6 passes (944 R$ total) that are invisible.
4. **The 12 h Egg Offer price doesn't match.** The HUD tile shows **R$ 45**: that's the live price from Roblox (`U.price` uses `GetProductInfo`). `C.Products.EggOffer` and [[Egg VS Egg Robux]] say **49**. Fix one of the two. The tile was also an empty pink card in the capture, with no egg picture.
5. **Reroll and All Eggs say "Free" when they can't work.** Steps: new player (3 eggs), first pick screen. Both buttons show "Free" (pass owner: Free Reroll; everyone: 1 free Pick Any per match). Tapping Reroll gives "Get more eggs to reroll!". All Eggs with exactly 3 eggs just shows the same 3. For a kid that's a broken button. Hide or grey both until you own 4 or more eggs.
6. **The quest "all 3 done" bonus is never given.** `C.QuestBonus = {Gems = 15}` is set, but no server or client code reads it.
7. **The tutorial ends at a machine you can't afford.** Step 7 walks you to the Coins machine with **50 coins** (tutorial bot win, free player). A roll costs 600. BvB gives a free gacha after the first battle. Nothing free exists here (searched: no first-roll code).
8. **2V2 can wait forever.** 2v2 boards only start with 4 humans (`F.padTick`). Bots only fill 1v1 boards and there is no timeout or fallback. With the 2V2 toggle on in a quiet server, PLAY parks you on a pad with no end. (Routing itself looks right in the code: the toggle and the portal both call `H.Play(p, d, "2v2")`. Not tested live.)
9. **Bunny is both a starter egg and a level reward.** New players own Dino, Chick and Bunny (`POOL.Starters` = first 3 Commons). `C.LevelRewardBands` band 1 still has `{Egg = "Bunny"}`, so one of the 9 Lv 2-10 rewards is a duplicate of a starter.
10. **Extra Heart is offered in practice bot matches.** It asks 19 R$ to beat a bot for 50 coins. Every offer also adds an 8 s pause. Only offer it in real matches.
11. **Fusion gives no feedback at the end.** After Rainbow (`f.R == 1`), Fuse silently does nothing (no toast). Also, 5 Bunnies -> "x1" (Golden) looks like losing 4 eggs to a kid; the card should say "5 -> 1 Golden".

Worked as intended (live): Daily claims once per day (day 1 = 200, x2 with VIP). UPD1 works once (second try +0, lowercase accepted). Online stop 1 is refused before 5 min. Unfinished quests can't be claimed, finished ones pay once (+200). Level claim is refused at Lv 1. Coins gacha costs 600 / 5,400 and Gems 60 / 540. Coin pulls make 0 tradable copies and Gems pulls make 1 each. Group roll and invite roll work once. Cracks x1 costs 300; Flyers x10 costs 5,400 with duplicates refunded (net 4,920). Fuse is refused at 3 copies and works at 5 (N 5 -> 1, G = 1). Daily Store slot buys once (300). Displayed odds = real odds, checked with 40k rolls at luck 1 and 2 on both machines (within 0.2%). Trade Lv 10 popup text is word for word BvB's.

## Economy / pacing vs BvB (free player)

| | Egg VS Egg | BvB |
|---|---|---|
| Real win | 100 (+10 per streak, up to +100) | 100 |
| Real loss | **50** (Play 20 + "StealLoserCoins" 30, also paid when nothing was stolen) | 20 |
| Bot win / loss | 50 + **free egg** / 25 | (no bots) |
| Coins gacha | 600 / 5,400. Common 60, Rare 28, Epic 9, **Leg 2.5**, Myth 0.5 | 600 / 6,000. Rare 79, Epic 19, Leg 2 |
| Gems gacha | 60 / 540. Rare 50, Epic 33, **Leg 13**, Myth 3.5, Secret 0.5 | 60 / 540. Rare 58, Epic 33, Leg 9 |
| Quests | 3 a day, 200-250 coins (Steal quest +5 gems) | 3 a day, 100 -> 200 |
| Online | 400 coins over 60 min + x2 EXP 15 min + x2 Coins 10 min | same |
| Codes | UPD1 = 100 | UPDn = 100 |

- **First coin roll:** about 6 minutes. Tutorial win 50 + Daily 200 + UPD1 100 = 350, then 3 real wins or 5 bot wins. BvB is about 10 matches. Fine, maybe a bit fast, and it doesn't happen inside the tutorial (bug 7).
- **First Legendary from coins:** 1 in 40 rolls, about 22k coins with 10-packs. At 75 coins a match (50/50 real) that's ~290 matches; BvB is ~500 (1 in 50 at 60 a match). Bot farming makes it faster still. Level rewards also hand out Dragon (Legendary) somewhere in Lv 21-30.
- **First Legendary from gems:** ~8 rolls (480 gems) vs BvB ~11 (667). Legendary or better is 17% vs 9%, roughly one 249 R$ pack. Our gem machine is clearly more generous than BvB's.
- **Free gems:** week 1 gives 35 (Daily day 2 + day 6), plus Lv rewards of 15 to 80 and the Steal quest 5. The first gem roll lands around day 6-7, like BvB.
- **Commons in the coin machine:** 60% of coin rolls are Commons. BvB has no Commons in its coin gacha (Rare is its lowest). After a few rolls our coin rolls are mostly duplicates.
- **Lv 10 (trade gate):** 1,863 XP, which is ~106 matches at 50/50 (about 4 h). The XP boosts help.
- **Passes stack hard:** VIP x1.5 and 2x Coins = x3. The x2 Coins online boost on top = x6 coins.
- **Lucky Hatch wording:** "2x luck" really means Legendary 2.5 -> 3.6% and Mythic 0.5 -> 0.7% (luck doubles the weight of everything above Common). The menu shows it honestly, but the pass text oversells it.

## Not like BvB (ranked)

1. No free gacha after the first battle (bug 7).
2. Losing pays 50, not 20. Combined with the free bot steal, losing and farming bots pay too well.
3. The Store gacha only works next to the machine (bug 2).
4. Commons sit in the Coins machine (BvB: Rare is the lowest tier).
5. The gems machine has 13% Legendary vs 9%, plus Mythic and Secret.
6. Top Spenders leave out passes and have no "your rank" row.
7. Practice bots exist at all. BvB has none: Quick Join and real opponents carry it. The 12 s bot timer leaves Quick Join almost always empty.
8. 2v2 has no fill or timeout (bug 8).
9. "All Eggs" is free every match. BvB's "Free" label is the first use, then gems. That makes the random 3 eggs matter less.
10. Store tabs: Eggs comes first, as in BvB, then Cracks / Flyers / Featured / Daily Store / Passes / Gems. Fine.

## Quick wins

- `F.stealPhase`: return early when `M.bot` (or give coins only). Fixes bug 1 and the Steal quest.
- `H.Hatch`: drop the distance check (crates already have none). Fixes bug 2.
- Give 1 free Coins roll on tutorial step 7 (or one-time `d.FreeRoll`). Fixes bug 7.
- Set `C.Rewards.StealLoserCoins` to 0 vs bots (or 0 everywhere, so a loss = 20 like BvB).
- Count pass buys on the spender boards: on PromptGamePassPurchaseFinished, add the pass price to `Spent`.
- Pick one Egg Offer price (45 or 49) and update [[Egg VS Egg Robux]].
- Grant `C.QuestBonus` when all 3 quests are claimed, or delete it.
- Swap the Bunny level reward for a non-starter Common (Frog is already there, so maybe Turtle).
- Hide Reroll / All Eggs when you own 3 eggs or fewer. Skip the Extra Heart offer in bot matches.
- 2v2: after ~30 s on a 2v2 pad, toast "Not enough players for 2v2 - try 1V1!" and switch the toggle off.
