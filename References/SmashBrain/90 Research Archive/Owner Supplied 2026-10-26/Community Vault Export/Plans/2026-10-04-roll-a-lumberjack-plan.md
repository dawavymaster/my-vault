> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roll a Lumberjack - Build Plan (DRAFT, waiting for owner approval)

Written 2026-10-04 by Claude. Place 116451001007692 (blank baseplate, Studio window "Roll A Lumberjack[🪓]"). Game note: Roll a Lumberjack. Idea note: Roll a Lumberjack. Template: Build a Nest - Claude Playbook.

## Competitor study (live APIs 2026-10-04)
**[ISLANDS] Roll a Fisherman** (group FISH X SPEEDI, universe 10636331438): 8,910 playing, 7.85M visits, 268K favs (3.4% of visits - very sticky), 98% liked, created 2026-08-05, 6-player servers. Icon = a row of blocky fishermen on a dock above a huge outlined fish, no text. Thumbs = giant sea creatures + rainbow "$9,732,457,648/s", "EARNS OFFLINE", "$1/s vs $67B/s". Loop: roll fisherman -> place on dock -> fish to stand -> cash/s -> upgrades (Gold currency) -> rebirth (25+). Also steal, crates, fusion, trading, auction, seals. Passes: Auto Collect 399, x2 Fishing Speed 199, x2 Roll Speed 149, Auctioneer+ 149, Auto Sell 99, **x2 Money 19**. 96 dev products: spins x3 39 / x10 99, server luck 99/149/299, skip timers 19-249, rebirth skips 149-1499, Starter Pack 29, fishermen sold directly 9-1000, gift versions of most.
**Lumber Tycoon 2** (Defaultio): 6,530 playing, 1.33B visits, 88% liked. Physics sandbox: chop by hand, haul logs by truck, mill, build freely. Only 3 passes (220-720) + cash packs. Older audience, slow start, heavy grind.
**+1 Chop Trees for Treasure**: 2,894 playing, strength-train incremental, axes 3-1499.

### Copy
- Units you roll work for you on your own plot, earn offline, and "EARNS OFFLINE" goes in the description + a thumbnail.
- A very cheap entry hook (x2 Money 19), many 9-99 R$ impulse buys, server luck, gift versions.
- Huge-number "before/after" thumbnails, a no-text icon with one clear hero.
- 6-player servers.

