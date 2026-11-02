---
title: "How Roblox recommendations rank a game"
tags: [research, roblox, discovery, recommendation, growth]
date: 2026-10-25
status: research-complete-implementation-false
---
# How Roblox recommendations rank a game

**Purpose.** Know what Roblox's Home "Recommended for You" (RFY) actually measures, so SMASH work targets the signals that bring organic players.

## Mechanism
From Roblox's Discovery page and FAQ:
- RFY works in two stages. **Retrieval** picks candidate games per user using engagement, retention and monetisation signals; even a small number of plays from any source can get a game considered. **Ranking** decides how far a game spreads, and that depends **only on users who arrived organically from RFY**. Users from ads, search, friends, social media or curation do not count toward ranking.
- **Most important signals**: play-through rate (users who play after seeing the tile), first-play bounce rate (leaving after a short first session, measured as a 61-180 s average; a negative signal), play days per user (Day 1, Day 2-7 and Day 8-28 averages), playtime per user (capped at 60 minutes per user per game per day).
- **Important signals**: intentional co-play days (returning with friends via joins, invites or private servers), qualified play sessions per user, spend days per user, Robux spent per user.
- Signals are **per-user averages**, so small games with engaged users are not disadvantaged.
- Explore and expand: a spike of new users after an update is the system testing; good cohorts lead to more distribution.
- Impressions also depend on seasonality (weekly peak usually Saturday; summer, holidays) and on competitors improving faster.
- No penalty for a weak start: the system keeps re-testing with new users.
- A game that is strong in only retention or only monetisation still gets impressions; both together get broader reach. If retention is low, fix core gameplay first.
- A custom thumbnail is required for Home recommendation impressions.

## Application to Smash Universe
Map signals to SMASH levers:

| Signal | SMASH lever |
| --- | --- |
| Play-through rate | icon, thumbnails, title, genre accuracy ([38](38%20Thumbnails%20icons%20and%20video%20that%20match%20the%20game.md)) |
| First-play bounce (61-180 s) | loading time, lobby-to-first-fight time ([37](37%20Play-through%20rate%20and%20first-play%20bounce.md)) |
| Play days per user | dailies, weeklies, daily shop, events ([40](40%20Retention%20D1%20D7%20D30%20for%20SMASH.md)) |
| Playtime per user (cap 60 min/day) | rounds that flow; no padding beyond an hour helps ranking |
| Co-play days | invites, parties, private servers, friend matchmaking ([47](47%20Social%20features%20and%20co-play%20days.md)) |
| Spend days, Robux per user | honest shop value; small repeat purchases over rare big ones |

Because ranking uses only organic RFY users, judge changes on the Home Recommendations dashboard tab, not on total DAU.

## Failure checklist
- [ ] Growth plans rely on ads expecting them to lift RFY ranking (they do not count).
- [ ] Sessions padded past an hour to "increase playtime" (capped).
- [ ] Changes judged by overall DAU during a holiday spike.
- [ ] Default thumbnail (ineligible for Home recommendations).
- [ ] Monetisation pushed before retention is healthy.

## Sources
- Roblox, Discovery (two-stage RFY, key signals table, explore/expand, best practices, issues that limit exposure): https://create.roblox.com/docs/discovery. Read in full.
- Roblox, Discovery FAQ: https://create.roblox.com/docs/discovery-faq. Read in full.
- Local: [Acquisition quality beyond raw joins](../../Development%20Studies/Analytics%20and%20live%20operations/Acquisition%20quality%20beyond%20raw%20joins.md).

## Evidence limits
Roblox says signals and weights change over time; this reflects the docs as of 2026-10-23. SMASH's own Home Recommendations data was not viewed.

## Next exercise
With the owner, open Creator Hub > Analytics > Acquisition > Home Recommendations and record the four most important signals against benchmark, as a baseline for the next update.

Related: [Track L index](INDEX.md) · [37 First-play bounce](37%20Play-through%20rate%20and%20first-play%20bounce.md) · [39 Metadata penalties](39%20Genre%20metadata%20and%20discovery%20penalties.md) · [45 Creator Rewards](45%20Creator%20Rewards%20and%20what%20actually%20earns.md)
