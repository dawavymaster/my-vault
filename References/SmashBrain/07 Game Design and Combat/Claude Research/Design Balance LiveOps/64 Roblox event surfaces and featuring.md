---
title: "Roblox event surfaces and featuring"
tags: [research, liveops, events, roblox, discovery]
date: 2026-10-25
status: research-complete-implementation-false
---
# Roblox event surfaces and featuring

**Purpose.** Use Roblox's built-in event pages, notifications and featuring programs to make SMASH events visible on and off the platform.

## Mechanism
Roblox Experience events and updates:
- Create in Creator Hub > Engagement > Events & Updates. Up to **10 ongoing or upcoming events**. Fields: thumbnail (a unique one beats reusing the game thumbnail), category, title, subtitle, description, start and end, the place players spawn in, privacy (keep private until ready).
- Events appear on the game's details page (Join Event / Notify Me), on a shareable event details page, and on group pages (featurable in the About section).
- **Notify Me** sends a stream notification when the event starts; players can opt into push notifications.
- **Trending Events in Experiences** chart: active event started within 7 days, at least 1,000 RSVPs, public.
- **Event attribution**: `Player:GetJoinData().GameJoinContext.EventId` tells the server a player came from the event, so the game can greet them or route them.
- **Off-Platform Featuring**: submit an event at least 7 days before it starts (creator 13+ with email); best events last 7-30 days and show something new; selected events appear in places like app stores and Roblox marketing, with a performance report afterwards. Selection uses DAU growth, playtime, retention, monetisation, trends and seasonality.
- Discovery page: a **Live Events** sort on Home lists games running limited-time events with quests and rewards.

Platform-wide events (Roblox-run, such as the anniversary "The Hunt" in September 2026) involve selected games; how games are chosen is not documented in what was read.

## Application to Smash Universe
- Create an event page for every themed event and content drop, with a unique thumbnail.
- Use event attribution to drop event joiners straight into the event map or show the event shop.
- Plan the RSVP push (Notify Me) at least a week ahead in Discord via the game page links and in the lobby, aiming for the 1,000 RSVP chart threshold for bigger events.
- Submit major updates (2v2 release, season start) for Off-Platform Featuring 7+ days ahead.
- Keep metadata accurate: event descriptions must match what is actually in the game.

## Failure checklist
- [ ] Event set public before the content is in the build.
- [ ] Event thumbnail is the default game thumbnail.
- [ ] Event joiners land in the normal lobby with no sign of the event.
- [ ] Off-platform submission edited after submitting (may affect eligibility).
- [ ] More than 10 events queued.

## Sources
- Roblox, Experience events and updates: https://create.roblox.com/docs/production/promotion/experience-events. Read in full.
- Roblox, Discovery (Live Events sort; experience events): https://create.roblox.com/docs/discovery. Read.
- Pro Game Guides, The Hunt 2026 games list: https://progameguides.com/roblox/roblox-the-hunt-2026-games-list/ (fan guide; lead only).
- Local: [Match flow](../../SMASH%20Systems/Match%20flow.md).

## Evidence limits
How Roblox selects games for platform events was not found. RSVP threshold and featuring rules may change.

## Next exercise
Draft the event page fields (title, subtitle, description, thumbnail brief) for the next SMASH content update.

Related: [Track L index](INDEX.md) · [63 Event currency](63%20Events%20with%20their%20own%20currency%20and%20shop.md) · [48 Notifications](48%20Experience%20notifications%20and%20update%20announcements.md) · [66 Calendar](66%20Live-ops%20calendar%20template.md)
