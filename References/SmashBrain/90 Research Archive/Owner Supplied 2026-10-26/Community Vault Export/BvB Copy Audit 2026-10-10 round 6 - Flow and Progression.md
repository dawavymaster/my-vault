> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BvB Copy Audit 2026-10-10 round 6 - Flow and Progression

Read-only. Only NEW or SETTLED rows; see [[BvB Copy Audit 2026-10-10 - Match Flow]] and [[BvB Copy Audit 2026-10-10 - Progression]] for the rest.

Sources tried: fandom wiki API (all 56 pages pulled via curl, grepped), Roblox games API (description, CCU), 10 YouTube transcripts via the Android innertube player endpoint (descriptions had no chapters), web search. Reddit is blocked (403 "Blocked" page). No public Discord/Twitter update posts found. Wiki has no pages on settings, XP, trade limits, AFK, rematch or sorting.

| # | Topic | BvB (new evidence) | Ours | Action | Conf + source |
|---|---|---|---|---|---|
| 1 | AFK in pick phase (settles Match #11 half) | On pick timeout the game picks for you ("it picked for me" while the player did nothing). Matches our random auto-pick. | Random pick on timeout | None, already same | Med - KMQ-woBcWcY 10:10 transcript |
| 2 | Opponent leaves while you wait (Match #10) | A player waiting after joining saw the opponent vanish ("he just quit, maybe he was AFK") and was simply re-queued to a new opponent; no rematch/result card. | `F.drop` forfeit/refill | DONE 2026-10-10: remaining player is put back on the pad (no result card, nothing lost); selftest with a fake leaver | Low-Med - KMQ-woBcWcY 5:02 |
| 3 | Level rewards are a FIXED track (settles Prog #1) | Wiki: Lv3 Verity, 4 Thief, 5 Vampire, 6 Machine Gun, 7 Axe, 8 Charge, 9 Poison Spike, 10 Glass; also Daily Day 3 Bomb, Day 7 Potion. Conflicts with the profile image (5 Burst, 6 Charge, 7 Spider, 8 Blade, 10 Glass), so the track was reshuffled in an update. Both agree fixed, identical for everyone. | Per-player shuffled `C.LevelRewardFor` | DONE 2026-10-10: one fixed track (Lv3 + Lv10 Legendary). Owner "copy BvB" rule says make fixed: same egg per level for all players, slots 3-10 then Lv15 crate. Needs the owner-kept shuffle to be dropped | High that it is fixed (2 sources); order Med - wiki ball pages vs vault image |
| 4 | Pick rules (settles Match #2 partly) | Wiki: 3 random balls per match from your collection; "All Balls" free once per match, then needs a "Pick any Card" item; 3 gems rerolls all 3. | Same, but owner removed Pick Any/Reroll products | None; confirms 9-gem Pick Any note is outdated, wiki says an item | Med - wiki Balls page |
| 5 | Hidden vs visible picks | Still not settled. No transcript mentions seeing the enemy's pick before choosing. | Hidden until all picked | Keep hidden | Low - nothing new |
| 6 | Obtain list for balls | Gacha, level rewards, daily login milestones, daily store, limited bundles, trading. No quest or event sources. | Same sources | None | High - wiki Balls page |
| 7 | Trade rule text | Trade needs both players Lv 10+, not in combat, not already in a trade (guide). "Not in combat" means no trading while in a match/pad queue. | Lv 10 gate exists | DONE 2026-10-10: both Lv10+, not on a pad / in a match / trading, each refusal has its own kid message | Med - allthings guide via search |
| 8 | Max players per server | Roblox API: maxPlayers 25 (ours?), CCU 51.5k, last updated 2026-10-05. | Unknown in this audit | Check `game.MaxPlayers` setting vs 25 | High - games.roblox.com |
| 9 | Game description copy | "Pick a ball. Watch it fight!" auto-battle 1v1 and 2v2, 3 random balls, pick any free once per match, 40+ balls, trade, join group for a free reward. | Our page text | Mirror the structure (owner publishes) | High - API |
| 10 | End-of-match payout | Transcript summary: both players get coins at match end, scaled by performance. Matches our coin burst. | Same | None | Low - one AI-translated summary (jt9BCbOLkn0) |

## Still unknown (no source found)
Settings window contents, XP curve, trade item cap/cooldown/timeout, inventory sorting/favourites, rematch, round-pause length, countdown seconds, camera ease-out, fight timeout, online-reward stop layout, party extras. To settle: record BvB gear menu, a trade, and one full 3-round match with a stopwatch; the Discord announcements channel needs a logged-in browser.

## Count
10 rows (3 settled/confirmed, 7 new or minor). Nothing in game files touched.
