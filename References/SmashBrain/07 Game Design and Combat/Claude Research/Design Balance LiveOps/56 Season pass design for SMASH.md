---
title: "Season pass design for SMASH"
tags: [research, monetization, liveops, season-pass, progression]
date: 2026-10-25
status: research-complete-implementation-false
---
# Season pass design for SMASH

**Purpose.** Outline a SMASH season pass that adds a mid-term goal and a reason to play weekly, funds development honestly, and never sells combat power.

## Mechanism
Roblox's Season pass design page (plus Monetization foundations and Content updates):
- **Goals**: core-loop alignment (missions touch every system), motivation (manageable missions, variety, visible progress, rewards matching effort), comprehension (automatic enrolment; clear UI with progress, rewards, time left), anticipation (a worthwhile final reward).
- **Parameters**: about one month per season as a starting point; at least a one-week rest between seasons (prevents burnout and gives the team time); about ten tiers to start.
- **Tier rewards**: wanted but not too valuable (consumables, small currency, small cosmetics). A brand-new **final reward**, ideally retired afterwards for exclusivity, shown as a 3D model in the world.
- **Claiming**: a claim button in the pass UI (players notice what they got and revisit the UI), with a badge on the button; auto-award anything unclaimed at season end.
- **Free and premium tracks**: free for everyone; premium is a paid superset. Upgrading mid-season should grant all premium rewards already earned.
- **Missions**: new ones unlock daily and reset daily; vary category and difficulty (easy, medium, hard); rarely repeat; **never require spending hard currency**; premium players get bonus missions visible to all.
- **Future**: add missions for new features, cooperative missions, a **double-XP catch-up in the final week**, weekly hard missions.
- Roblox ships a beta **Season Passes feature package** (requires Core and Missions packages; premium track tied to a game pass id).

## Application to Smash Universe
Draft "Season 1" shape:
- Length 4 weeks + 1 week rest; 10 tiers.
- Missions mapped to SMASH systems: vanquish heroes, successful parries, ultimates landed, damage dealt, play two different heroes, play on each map, invite a friend into a round (social), finish dailies. Reuse the existing quest objective pool ([Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md)).
- Free track: Credits, a banner, a voice-line or emote, a common skin recolour.
- Premium track (game pass): skins, a kill effect within non-mesh VFX rules, profile frames.
- Final reward: an exclusive skin for a popular hero, shown on a lobby plinth in the Hall of Justice (in-world showcase).
- Final week: double season XP.
- No hero unlocks only in premium (keeps heroes off a paywall), no stat items, no packs as rewards in premium (paid track granting random items would fall under paid random item rules).
Fit with current systems: SMASH already has dailies and weeklies with Mega Pack rewards; the season pass should *add* XP to these rather than replace them, so players are not overloaded with three progress bars of chores ([41](41%20Session%20length%20and%20natural%20stopping%20points.md)).

## Failure checklist
- [ ] Missions take longer than an average session.
- [ ] Premium track includes heroes or stat boosts.
- [ ] Paid track rewards include packs (paid random items).
- [ ] No catch-up, so late joiners can't finish and don't buy.
- [ ] Final reward is a recolour of an existing skin.

## Sources
- Roblox, Season pass design: https://create.roblox.com/docs/production/game-design/season-pass-design. Read in full.
- Roblox, Monetization foundations (season pass characteristics): https://create.roblox.com/docs/production/game-design/monetization-foundations. Read in full.
- Roblox, Season passes feature package: https://create.roblox.com/docs/resources/feature-packages/season-passes. Setup and configuration sections read.
- Local: [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Season progression and realistic commitment](../../Development%20Studies/Economy%20and%20progression/Season%20progression%20and%20realistic%20commitment.md).

## Evidence limits
The draft is a proposal with no XP numbers yet; Roblox's tier-balance calculator spreadsheet was not downloaded.

## Next exercise
Draft XP per mission and per tier so an average player (about 30 minutes a day, 5 days a week) finishes 10 tiers in about 3.5 weeks.

Related: [Track L index](INDEX.md) · [57 Subscriptions and VIP](57%20Subscriptions%20and%20VIP%20without%20pay-to-win.md) · [62 Cadence](62%20LiveOps%20update%20types%20and%20sustainable%20cadence.md) · [66 Calendar](66%20Live-ops%20calendar%20template.md)
