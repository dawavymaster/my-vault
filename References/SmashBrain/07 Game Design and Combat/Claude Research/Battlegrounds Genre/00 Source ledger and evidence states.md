---
title: "Source ledger and evidence states (Track G)"
tags: [research, battlegrounds, genre, sources, evidence, campaign-2026-10-25]
date: 2026-10-25
---
# Source ledger and evidence states (Track G)

**Purpose.** List every source this track actually read, what each one can and cannot prove, and the evidence label used in the other notes. Read this before quoting any number from Track G.

## Evidence labels used in this folder
| Label | Meaning | Example |
|---|---|---|
| **Platform data** | Numbers returned by public Roblox web APIs on 2026-10-25 | visits, concurrent players, likes, badge award counts, gamepass prices |
| **Community wiki** | Fandom pages written by players; usually detailed, sometimes wrong or stale | JJS M1 startup 0.16-0.23 s |
| **Official log via wiki** | Patch notes the developer published in game or on Discord, transcribed by fans | JJS V1.81-V1.83, HBG update log |
| **Press** | Gaming sites (Sportskeeda, games.gg, TheSpike, iGeeksBlog), mostly guide writers | TSB KJ update notes |
| **Lead** | A DevForum or forum opinion, or a single fan claim | "teaming makes me quit" |
| **Design reference** | Fighting-game vocabulary from a well-known community glossary | hitstop, okizeme, burst |
| **Proposal** | Original adaptation for SMASH; untested | every "Application" section |

No gameplay footage was watched in this track, no game was played, and no developer interview was found (one search for interviews returned only guide sites). Every timing below is a wiki or press claim unless it is labeled platform data.

## Sources read in full or in the sections cited
**Roblox platform APIs (platform data, fetched 2026-10-25)**
- `games.roblox.com/v1/games?universeIds=` for The Strongest Battlegrounds (universe 3808081382), Jujutsu Shenanigans (3508322461), Heroes Battlegrounds (4568630521), Untitled Boxing Game (4730278139), Blox Fruits (994732206), Deepwoken (1359573625), RIVALS (6035872082), Blade Ball, Anime Ability Arena (10399136326) and Untitled Battlegrounds (7300280218): names, creators, descriptions, visits, current players, favourites, server size, created and updated dates.
- `games.roblox.com/v1/games/votes`: likes and dislikes.
- `badges.roblox.com/v1/universes/{id}/badges`: badge names and award counts (TSB kill milestones, JJS first kill).
- `apis.roblox.com/game-passes/v1/universes/{id}/game-passes`: pass names and prices for TSB, JJS, HBG, UBG and Anime Ability Arena.

**Community wikis (Fandom MediaWiki API, wikitext read)**
- Jujutsu Shenanigans: Controls & Mechanics with its Combat, Movement, Mechanics and Quality-of-Life templates; Tips & Techs; Gamemodes (Duels, Binding Vows, Ranked, Custom Servers, Roulette); Domain Expansion; Update Log and the V1.90-V1.81 page; Shop; Achievements and Quests; Settings; Taunts; Dummy; Interactables; Titles; Characters; Vessel; Skill Builder; Events. https://jujutsu-shenanigans.fandom.com/
- Heroes Battlegrounds: main page, Dash, Techniques, Mastery, Ranked, Pity, Gamepasses, VIP, Early Access, Ultimate Mode, Playstyles, Tier List, Combos, Update Log (2023 section), Cosmetics, Emotes, Weakest Dummy, Structures and Objects, Removed Content. https://heroes-battlegrounds.fandom.com/
- The Strongest Battlegrounds (a small fan wiki of 19 pages): The Strongest Hero, Hero Hunter. https://the-strongest-battlegrounds.fandom.com/
- Deepwoken: the Combat page (served from the "Posture" title), Combat Tag. https://deepwoken.fandom.com/
- Blox Fruits: PvP mechanics, Combos, Stun, Bounty/Honor System, Instinct, Dash. https://blox-fruits.fandom.com/
- Untitled Boxing Game (a small fan wiki): controls, Block, Dash, M1, M2, Perfect dodges, Styles, Ultimate, Counter, Kimura, Smash. https://untitledboxinggame.fandom.com/

**Press**
- games.gg, TSB combat guide: https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- Sportskeeda, TSB KJ Update patch notes (December 2024): https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- Sportskeeda, 5 things to know before playing TSB: https://www.sportskeeda.com/roblox-news/5-things-know-playing-roblox-the-strongest-battlegrounds
- TheSpike fighting games list: https://www.thespike.gg/roblox/best-roblox-games/best-fighting-games ; iGeeksBlog: https://www.igeeksblog.com/best-roblox-fighting-games/
- RoWatcher trend pages (third-party sampling of the Roblox API): https://rowatcher.com/games/3808081382/the-strongest-battlegrounds/dying and https://rowatcher.com/games/3508322461/jujutsu-shenanigans/dying

**Leads**
- DevForum: "What to expect in a Battlegrounds type game?" (2026-06), "What makes good combat?" (2022), "How do I go about making a combat system like TSB?" (2023), "Thoughts on my combat system?" (2025): https://devforum.roblox.com/t/4672287 , https://devforum.roblox.com/t/1999076 , https://devforum.roblox.com/t/2503882 , https://devforum.roblox.com/t/3555984

**Design reference and policy**
- Infil's Fighting Game Glossary (its data file was read): https://glossary.infil.net/
- Roblox Creator Hub, Paid random items: https://create.roblox.com/docs/production/monetization/paid-random-items

**Vault notes reused, not repeated:** [A 28 battlegrounds leads](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/28%20Battlegrounds-genre%20conventions%20as%20leads.md), [Deep Archive battlegrounds curriculum](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/Battlegrounds%20combat%20curriculum%20INDEX.md), [showcase visual observations](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/Battlegrounds%20showcase%20visual%20observations.md), [Paid random rewards and eligibility](../../Development%20Studies/Economy%20and%20progression/Paid%20random%20rewards%20and%20eligibility%20boundaries.md).

## Not reached
Reddit (plain fetches were blocked and the mirror returned by search was offline), YouTube footage, Discord update channels, Trello boards and any developer interview. TSB has no large fan wiki, so its numbers come from one guide site and two small wiki pages.

## Failure checklist
- [ ] A note quotes a wiki timing as if it were measured.
- [ ] Visits are treated as unique players (they count sessions).
- [ ] A single DevForum post is called "the community view".
- [ ] A competitor's numbers are copied into SMASH without a test.

## Evidence limits
Wikis drift after every patch. Platform data is one snapshot taken on 2026-10-25. Press guides disagree on details: one lists TSB M1 damage as 3/3/4/5 %, the fan wiki as 14 % per chain.

## Next exercise
Pick the three numbers SMASH would borrow first (M1 chain downtime, side-dash cooldown, escape resource fill). Capture 60 fps footage of TSB and JJS, measure them frame by frame, and add a "measured" column to [04](04%20Matrix%20-%20M1%20chain%20specifications.md) and [06](06%20Matrix%20-%20dash%20and%20mobility.md).

Related: [Track G index](INDEX.md) · [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Gaps and next research](68%20Gaps%20and%20next%20research.md)
