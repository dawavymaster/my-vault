---
title: "Session length and natural stopping points"
tags: [research, roblox, engagement, session, ethics]
date: 2026-10-25
status: research-complete-implementation-false
---
# Session length and natural stopping points

**Purpose.** Shape SMASH sessions so players stay because rounds are fun, and leave satisfied, rather than being held by pressure.

## Mechanism
- **Roblox Engagement**: average session time = total time / sessions; closely tied to retention. Get users to the fun in five minutes, avoid long tutorials, remove barriers to social play, give clear goals and progression that lasts.
- **Discovery**: playtime per user counts as a key signal but is capped at 60 minutes per user per game per day; play *days* per user is weighted alongside it. So a habit of several medium sessions across days matters more than one marathon.
- **Roblox Engagement** also warns that progression must not gate off the fun.
- **Season pass guidance**: missions should not consume a player's whole playtime; leave time to play as they like.
- **PEGI's 2026 criteria** (European ratings, not binding on Roblox) treat daily login rewards and streaks as at least PEGI 7, rising to 12 when missing play is punished, showing where regulators see pressure.

## Application to Smash Universe
SMASH's natural units: one round (5:00, owner 2026-10-24) plus voting and results (about 30 s). So a 30-minute session is about five or six rounds.
- **Session goals that fit 20-40 minutes**: three dailies (vanquish 4-6, parry 4-6, ultimates 1-2) are roughly a few rounds of normal play. Good.
- **Natural stopping point**: the results screen after a round should show "dailies done" and progress, then let the player leave happy. Avoid instantly auto-queuing with no pause.
- **No punishment for absence**: unclaimed daily and weekly rewards already auto-collect at reset (good; [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md)). Partial progress expiring is normal; avoid streak systems that wipe progress.
- **Don't pad**: lengthening waits to inflate playtime is pointless for ranking (capped) and raises bounce.

## Failure checklist
- [ ] Dailies require more than about 45 minutes for an average player.
- [ ] A login streak resets to zero after one missed day.
- [ ] Results screen pushes straight into the next round with an offer pop-up.
- [ ] Session time grows while play days fall (marathons from few players).
- [ ] Timers designed to make players wait or pay.

## Sources
- Roblox, Engagement: https://create.roblox.com/docs/production/analytics/engagement. Read in full.
- Roblox, Discovery (playtime cap 60 min/day; play days): https://create.roblox.com/docs/discovery. Read in full.
- Roblox, Season pass design (missions should not consume all playtime): https://create.roblox.com/docs/production/game-design/season-pass-design. Read in full.
- Osborne Clarke on the PEGI overhaul (play-by-appointment criteria): https://www.osborneclarke.com/insights/games-loot-boxes-get-16-plus-age-rating-europe-under-pegi-overhaul (law-firm summary).
- Local: [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Ending a session without punishment](../../Development%20Studies/Game%20design/Ending%20a%20session%20without%20punishment.md), [Give players a satisfying stopping point](../../Studio%20Mastery/Player%20Experience%20and%20Production/54%20Give%20players%20a%20satisfying%20stopping%20point%20without%20closing%20mastery.md).

## Evidence limits
How long SMASH dailies actually take was not measured. PEGI does not rate Roblox experiences; it is cited as a norm signal.

## Next exercise
Time how many rounds an average new player needs to finish each daily objective type at the lowest target.

Related: [Track L index](INDEX.md) · [40 Retention](40%20Retention%20D1%20D7%20D30%20for%20SMASH.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md) · [56 Season pass](56%20Season%20pass%20design%20for%20SMASH.md)
