> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Build a Nest - playtest + improvement report (2026-10-04, v134)

## Analytics
Creator Hub > Analytics shows **no data** (game is Private, no real players yet). Benchmarks to aim for after release (vault Getting Players): simulators D1 32% / D7 14% (good 18%, great 28%); ~3.8% of players ever pay; first purchase is the hardest.

## Pace bot (perfect FREE player, real time, no walking)
| Time | Milestone |
|---|---|
| 2.2 min | $100/s |
| 5.7 min | $1K/s |
| 8.4 min | Rebirth 1 |
| 9.8 min | Rebirth 2 |
| 12.4 min | Rebirth 3 (plot full) |
| 15.1 min | $1M/s |
| 18.0 min | Rebirth 6 |
| 20.2 min | Phoenix Ring (tier 14/15) |
| 22.8 min | Rebirth 9, next one ~6 min, then ~4x longer each |
Real players are maybe 2-3x slower. **Finding: almost every ring and bird is reached in ~20 min of good play**; after that only rebirths/tokens/Index/mutations are left.

## Fixed in v134
See [[Changelog]] v134: Phoenix id clash, lost paid weather, Toucan farm, save lock, storm darkness, Collect from anywhere, leaks, big money text, client size limit. Added Daily Quests.

## Suggestions (ranked by impact)
1. **Pacing after rebirth 3 (retention):** content runs out in ~20 min. Options: (a) rebirth cost x6 after the 3rd (now x4), (b) new ring tiers that unlock at rebirth 5 / 10 / 15 (cheap to add, uses existing shapes), (c) a second world at rebirth 10 (Content Plan item 2). Recommend (b) now, (c) next.
2. **Eggs that hatch over hours (D1/D7 return reason)** - Content Plan item 3. Pairs with the "ready" notification open item.
3. **Revenue - first purchase:** Starter Pack (36 R$) only shows for 24 h; add a cheaper "first buy" (e.g. 9-15 R$ bird roll x3 or 2x Luck 30 min) shown after the first rebirth. Most impulse buys are 6-36 R$ already.
4. **Revenue - weather products:** show the WEATHER cards near the weather tile (tap the bottom-right weather icon -> "Make it Rainbow for 99 R$"), not only in the shop.
5. **Retention - notifications:** Roblox experience notifications (opt-in) for "your eggs are ready" / "Admin Abuse in 1 hour".
6. **Session length:** playtime gifts go to 60 min; quests add 15 min. Consider a 90/120 min gift with a token.
7. **Tech:** split NestClient into ModuleScripts before the next big feature (200k limit; also the 200-local limit).
8. **Owner actions still open:** real test purchase, device test round, upload gameplay video, Event Ping role in Discord.

## Final stretch (v138) - more players
Done: rebirth rings (5/10/15), Daily Quests, readable phone menus, security hardening.
Next for MORE PLAYERS (ranked, from the vault + Roblox Wiki):
1. **Go public + soft launch** - the game is Private; no analytics until it's public. Soft launch first (small Sponsored Ads budget, see Sponsored Ads / Soft Launch Strategy), watch D1/D7.
2. **Upload thumbnails + the gameplay video** (owner action, files ready in Marketing/BuildANest) - icons/thumbnails drive click-through (Thumbnails and Icons).
3. **Experience notifications** ("Admin Abuse in 1 hour", "your playtime gift is ready") - Experience Notifications; needs notification strings made on Creator Hub.
4. **Codes on Discord + TikTok clips** of Rainbow birds / weather - TikTok and Short-Form Marketing, Discord Community Building.
5. **Eggs that hatch over hours** (Content Plan 3) for D1 returns.
6. **Weekend weather event** (Rainbow every hour on Sundays) as a cheap Weekend Events hook.
