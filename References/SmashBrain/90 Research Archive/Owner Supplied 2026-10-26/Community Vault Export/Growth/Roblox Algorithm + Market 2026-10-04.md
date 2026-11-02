> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Algorithm + What's Working (2026-10-04)

Written by Claude for "analyze everything about roblox and how the algorithm and whats working right now". Sources: Roblox DevForum "Improved Recommended For You" post, create.roblox.com/docs/discovery, lensblox.com (June 2026 change), endgametools.com top 50 (Oct 5 2026), vault Discovery Algorithm, Engagement Signals for Discovery, [[Market Snapshot 2026-10-02]].

## How Home "Recommended For You" ranks games (90%+ of traffic starts on Home)
Six signals, all PER USER (so a small game with very engaged players can beat a big one):
1. **Qualified play-through rate (qPTR)** = engaging plays / Home impressions. #1 signal. Icon + title get the click; the first minute decides "engaging".
2. **Playtime per user** (capped at 60 min/day/user).
3. **Play days per user** (how many different days they come back).
4. **Spend days per user** (different days they buy something).
5. **Robux spent per user**.
6. **Intentional co-play days** (friends joining ON PURPOSE: invites, join friend, private servers).
- **June 15 2026:** the window went from 7 days to **28 days** (D1, D2-7, D8-28 retention) (checked 2026-10, source: https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox). Viral spikes and quick-cash games lost; slow loyal audiences win. STALE? ~~Roblox said it now pushes "evergreen experiences with lower hourly monetization".~~ (quote not in the Roblox 15 Jun 2026 post; likely lensblox paraphrase, unverified)
- **Only players who came from Home count.** Ad, Discord, search, friends traffic does NOT count toward ranking - ads only give you players, not algorithm credit.
- Also tracked: first-play bounce rate (quitting in the first minute hurts).

## What the top 50 says (Oct 5 2026)
- Steal An Egg 1.26M, Brookhaven 352K, Adopt Me 221K, MM2 220K, 99 Nights 184K, Blox Fruits 172K, Dandy's World 169K, Jujutsu Shenanigans 155K, RIVALS 148K, Steal a Brainrot 113K, Ride A Pet 100K, Fisch 78K, Fish It 75K, Anime Dice 70K, +1 Speed Keyboard Escape 64K, Forsaken 57K, Volleyball Legends 56K, Pet Sim 99 56K, Dress To Impress 56K, Break and Steal an Egg 47K, DOORS 47K, +1 Loot To Forge 45K, Animal Hospital (Anomaly) 43K, Ball VS Ball 40K, Sol's RNG 31K, Bee Swarm 25K, +1 Stone Skipping 25K, Command An Army 22K, Driving Empire 22K.
- Winning formats: (a) steal/raid + collect rare (b) co-op survival rounds / light horror with friends (c) roleplay + avatar (d) +1 incremental (e) RNG collection (fish, dice, aura) (f) ride/hatch pets (g) quick casual sports with friends (h) build-a-thing empires (Ant Empire 20K, Pyramid 15K, Zombies 17K).
- Common thread: **friends play together** (co-play signal), **something grows while you're away or resets daily** (play days), **rare things to show off** (spend days), **sessions of 20-40 min**.

## The 6-signal checklist every new idea must pass
1. Icon + 2-3 word title a kid understands in 1 second (qPTR).
2. Fun in the first 30 seconds, no reading (bounce rate).
3. A loop that naturally lasts 20+ minutes (playtime).
4. A reason to come back TOMORROW: things grow offline, daily rewards, timed hatches, weekly events (play days, D8-28).
5. Cheap repeatable buys + 99-249 passes + bigger bundles so ARPPU isn't tiny (spend days + Robux/user).
6. Better with friends: shared plots, co-op bosses, trading-free gifting, friend boosts, private servers (co-play).

## Benchmark screenshot (owner, 2026-10-04) - NOT Build A Nest
Owner corrected: "That isnt build a nest stats". Playtime 4.9 min, D1 0.92%, D7 0%, payer conversion 0.43%, Robux per payer 4.5, play-through 0% (another game). Medians shown: playtime 12.8 min, D1 8.94%, D7 0.79%, payer 0.45%, ARPPU 62.5, play-through 2.14%; 90th: 30.2 min, 14.68%, 2.50%, 2.15%, 250.4, 4.43%.