### Do better
- Trees are a 2nd collectible with weather mutations + set bonuses (RaF's fish are just output).
- The cabin = visible progress from far away (RaF's dock looks the same at hour 1 and hour 5).
- Lumberjack Games = server co-op + clock tension every 15 min (RaF has none) -> co-play signal.
- Honest odds on screen, no paid "steal" (kid-friendly), every purchase works by itself.

### Avoid
- Stealing from other players, trading, auction houses (exploits, upset kids, owner's no-trading rule).
- 96 products of clutter, paid rebirth skips and a 399 Auto Collect - we keep a short, honest shop.
- LT2's physics hauling, free building, slow start - we are not a sandbox.
- Roll speed / auto-roll early (wrecks pacing - Build a Nest lesson).

## 1. Core loop (10 s)
Roll at your podium (free, short cooldown) -> it shows a lumberjack + price -> BUY with cash -> he walks onto your plot by himself (auto-equip, best ones first) -> walks to the nearest tree -> chop chop -> "TIMBER!" tree falls -> logs fly to your Log Pile (cash/s + offline) and stack into your cabin -> a sapling regrows (rolled tree type) -> spend cash on the next roll.
- First roll free + guaranteed affordable; first TIMBER by 0:12; second roll affordable by ~0:40; first rebirth 10-15 min of real play (PaceBot as a free player decides the numbers).
- Slots: 3 lumberjacks / 4 trees at start; slots grow with cabin level + Rebirth Shop. Full slots: a better lumberjack auto-swaps the worst (Equip Best always on).

## 2. Lumberjacks (16 rollable + 1 exclusive) - real odds at luck 1
| Tier | Chance | Lumberjacks |
|---|---|---|
| Common | 50% | Rookie Rick, Flannel Fran, Farmer Joe |
| Uncommon | 30% | Forest Ranger, Lumberjill, Beard Bro |
| Rare | 13% | Viking, Mountie, Chef Chop |
| Epic | 5% | Samurai, Pirate Captain, Robo-Jack |
| Legendary | 1.6% | Ninja, Wizard |
| Mythic | 0.39% (1 in 256) | Thunder Viking, Gold Prospector |
| Secret | 0.01% (1 in 10,000) | Paul Bunyan (giant, 2x size) |
| Exclusive | Daily reward Day 7 | Moose Rider |
Each tier ~4x the chop power of the one below (steady steps, no 28x jumps). Luck boosts shown live next to the odds.

## 3. Trees (regrow by themselves - rolled when a sapling sprouts)
Oak 45%, Birch 25%, Pine 15%, Maple 9%, Cherry Blossom 4%, Crystal Tree 1.5%, Candy Tree 0.45%, Rainbow Tree 0.05% (1 in 2,000). Giant Redwood Seed = only from Lumberjack Games. Bigger trees = more HP + more logs per TIMBER.
**Mutations** (weather, any standing tree can catch one): Mossy x1.5 (Rain), Autumn x2 (Windy), Snowy x3 (Blizzard), Lightning-struck x5 (Storm), Golden x10 (Golden Hour, rarest).

## 4. Set bonuses (x2 chop speed + "SET!" sparkle; lumberjacks pick matching trees first)
Viking + Snowy, Forest Ranger + Mossy, Farmer Joe + Autumn, Thunder Viking + Lightning-struck, Gold Prospector + Golden, Samurai + Cherry Blossom, Paul Bunyan + Redwood. Index shows which sets you've completed.

## 5. Log cabin
Every log chopped stacks onto your cabin log by log (Build a Nest stacking engine): Floor 1 -> Floor 2 -> Roof -> Chimney (smoke) -> Porch. Each piece = +10% cash and +1 slot. Cabin complete + cash = rebirth ready. Rebirth = cash + lumberjacks reset, cabin restarts on a BIGGER plot (more floors, more tree spots), Rebirth Tokens for the Rebirth Shop, index kept. Owner sign floats above the cabin (plot icon spec).

## 6. Lumberjack Games
- **Giant Redwood** every 15 min on the clock (same in every server: :00/:15/:30/:45), 2 min to fell it. A 60 s warning bar at the top + a beam over the centre clearing. HP scales with the server's chop power so it is beatable but tense.
- Players tap/click the tree to swing (auto-swing while standing in the ring on phones - no extra button in the move area), and every player's lumberjacks run over and help.
- Felled: everyone who chopped gets a reward (share of their next roll price, floor $) + a Redwood Seed (auto-planted rare tree); top 3 choppers get a bonus + gold/silver/bronze crown for the next round. Not felled: a small consolation, "So close!".
- **Crosscut saw:** two players stand on the two saw handles at the Redwood -> both chop x3. Friends get +10% each (max +30%) all game.
- Weather starts at :07:30 so the two events never overlap.

## 7. Weather (reuse Build a Nest engine, clock-based, same in every server)
15-min cycle, one 3-min event: Rain (Mossy), Windy (Autumn), Blizzard (Snowy), Storm (Lightning), Golden Hour (Golden, rarest). Paid weather products start one in your server. Admin can trigger any.

## 8. Monetization (managed pricing OFF, gifts for every pass, thank-you card, rainbow chat for pass buys/gifts)
**Passes:** x2 Cash 19 (the hook, copied from RaF), +2 Lumberjack Slots 99, 2x Luck 149, Auto Collect 149, 2x Chop Speed 199, Golden Axe 199 (your own swings x3 at the Redwood + gold trail), VIP 249 (+25% cash, tag, daily x2).
**Products:** 2x Cash 15 min 6, Lucky Roll 9 (next roll 5x luck), Super Lucky Roll 19 (25x), cash packs 5/23/36/135/450 (bigger = cheaper per $), Server Luck 2x 15 min 36, weather 19/29/49/99, Claim x3 offline 25, Starter Pack 36 (once, real 24 h), Daily Deal (today's small buy counts double), Get the Rest (small gaps), cheap offer right after first rebirth. PolicyService blocks paid random items where needed.
Skipped from RaF: steal, crates, rebirth skips, contracts, fusion, trading.

## 9. Retention
7-day daily rewards (Moose Rider on Day 7, shown from Day 1), playtime gifts up to 2 h, 3 daily quests + bonus, Index (lumberjacks, trees, mutations, sets) with milestones 10/25/50/75/100%, Rebirth Shop (Chop Speed, Roll Luck, Tree Luck, Offline Cap, Head Start), offline earnings popup CLAIM / CLAIM X3, friend boost + invite at a happy moment, Saturday 2x Luck + Sunday Golden Forest (more Golden Hour), What's New, opt-in notifications after a daily claim, codes (RELEASE), 3 leaderboards (TOP CASH/S, TOP REBIRTHS, BIGGEST CABIN), rarest lumberjack on a podium at spawn.

## 10. Analytics
- **Onboarding funnel:** Joined > Loaded > FirstRoll > FirstTimber > SecondRoll > ThirdLumberjack > CabinFloor1 > TutorialDone > FirstGames > FirstRebirth.
- **Recurring funnels (10):** Roll, Shop, Starter, OfflineX3, Rebirth, Games, Gift, Daily, Quest, Boost.
- **Custom events:** Rolled (tier), TreeGrown (type), Mutation, SetBonus, RedwoodFelled / RedwoodFailed, SawCoop, IndexMilestone, PlaytimeGift, CodeRedeemed, FriendJoined, AdminAction, AdminDenied, ExploitBan. Economy events on every cash source/sink; progression = Rebirth + best tier.

## 11. Tech
Files in `.tools/RollALumberjack/`: LumberConfig (all data + pure math), LumberServer, client split into ModuleScripts from day 1 (200k Source limit), LumberLoading (loading + diagonal wipe), LumberWorldBuilder, PaceBot. Copy patterns from Build a Nest (read-only). Server-authoritative remotes with type checks, two admin locks, auto-ban only for impossible requests (prove 0 false bans), `_Studio` store names, session-locked saves, selftest + test hook. Blocky lumberjacks/trees/cabin built from parts in code (stud style, easy recolour).

## 12. Build order (each step: install -> selftest -> playtest 4 devices -> save + publish privately -> vault)
1. **Foundation:** config, save, remotes + validation, test hook, world (6 plots + centre clearing + spawn podium).
2. **Core loop:** roll podium, buy, auto-place, chop + TIMBER, logs, Log Pile cash, regrow with tree roll, offline earnings, basic HUD. PaceBot tunes prices.
3. **Cabin + rebirth + Rebirth Shop.**
4. **Trees deeper:** weather, mutations, set bonuses, Index.
5. **Lumberjack Games:** Giant Redwood + crosscut saw + friend boost.
6. **Onboarding:** tutorial (spotlight + shade + arrow), loading screen + wipe, onboarding funnel.
7. **Shop:** passes, products, gifting, Starter Pack, Daily Deal, thank-you card, rainbow chat (Creator Hub items made with owner OK).
8. **Retention:** daily, playtime, quests, leaderboards, plot signs, What's New, notifications, codes.
9. **Admin panel + auto-ban + reviewer-agent audit.**
10. **Polish pass** (4 devices, MapAudit + ZFightScan, performance), icon + thumbnails, game page draft -> owner decides when to go public.
