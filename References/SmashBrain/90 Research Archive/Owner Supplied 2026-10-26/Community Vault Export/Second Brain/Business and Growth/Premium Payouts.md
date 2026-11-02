> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/monetization]
---
# Premium Payouts

**Summary:** Engagement-based **Premium Payouts** paid creators based on how long Roblox Premium members spent in their games. **The program is deprecated as of July 24, 2025** and has been replaced by **Creator Rewards**. This note keeps the old program for context and documents the replacement. ([Engagement-based payouts docs](https://create.roblox.com/docs/production/monetization/engagement-based-payouts), checked 2026-10-23)

## Status
- ⚠️ **Deprecated:** engagement-based payouts were deprecated effective **July 24, 2025**, and Creator Rewards replaces them. ([Engagement-based payouts docs](https://create.roblox.com/docs/production/monetization/engagement-based-payouts), checked 2026-10-23)
- The old payout formula is **not documented in the current docs (unverified)**, so it isn't recorded here.

## Still useful: Premium best practices
These still apply because Premium members are still a player segment.
- Don't paywall core gameplay behind Premium. Small perks only.
- Check `player.MembershipType == Enum.MembershipType.Premium` and react to `Players.PlayerMembershipChanged`.
- Offer an upsell with `MarketplaceService:PromptPremiumPurchase(player)`.
(Source: [Engagement-based payouts docs](https://create.roblox.com/docs/production/monetization/engagement-based-payouts), checked 2026-10-23)

## The replacement: Creator Rewards (verified, [Creator Rewards docs](https://create.roblox.com/docs/en-us/creator-rewards.md), checked 2026-10-23)
### Daily Engagement Rewards
- **5 Robux per Active Spender per day** when that user spends **10+ minutes** in your game and it's one of the **first three** games they play that day.
- **Active Spender:** spent **$9.99+** in qualifying purchases in the past **60 days**, and is not a new or reactivated user in that window.

### Audience Expansion Rewards
- **35% revenue share** on the first **$100** of qualifying purchases a **new or reactivated** user makes during their first **60 days**. Reactivated means the user had been inactive for 60 days.
- The user must play your game for **10+ minutes**, and your game must average **100+ DAU** over the past 60 days.

### Rules
- You need an **ID-verified** account in good standing.
- Payouts go through a **60-day holding period**.
- Inflating numbers with alt accounts or bots is prohibited and can remove you from the program.

## What to do as a creator
- [ ] Focus on the first 10 minutes so players reach the qualifying threshold. See [[Analytics and Retention Metrics]] (FTUE).
- [ ] Bring in new and lapsed players with [[Advertising and Sponsorships]], [[Social Media Marketing]], and [[LiveOps and Events]].
- [ ] Never use alts or bots.
- [ ] Earned Robux from Creator Rewards can be cashed out through DevEx after the hold.

## Related
- Game Passes · [[Subscriptions]] · DevEx · [[Business and Growth Home]] · Skill - Monetization

## Sources
- [Engagement-based payouts (deprecated), Creator Hub docs](https://create.roblox.com/docs/production/monetization/engagement-based-payouts), checked 2026-10-23
- [Creator Rewards, Creator Hub docs](https://create.roblox.com/docs/en-us/creator-rewards.md), checked 2026-10-23
