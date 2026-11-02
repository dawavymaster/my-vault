---
title: "Experience notifications and update announcements"
tags: [research, roblox, notifications, liveops, ethics]
date: 2026-10-25
status: research-complete-implementation-false
---
# Experience notifications and update announcements

**Purpose.** Bring lapsed SMASH players back with Roblox's notification tools in ways players welcome and Roblox allows.

## Mechanism
Two systems:
1. **Update announcements** (Creator Hub > Events & Updates, old updates form): sent to everyone who opted into the game's notifications, 60 characters, at most once every three days. Stats: views, visit rate, unfollow rate. Best practice: specific, exciting, accessible news; not "bug fixes"; don't flood.
2. **Experience notifications** (personalised, via the Open Cloud package from the Creator Store, sent from server scripts):
   - Only to opted-in users **13+**. Game needs 100+ visits and no moderation.
   - Strings created in Creator Hub (99 characters, parameters like {userId-friend}, {experienceName}); a `MOMENT` type; optional launch data (200 bytes) and analytics category.
   - **One notification per user per day per game**; a spam system limits reach based on engagement, so delivery is not guaranteed.
   - Content must be personalised and actionable ("You're 2 races away from the weekly challenge"), not generic ads ("New cars just dropped!").
   - **Prohibited dark patterns**: disguised ads, false time pressure, bait-and-switch free items, tricking into purchases. Never require notifications to play.
   - `ExperienceNotificationService:PromptOptIn()` shows a standard prompt to 13+ users who haven't opted in and haven't seen it in 30 days.

## Application to Smash Universe
Good SMASH notifications (personalised, actionable, honest):
- "You're 1 weekly quest from your Mega Pack." (true and actionable; parameters fill the count)
- "{friend} just beat your KO record on Kahndaq." (friend mention requires friendship and privacy setting)
- "Your free hero trial for {hero} ends tomorrow." (only if a trial system exists)
Bad: "50% off packs, today only!" (ad plus time pressure), "Free Mythical waiting!" (bait).

Opt-in prompt timing: after a satisfying moment (claiming a daily reward or finishing the first weekly), never during the first session's first minutes.

Update announcements: one per content update, e.g. "New hero Aquaman + Kahndaq night event" (fits 60 characters).

## Failure checklist
- [ ] Notifications sent to all players with the same generic text.
- [ ] Pack sales or time-limited offers pushed by notification.
- [ ] Opt-in prompt shown on first join.
- [ ] Gameplay or rewards gated on enabling notifications.
- [ ] Announcements more often than real updates (unfollow rate rises).

## Sources
- Roblox, Experience notifications: https://create.roblox.com/docs/production/promotion/experience-notifications. Read in full.
- Roblox, Experience events and updates (update announcements): https://create.roblox.com/docs/production/promotion/experience-events. Read in full.
- Local: [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md).

## Evidence limits
Whether SMASH has notification strings set up is unknown. Example texts are proposals and still pass through Roblox text filtering.

## Next exercise
Draft five notification strings with parameters, check each against the four prohibited patterns, and map each to the server event that would trigger it.

Related: [Track L index](INDEX.md) · [26 Patch notes](26%20Patch%20notes%20that%20explain%20intent.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md) · [64 Event surfaces](64%20Roblox%20event%20surfaces%20and%20featuring.md)
