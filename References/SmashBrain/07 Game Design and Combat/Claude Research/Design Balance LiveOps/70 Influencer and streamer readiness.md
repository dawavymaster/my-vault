---
title: "Influencer and streamer readiness"
tags: [research, growth, influencers, marketing, roblox]
date: 2026-10-25
status: research-complete-implementation-false
---
# Influencer and streamer readiness

**Purpose.** Make SMASH easy and attractive for YouTubers and streamers to feature, since many Roblox players follow creators into new games.

## Mechanism
- **Design for Roblox**: many users count Roblox and YouTube as their top two content platforms and follow favourite YouTubers into new games. Ask whether a streamer could make fun content, involve friends or other streamers, and whether you can make their job easier; Brookhaven's "Creator Cam" hides UI for recording.
- **Acquisition analytics**: partner with creators and influencers; create **Share Links** to track which channels bring users who stay (qualified plays, 7-day playtime, D7, 30-day revenue per user).
- **Creator Rewards**: Share Links that bring new or reactivated users can earn Audience Expansion rewards (game must hold 100+ DAU for 60 days); Roblox's Video Stars program members can also earn ([45](45%20Creator%20Rewards%20and%20what%20actually%20earns.md)).
- **Thumbnails**: video thumbnails must show real gameplay ([38](38%20Thumbnails%20icons%20and%20video%20that%20match%20the%20game.md)).
- **Community Standards**: paid promotion counts as advertising subject to Roblox's Advertising Standards.

## Application to Smash Universe
SMASH strengths for content: cinematic G ultimates, recognisable crossover heroes, pack openings, six-way chaos.
Readiness list:
1. **Creator mode**: a toggle (for verified creators or private servers) that hides HUD clutter, frees the camera and slows nothing. Owner rules on readable UI still apply to normal play.
2. **Private servers** cheap or free for recording ([55](55%20Private%20servers%20priced%20for%20friends.md)).
3. **Share Links** per creator, to compare who brings players that stay.
4. **Spectate** a friend's round (with care for information fairness: [Spectator information and combat boundaries](../../Development%20Studies/Game%20design/Spectator%20information%20and%20combat%20boundaries.md)).
5. **Creator codes**: avoid revenue-sharing codes outside Roblox systems (off-platform sales and promotional rules); thank creators with in-game cosmetics or features instead.
6. **Pack openings on stream**: odds must already be correct and visible ([51](51%20Character%20Pack%20paid%20random%20item%20audit.md)); a streamer's audience includes many children, so avoid hype that pushes viewers to buy.

## Failure checklist
- [ ] No way to hide the HUD for recording.
- [ ] Creators paid in ways that bypass Roblox systems.
- [ ] Share Links not created, so creator impact is unknown.
- [ ] Streamers given hidden pack luck for exciting openings (deceptive; see [52](52%20Pack%20luck%20pity%20and%20per-player%20odds.md)).
- [ ] Creator spectating leaks enemy positions in competitive play.

## Sources
- Roblox, Design for Roblox (influencers; Creator Cam example): https://create.roblox.com/docs/production/game-design/design-for-roblox. Read.
- Roblox, Acquisition (external sources; share links funnel): https://create.roblox.com/docs/production/analytics/acquisition. Read in full.
- Roblox, Creator Rewards: https://create.roblox.com/docs/creator-rewards. Read.
- Roblox Community Standards (Advertising): https://about.roblox.com/community-standards.
- Local: [Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md).

## Evidence limits
No SMASH creator partnerships are documented. The creator-mode idea is a proposal.

## Next exercise
Spec the creator-mode toggle: who can use it, what it hides, and how it is enabled without exposing admin tools.

Related: [Track L index](INDEX.md) · [45 Creator Rewards](45%20Creator%20Rewards%20and%20what%20actually%20earns.md) · [38 Thumbnails](38%20Thumbnails%20icons%20and%20video%20that%20match%20the%20game.md) · [Treat spectator and replay presentation as an audience-specific state handoff](../../Studio%20Mastery/Player%20Experience%20and%20Production/69%20Treat%20spectator%20and%20replay%20presentation%20as%20an%20audience-specific%20state%20handoff.md)
