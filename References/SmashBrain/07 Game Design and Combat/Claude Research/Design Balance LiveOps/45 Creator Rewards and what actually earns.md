---
title: "Creator Rewards and what actually earns"
tags: [research, roblox, monetization, creator-rewards]
date: 2026-10-25
status: research-complete-implementation-false
---
# Creator Rewards and what actually earns

**Purpose.** Explain Roblox's Creator Rewards precisely so SMASH plans around what it pays, and avoids anything that could forfeit it.

## Mechanism
Creator Rewards replaced Engagement-Based Payouts and the Creator Affiliate program (all creators earn Daily Engagement Rewards from 24 July 2025 without enrolling):
- **Daily Engagement Reward**: 5 Robux per **Active Spender** per day when the game is one of the first three games that person plays that day for 10+ minutes (time can accumulate across visits). An Active Spender has made qualifying purchases (Robux, Premium or UGC subscriptions) of at least $9.99 in the past 60 days and was not new or reactivated in that period.
- **Audience Expansion Reward**: 35% revenue share on the first $100 of qualifying purchases anywhere on Roblox, during 60 days, for a **New** or **Reactivated** user (60+ days away) attributed to the game, if they play it 10+ minutes that day **and** the game keeps an average of 100+ DAU for the 60 days. Attribution paths: the game's Share Link, the game's direct link as the user's first session that day, or searching the game's exact name as the first session. Requires an ID-verified creator account in good standing.
- Paid as Earned Robux with a 60-day hold; DevEx terms apply.
- Banned: bots, scripts, teleport manipulation to inflate visits or time; encouraging alt accounts; impersonation; fraudulent transactions; any policy violation. Roblox detects alts by device, IP and payment data. Penalties range from forfeiting rewards to account termination.
- The dashboard shows rewards by type, daily rewarded active spenders (with 50th-90th percentile benchmark), signups and reactivations.

## Application to Smash Universe
- The Daily Engagement reward favours games players open **early in their day** and stay in for 10 minutes: the same habit as play days per user ([36](36%20How%20Roblox%20recommendations%20rank%20a%20game.md)). Dailies resetting at 00:00 UTC and a daily shop give a reason to open SMASH first.
- 10 minutes is about two rounds. A player who quits after one round earns nothing here; onboarding quality matters.
- Audience Expansion is driven by **Share Links** used off-platform (YouTube, Discord via the game page links) and by players searching "Smash Universe" by name. Keep the name distinct and searchable ([39](39%20Genre%20metadata%20and%20discovery%20penalties.md)).
- Never offer in-game rewards for creating accounts or bringing alts; reward referrals only through Roblox's referral system with one-time, abuse-guarded rewards ([47](47%20Social%20features%20and%20co-play%20days.md)).

## Failure checklist
- [ ] AFK farms or idle rewards that keep players in for 10 minutes without playing (inauthentic engagement risk).
- [ ] Referral rewards that encourage alt accounts.
- [ ] Planning revenue as if all players were Active Spenders.
- [ ] Expecting Audience Expansion below a sustained 100 DAU.
- [ ] Share Links not created for owner and creator videos.

## Sources
- Roblox, Creator Rewards (definitions, reward table, worked examples, FAQ and prohibited behaviour): https://create.roblox.com/docs/creator-rewards. Read in full.
- Local: [Acquisition quality beyond raw joins](../../Development%20Studies/Analytics%20and%20live%20operations/Acquisition%20quality%20beyond%20raw%20joins.md).

## Evidence limits
Terms can change ("Roblox may modify this framework"). SMASH's current reward data and creator verification status were not checked.

## Next exercise
With the owner, check Creator Hub > Monetization > Creator Rewards for the last 30 days and confirm whether the account is eligible for Audience Expansion.

Related: [Track L index](INDEX.md) · [46 DevEx](46%20DevEx%20earned%20Robux%20and%20revenue%20planning.md) · [47 Co-play](47%20Social%20features%20and%20co-play%20days.md) · [70 Influencers](70%20Influencer%20and%20streamer%20readiness.md)
