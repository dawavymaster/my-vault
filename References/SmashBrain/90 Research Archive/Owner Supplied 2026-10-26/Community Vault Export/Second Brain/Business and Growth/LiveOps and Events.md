> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/marketing]
---
# LiveOps and Events

**Summary:** LiveOps means running a game after launch: regular content drops, limited-time events, and bug-fix releases that keep players coming back. Roblox's **Events & Updates** tool puts events in front of players on the platform. ([LiveOps essentials](https://create.roblox.com/docs/en-us/production/game-design/liveops-essentials.md), [Experience events](https://create.roblox.com/docs/en-us/production/promotion/experience-events.md), checked 2026-10-23)

## LiveOps cadence (from [LiveOps essentials](https://create.roblox.com/docs/en-us/production/game-design/liveops-essentials.md), checked 2026-10-23)
- Plan a **regular content cadence**, weekly to monthly, built on systems you already have (new items, quests, limited modes).
- Add **major updates** less often, plus quality-of-life (QoL) changes and **bug fixes**.
- Prioritize bugs by **severity, effort, and number of players affected**. See [[Bug Fixing and QA Playbook]].
- The monetization docs call weekly updates ideal and monthly the minimum. ([Monetization docs](https://create.roblox.com/docs/production/monetization), checked 2026-10-23)

## Events & Updates tool (from [Experience events](https://create.roblox.com/docs/en-us/production/promotion/experience-events.md), checked 2026-10-23)
- Up to **10** ongoing or upcoming events per game.
- **Trending Events:** needs **1,000+ RSVPs** and must have started within the past **7 days**.
- **Update notifications:** up to **60 characters**, at most once every **3 days**.
- **Off-Platform Featuring:** submit at least **7 days** ahead. The creator must be **13+**. The best-performing events run **7 to 30 days**.
- In code, a player who joins from an event has an `EventId` in `player:GetJoinData().GameJoinContext`. Use it to greet them or send them to the event area.

## Event checklist
- [ ] Pick a theme and dates (7 to 30 days). Create the event in Creator Hub at least 7 days before it starts if you want featuring.
- [ ] Make an event thumbnail. See [[Thumbnails and Icons (Second Brain)|Thumbnails and Icons]].
- [ ] Add a limited-time product or pass. Discounts must be real and timers honest. See [[Roblox Policies and Age Guidelines]].
- [ ] Post a 60-character update notification on launch day.
- [ ] Share the event link on socials. See [[Social Media Marketing]].
- [ ] Optional: run an ad campaign for lapsed players. See [[Advertising and Sponsorships]].
- [ ] Test before going live. See [[Bug Fixing and QA Playbook]].
- [ ] After the event, compare D1/D7 and revenue against the previous period. See [[Analytics and Retention Metrics]].

## Related
- [[Analytics and Retention Metrics]] · [[Social Media Marketing]] · [[Business and Growth Home]]
- Drive Import: h_live_ops_events_updates, a_seasonal_event_marketing

## Sources
- [LiveOps essentials](https://create.roblox.com/docs/en-us/production/game-design/liveops-essentials.md), checked 2026-10-23
- [Experience events](https://create.roblox.com/docs/en-us/production/promotion/experience-events.md), checked 2026-10-23
- [Monetization overview](https://create.roblox.com/docs/production/monetization), checked 2026-10-23
