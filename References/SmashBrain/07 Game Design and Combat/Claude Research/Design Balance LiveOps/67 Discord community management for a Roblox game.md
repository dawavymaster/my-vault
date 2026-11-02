---
title: "Discord community management for a Roblox game"
tags: [research, community, discord, moderation, policy]
date: 2026-10-25
status: research-complete-implementation-false
---
# Discord community management for a Roblox game

**Purpose.** Run a SMASH Discord that gathers feedback, announces updates and stays safe, while respecting Roblox's strict rules about linking off-platform.

## Mechanism
**Roblox rules for linking:**
- Community Standards: no URLs to external sites or services anywhere except through the **Social Links** feature on the game, group or user pages. Games made solely to send users off Roblox are banned.
- Social Links: up to three links per game page (Discord is one allowed type), added by a creator who verified age 16+; links are visible only to users verified 16+. In-game text may say "Join our community server, links on our game page", never show an invite code or URL.
- Experience notifications and Community Standards also prohibit Robux prizes and off-platform promotional sales.

**Discord guidance:**
- Turn on Community mode for welcome screen, rules screening, announcement channels, Server Insights; requires verified email to post and an explicit media filter. Set default notifications to mentions only.
- Recruit moderators from active members; publish clear rules suited to the community's purpose; run regular events; keep owners and mods visible.
- Moderator guidelines (Discord's moderation article): a guidelines channel covering how to judge subjective rules, how to log warnings, what each mod channel is for; lead by example; enforce the spirit of rules; be consistent, neither pushover nor overly strict; progressive discipline for ordinary offences, immediate bans for bad-faith actions (slurs, predatory comments, spam, doxxing); new moderators need onboarding.
- Discord's own Terms set a minimum age of 13 (general knowledge; check Discord's current terms).

## Application to Smash Universe
Server layout (proposal):
- **#start-here** (rules, what SMASH is, no personal info, no trading of accounts or Robux);
- **#announcements** (patch notes, [26](26%20Patch%20notes%20that%20explain%20intent.md));
- **#feedback** with a template (what happened, which hero, platform) and **#bug-reports** with forum tags;
- **#balance-polls** for the five-bucket tier poll ([09](09%20Why%20tier%20lists%20form%20and%20how%20to%20manage%20them.md));
- **#clips** and **#fan-art**;
- **#events** (Discord events mirroring Roblox event pages);
- mod-only channels with the moderator guidelines and a warning log.
Safety rules given Roblox's young audience: no DMs from staff to minors about anything but support, no requests for Roblox passwords, no "free Robux" giveaways, scam warnings pinned, automod for links and slurs.

## Failure checklist
- [ ] Discord invite code shown inside the game or in a texture (Community Standards violation; texture text moderation risk).
- [ ] Giveaways of Robux or limited items (contest rules).
- [ ] Feedback accepted only from the loudest members.
- [ ] Moderators without written guidelines or a warning log.
- [ ] Staff promise features or dates in chat that later slip.

## Sources
- Roblox Community Standards (Directing Users Off-Platform; Contests and Sweepstakes): https://about.roblox.com/community-standards. Read.
- Roblox, Social media links: https://create.roblox.com/docs/production/promotion/social-media-links. Read in full.
- Discord, "Developing Moderator Guidelines": https://discord.com/moderation/1500000178021-302:-Developing-Moderator-Guidelines (summary).
- Discord blog, "Best practices for starting a great community on Discord": https://discord.com/blog/best-practices-for-starting-a-great-community-on-discord (summary).
- Mava, community management guide (third-party; lead): https://mava.app/blog/discord-community-management-the-ultimate-guide.

## Evidence limits
Discord's minimum-age and Community-mode requirements should be re-checked on Discord's own pages before setup. Whether SMASH already has a Discord was not checked.

## Next exercise
Write the #start-here rules text and the moderator guideline page, then check every line against Roblox's off-platform rules (the server can mention Roblox, but the game cannot link to it).

Related: [Track L index](INDEX.md) · [68 Feedback](68%20Turning%20player%20feedback%20into%20decisions.md) · [69 Tournaments](69%20Tournaments%20contests%20and%20prizes%20within%20Roblox%20rules.md) · [70 Influencers](70%20Influencer%20and%20streamer%20readiness.md)
