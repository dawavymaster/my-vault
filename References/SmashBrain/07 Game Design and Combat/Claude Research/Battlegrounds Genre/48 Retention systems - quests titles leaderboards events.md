---
title: "Retention systems: quests, titles, leaderboards and events"
tags: [research, battlegrounds, genre, retention, quests, leaderboards, events, deep-dive]
date: 2026-10-25
---
# Retention systems: quests, titles, leaderboards and events

**Purpose.** List what brings genre players back besides the fighting itself, and compare with SMASH's existing quests and boards. Read this before adding a return reason.

## What the genre uses (community wikis)
- **Daily and weekly quests (JJS):** three dailies ($15 each) and three weeklies ($100 each), completable only in public servers. The pool mixes general goals ("deal 300 damage", "land 5 counters", "use burst 5 times", "get 3 kills in one awakening") with character goals that teach a kit's signature trick ("parry Garuda Rebound", "get a kill with Brute Force's black flash", "perfect block Triple Sentence 15 times").
- **Daily mastery quests (HBG):** 4-5 % mastery per day, with a 35-Robux skip.
- **Titles from leaderboards (JJS):** all-time kill ranks 1-3 get "THE STRONGEST OF HISTORY/TODAY/AVAILABLE"; weekly ranks 1-6 get grades ("SPECIAL GRADE" to "GRADE 3"). Titles float over the name and show in chat.
- **Visible status in the world:** HBG top-20 GUI over heads, killstreak crown at 10+, monthly statues of the top-3 ranked players in the ranked lobby; TSB leaderboard statues; JJS billboards anyone can repaint after enough kills.
- **Achievements (JJS, added V1.57)** and badges (TSB secret badges like "Stargazer", seeing the aurora; "Da Crab").
- **Seasonal events:** JJS ran 9 events in about two years (Christmas, New Year countdown with a free emote at midnight, April Fools "Everything Update" that brought back an old map, Halloween map tint, a collab); TSB's KJ update added a snow map with snowball fights and meteor badges; HBG has Halloween and Winter currencies for cosmetics.
- **Daily login hooks:** JJS's pet-the-cat reward rises with consecutive days ($5 to $10).
- **Codes:** every game uses redeemable codes for currency or emotes.

## Application to Smash Universe
SMASH has daily and weekly quests (3 daily, 5 weekly, Mega Pack for all weeklies), Hall of Legends boards and an economy.
- **Proposals:** (1) add **hero-specific quests** that teach each hero's signature move (JJS model), replacing some generic "deal damage" goals; (2) **titles** from weekly KO and win ranks shown over names; (3) a **statue of last week's top player** in the Hall of Justice lobby, which fits "scream heroes" and SMASH's existing statue system; (4) seasonal map dressing on Metropolis (snow, Halloween) as low-cost events.
- Keep quests public-server only and server-validated (already true).

## Failure checklist
- [ ] Quests can be completed on bots or in private test spawns.
- [ ] Titles reward only all-time totals, so new players can never earn one (weekly ranks fix that).
- [ ] Events change maps in ways that break combat routes.
- [ ] Login streak rewards punish missing a day harshly.

## Sources
- JJS Achievements and Quests: https://jujutsu-shenanigans.fandom.com/wiki/Achievements ; Titles: https://jujutsu-shenanigans.fandom.com/wiki/Titles ; Events: https://jujutsu-shenanigans.fandom.com/wiki/Events ; Shop (pet streak): https://jujutsu-shenanigans.fandom.com/wiki/Shop
- HBG Mastery, Ranked and update log (v1.2 top-20 GUI, v2.6 crown, v4.2 statues): https://heroes-battlegrounds.fandom.com/wiki/Mastery , https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- TSB badges (platform data) and KJ update (snow map): `https://badges.roblox.com/v1/universes/3808081382/badges` , https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- SMASH: [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Leaderboards](../../SMASH%20Systems/Leaderboards.md), [Match flow](../../SMASH%20Systems/Match%20flow.md) (lobby statues), [Studio Mastery 08 reasons to return](../../Studio%20Mastery/Player%20Experience%20and%20Production/08%20Design%20reasons%20to%20return%20that%20respect%20time%20away.md)

## Evidence limits
Feature descriptions; no retention numbers published for any of these games.

## Next exercise
Write three hero-specific quests for each Common hero (Spider-Man, Batman, Green Arrow) that require their signature ability, with server-side triggers, and test that they can't complete in the tutorial.

Related: [Track G index](INDEX.md) · [47 Onboarding](47%20Genre%20onboarding%20and%20the%20kill-badge%20funnel.md) · [49 Live ops](49%20Live%20ops%20cadence%20and%20early%20access.md) · [10 Progression](10%20Matrix%20-%20progression%20and%20character%20unlocks.md)
