---
title: "Genre onboarding and the kill-badge funnel"
tags: [research, battlegrounds, genre, onboarding, retention, platform-data, deep-dive]
date: 2026-10-25
---
# Genre onboarding and the kill-badge funnel

**Purpose.** Use badge award counts as a rough window into how far players get in TSB, and compare the genre's "learn by doing" onboarding with SMASH's tutorial. Read this before changing the first-session flow.

## The TSB kill-badge funnel (platform data, badge API, 2026-10-25)
| Badge | Requirement | Times awarded | Share of "1 kill" |
|---|---|---:|---:|
| Baby Steps | 1 total kill | 169,547,636 | 100 % |
| Head First | 10 total kills | 91,465,317 | 54 % |
| A Natural | 100 total kills | 32,171,224 | 19 % |
| Turning Point | 1,000 total kills | 9,940,521 | 5.9 % |
| Seasoned Killer | 10,000 total kills | 1,078,484 | 0.64 % |
| Skull Seeker | 100,000 total kills | 810 | tiny |
| The Strongest | 1,000,000 total kills | 1 | |

Context: 19.49 B visits. JJS's "Your First Kill" badge has 23.4 M awards against 7.76 B visits.

## What it suggests, in my words
- **Getting a first kill is the first big hurdle.** About 170 M first-kill awards against 19.5 B visits; visits count every session, so this doesn't give a per-player rate, but it shows a huge share of sessions never produce a kill.
- **Each tenfold step keeps roughly a third to a half,** then drops sharply above 1,000 kills. That is a typical skill-game funnel: a large casual base and a small dedicated core.
- **TSB and JJS have no forced tutorial in sources read.** Players spawn into the live server. Learning happens through a dummy in the map, watching others, the wiki and YouTube. JJS's settings include a "Game Info" guide with overviews and tips; TSB added an in-game changelog.
- **New players are targets.** The press guide warns that toxic players "frequently make newcomers their main targets"; HBG gates ranked behind 100 kills.

## Application to Smash Universe
SMASH has a guided tutorial (six steps, live key chips, a dummy that blocks and a gag target for dashing) before the PLAY arrow.
- That is more onboarding than the genre leaders have, which is good for SMASH's younger superhero audience, provided it is short and skippable for genre veterans.
- **Proposals:** (1) add first-kill and 10/100/1,000-KO badges so SMASH gets the same funnel data (badges are cheap analytics); (2) make the first match a guaranteed-winnable moment: arena bots at low difficulty target the new player less (Arena AI already has anti-dogpile scoring); (3) measure time to first KO for new accounts.
- Pair with Track L (live ops and progression) for analytics events.

## Failure checklist
- [ ] A new player's first five minutes contain no KO and many deaths.
- [ ] Veteran players are forced through the tutorial.
- [ ] Badge counts are read as unique-player rates.
- [ ] Bots farm new players.

## Sources
- TSB badges (platform data): `https://badges.roblox.com/v1/universes/3808081382/badges?limit=100`
- JJS badges (platform data): `https://badges.roblox.com/v1/universes/3508322461/badges?limit=100`
- JJS Settings (Game Info): https://jujutsu-shenanigans.fandom.com/wiki/Settings
- Sportskeeda TSB guide (newcomers targeted): https://www.sportskeeda.com/roblox-news/5-things-know-playing-roblox-the-strongest-battlegrounds
- HBG Ranked (100 kills): https://heroes-battlegrounds.fandom.com/wiki/Ranked
- SMASH: [Tutorial](../../SMASH%20Systems/Tutorial.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Studio Mastery 07 onboarding transfer](../../Studio%20Mastery/Player%20Experience%20and%20Production/07%20Test%20onboarding%20through%20unassisted%20transfer.md)

## Evidence limits
Badge counts are cumulative awards since each badge was created, not players or rates. Some badges may have been added after launch.

## Next exercise
Propose a SMASH badge set (first KO, 10, 100, 1,000 KOs; first ultimate; first parry) with exact award triggers, so the funnel can be measured from launch.

Related: [Track G index](INDEX.md) · [02 Market snapshot](02%20Market%20snapshot%202026-10-25.md) · [46 Training dummies](46%20Training%20dummies%20and%20practice%20tools.md) · [48 Retention](48%20Retention%20systems%20-%20quests%20titles%20leaderboards%20events.md)
