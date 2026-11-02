---
title: "Market snapshot of battlegrounds and fighting games (2026-10-25)"
tags: [research, battlegrounds, genre, market, platform-data, matrix]
date: 2026-10-25
---
# Market snapshot of battlegrounds and fighting games (2026-10-25)

**Purpose.** Record the size, age, approval and momentum of the games this track compares, so later notes don't overstate or understate them. Read this before claiming any game is "the leader" or "dying".

## The numbers (platform data, fetched 2026-10-25 from Roblox's public game, vote and badge APIs)
| Game (creator) | Created | Visits | Playing at fetch | Favourites | Server size | Like ratio |
|---|---|---:|---:|---:|---:|---:|
| The Strongest Battlegrounds (Yielding Arts) | 2022-08-02 | 19.49 B | 96,455 | 7.75 M | 15 | 83.7 % |
| Jujutsu Shenanigans (Tze's Shenanigans) | 2022-04-17 | 7.76 B | 257,945 | 3.20 M | 25 | 86.3 % |
| Heroes Battlegrounds (more awesome games yo) | 2023-04-11 | 1.76 B | 6,850 | 1.63 M | 15 | 85.5 % |
| Untitled Boxing Game (drowningsome) | 2023-06-02 | 1.48 B | 13,514 | 1.38 M | 22 | 87.1 % |
| Anime Ability Arena (no dj khaled we the best) | 2026-06-26 | 133 M | 13,332 | 205 K | 18 | 88.0 % |
| Untitled Battlegrounds (Astrion Enterprises) | 2025-02-26 | 26 M | 11 | 568 K | 25 | 50.5 % |
| Blox Fruits (Gamer Robot Inc) | 2019-01-16 | 65.10 B | 230,089 | 20.1 M | 12 | 92.3 % |
| Deepwoken (Monad Studios East) | 2019-10-12 | 1.65 B | 3,763 | 1.04 M | 30 | 86.3 % |
| RIVALS (Nosniy Games), shooter for scale | 2024-05-26 | 18.96 B | 260,820 | 95.9 M | 40 | 93.7 % |

Like ratio = likes / (likes + dislikes). "Playing" is a single moment and swings with the time of day and with update days.

**Trend (RoWatcher, a third-party sampler of the same API):** TSB's 30-day average was about 49 K, with an all-time peak near 1,000 K on 2026-05-16, and RoWatcher rates it "stable". JJS's 30-day average was about 130 K, with an all-time peak of 697 K on 2026-10-23, two days before this snapshot, the same week its "Hired Killer" update went live.

## What the numbers say, in my words
- **The genre has two giants.** TSB has the biggest lifetime audience; JJS currently has more players at a time. One list article claims JJS overtook TSB as TSB's player base declined. The snapshot is consistent with that, but one moment proves nothing.
- **Update spikes are huge.** TSB peaked at roughly ten times its normal level; JJS hit its record during an update week. Live-ops beats matter as much as the base game ([49](49%20Live%20ops%20cadence%20and%20early%20access.md)).
- **Approval sits in the mid-80s for good battlegrounds games.** Fights are punishing, so dislikes are a normal cost. A clone that adds nothing scores about 50 % (Untitled Battlegrounds), which shows players punish "TSB with other names".
- **New entrants can still grow.** Anime Ability Arena reached 133 M visits in four months, with paid characters ([59](59%20Clones%20and%20paid-character%20entrants%20-%20cautionary%20data.md)).
- **Duel games are a stable niche.** UBG holds about 13 K players at a time on a simple 1v1 ruleset.
- Awards in game descriptions: TSB "Best Fighting Experience, Innovation Awards '24"; JJS "Best Action Experience RIA 2026"; Deepwoken "Best New Experience '22".

## Application to Smash Universe
- Compare SMASH against the mid-80s approval band. Below 80 % after launch is a warning sign; above 88 % would beat every battlegrounds game measured here.
- Plan content beats (a hero drop, a map event) as the main growth lever, because the genre's peaks line up with updates.
- Don't market SMASH as "another battlegrounds"; the 50 % clone shows that is punished. The roster of licensed-style superheroes and full cinematic ultimates is the difference to lead with.

## Failure checklist
- [ ] A one-off player count is called a trend.
- [ ] Visits are read as unique players.
- [ ] RIVALS or Blox Fruits numbers are used as targets for a fighter.
- [ ] Momentum from an update week is treated as the normal baseline.

## Sources
- Roblox games API (platform data): `https://games.roblox.com/v1/games?universeIds=3808081382,3508322461,4568630521,4730278139,10399136326,7300280218,994732206,1359573625,6035872082`
- Roblox votes API: `https://games.roblox.com/v1/games/votes?universeIds=...` (same IDs)
- RoWatcher: https://rowatcher.com/games/3808081382/the-strongest-battlegrounds/dying , https://rowatcher.com/games/3508322461/jujutsu-shenanigans/dying (third-party; method stated as five-minute API sampling)
- Lead for the JJS-overtook-TSB claim: https://www.thespike.gg/roblox/best-roblox-games/best-fighting-games (via search summary; not verified)

## Evidence limits
One snapshot. Universe IDs were resolved from place IDs through Roblox's own universe endpoint. RoWatcher's history was not independently checked.

## Next exercise
Re-fetch the same table every Monday for four weeks, store it as CSV beside this note, and see whether JJS's lead holds once its update spike fades.

Related: [Track G index](INDEX.md) · [01 Shared contract](01%20What%20a%20battlegrounds%20game%20is%20-%20the%20shared%20contract.md) · [47 Onboarding and kill funnel](47%20Genre%20onboarding%20and%20the%20kill-badge%20funnel.md) · [09 Monetisation](09%20Matrix%20-%20monetisation.md)
