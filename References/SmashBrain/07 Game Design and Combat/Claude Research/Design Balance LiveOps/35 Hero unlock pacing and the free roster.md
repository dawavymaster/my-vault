---
title: "Hero unlock pacing and the free roster"
tags: [research, design, progression, roster, economy]
date: 2026-10-25
status: research-complete-implementation-false
---
# Hero unlock pacing and the free roster

**Purpose.** Check how long a non-paying SMASH player takes to unlock heroes, and whether the pace keeps them playing or makes them quit.

## Mechanism
Roblox's progression guidance:
- Players need short, mid and long goals (Onboarding, Engagement, Quest design).
- If progression is too fast, content runs out; too slow, motivation dies (Retention: D7 is about the progression system; measure how long users take to reach each level).
- Make sure enough content is available upfront that the first session is fun without unlocking (Engagement).
- Dailies give a reliable resource drip that encourages returning (Quest design).
Roblox's paid-random-items policy adds that a random unlock path needs an alternative for ineligible players ([51](51%20Character%20Pack%20paid%20random%20item%20audit.md)).

## Application to Smash Universe
Facts ([Match flow](../../SMASH%20Systems/Match%20flow.md), [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Economy shop and skins](../../SMASH%20Systems/Economy%20shop%20and%20skins.md)):
- Start: 900 Credits; free Commons: Spider-Man, Batman, Green Arrow (3 of 60).
- Earning: 75 per completed round (45 s minimum), 125 for a win, 25 per player KO (rate limited), dailies 150 each (3/day), weeklies 300 each (5/week).
- Pack: 1,750 Credits; duplicates (including Commons) refund 150.

Rough free-player pace (assumptions: 8 rounds a day, 1 win, 3 player KOs, all dailies):
- Per day: 8 x 75 + 125 + 3 x 25 + 3 x 150 = 600 + 125 + 75 + 450 = 1,250 Credits.
- Weeklies add about 1,500 per week (about 214 per day) plus one Mega Pack.
- So roughly one pack every 1.2 days, plus a weekly Mega Pack.
- A pack is a Common (counts as duplicate, refund 150) half the time, so about half of packs unlock nothing new early on. Unlocking all 57 non-Common heroes by packs alone takes many months, and the last few take far longer because duplicates pile up (coupon-collector effect).

Implications:
- Early unlocks feel fine; late collection becomes a grind dominated by duplicates. Mitigations: duplicate protection after N duplicates, a Credits shop to buy a specific hero directly at an EV-based price ([53](53%20Direct%20purchase%20priced%20by%20expected%20value.md)), or "shards" from duplicates toward a chosen hero.
- Three free Commons in one family each is thin for choice; a rotating free hero of the week gives variety and doubles as a trial ([28](28%20Power%20creep%20and%20the%20new-hero%20launch%20window.md)).

## Failure checklist
- [ ] New players never unlock a second hero in their first two sessions.
- [ ] Duplicate rate makes late packs feel worthless.
- [ ] No deterministic path to a specific hero.
- [ ] Earning pace changes are made without recalculating this table.
- [ ] Unlock pace for payers and non-payers diverges so far that non-payers feel locked out of most of the game.

## Sources
- Roblox, Retention (D7 and progression distribution): https://create.roblox.com/docs/production/analytics/retention. Read in full.
- Roblox, Engagement: https://create.roblox.com/docs/production/analytics/engagement. Read in full.
- Roblox, Introduction to quest design (resource drip): https://create.roblox.com/docs/production/game-design/introduction-to-quest-design. Read in full.
- Local: as listed above, plus [Session earning pace and reachable goals](../../Development%20Studies/Economy%20and%20progression/Session%20earning%20pace%20and%20reachable%20goals.md), [Duplicate compensation and perceived value](../../Development%20Studies/Economy%20and%20progression/Duplicate%20compensation%20and%20perceived%20value.md).

## Evidence limits
The daily-play assumptions are invented; real session counts are unknown. The duplicate maths ignores how many heroes sit in each rarity tier, which was not available.

## Next exercise
Get the count of heroes per rarity tier from Shop192 (read-only) and simulate packs-to-full-collection for a free player in a small script, reporting median days.

Related: [Track L index](INDEX.md) · [53 Direct purchase](53%20Direct%20purchase%20priced%20by%20expected%20value.md) · [43 Economy events](43%20Economy%20events%20for%20Credits%20sources%20and%20sinks.md) · [Guaranteed progression alongside collections](../../Development%20Studies/Economy%20and%20progression/Guaranteed%20progression%20alongside%20collections.md)
