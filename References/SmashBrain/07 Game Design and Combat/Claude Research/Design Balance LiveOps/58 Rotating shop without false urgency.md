---
title: "Rotating shop without false urgency"
tags: [research, monetization, shop, ethics, liveops]
date: 2026-10-25
status: research-complete-implementation-false
---
# Rotating shop without false urgency

**Purpose.** Keep SMASH's revolving daily shop exciting and a reason to check in daily, without manipulative scarcity.

## Mechanism
- **Monetization foundations**: a good shop is integrated (easy to find, consistent with the UI), contextual (players understand value relative to other items) and inviting (a place to browse). Rotating stock and new items keep it fresh and bring players back.
- **Limited-time content** (Quest design, Content updates) drives engagement and prestige, but should be balanced so most players need weeks to exhaust it.
- **Experience notifications** rules ban false time pressure ("buy in the next 10 minutes").
- **FTC** guidance on the HoYoverse case warns against design tricks that push sales and against obscuring real costs.
- **PEGI's 2026 criteria** (European ratings) assign at least PEGI 12 to games with time-limited or quantity-limited offers, lowered if spending is disabled until a parent enables it, showing how regulators view timed offers.

## Application to Smash Universe
Current shop ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)): 3 skins a day from the released list, changing at 00:00 UTC with a "LEAVES IN" timer, plus a Character Pack tile; a skin can only be bought on a day it appears.

Honest-urgency rules (proposals):
1. **Real timers only**: the countdown matches the actual rotation. No fake "last chance" banners.
2. **Return promise**: every daily skin will return within a stated window (for example "every skin returns within 30 days"). Rotation becomes a pleasant routine instead of fear of missing out. Exclusives (season final rewards) are clearly labelled as such *before* the season starts.
3. **Wishlist**: let players favourite a skin and get one personalised notification when it returns (fits Roblox's "personalised and actionable" rule, [48](48%20Experience%20notifications%20and%20update%20announcements.md)).
4. **Show Credits, not Robux equivalents**, and show how many Credits the player has and needs; no confusing multi-step conversions.
5. **No pop-up interstitials** for shop items in the first session; badges on the shop button instead.

## Failure checklist
- [ ] Timer resets or lies.
- [ ] A skin disappears for months with no indication it will return.
- [ ] Offers stacked as layered modals (Roblox's contextual purchases page warns against overlapping modals).
- [ ] Prices shown in a way that hides the real Robux cost.
- [ ] Notifications used to push expiring offers.

## Sources
- Roblox, Monetization foundations: https://create.roblox.com/docs/production/game-design/monetization-foundations. Read in full.
- Roblox, Contextual purchases (no stacked modals; no starter offer on first load): https://create.roblox.com/docs/production/game-design/contextual-purchases. Read in full.
- Roblox, Experience notifications (time pressure prohibited): https://create.roblox.com/docs/production/promotion/experience-notifications. Read.
- FTC business blog on HoYoverse: https://ftc.gov/business-guidance/blog/2025/01/level-tips-businesses-ftcs-settlement-genshin-impact-developer-hoyoverse (summary).
- Osborne Clarke on PEGI 2026 criteria: https://www.osborneclarke.com/insights/games-loot-boxes-get-16-plus-age-rating-europe-under-pegi-overhaul (summary).
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Daily shop rollover without false urgency](../../Development%20Studies/Economy%20and%20progression/Daily%20shop%20rollover%20without%20false%20urgency.md).

## Evidence limits
How often skins currently repeat in rotation was not measured. PEGI does not rate Roblox experiences.

## Next exercise
Compute the current rotation's expected return interval per skin from the released skin count and the 3-per-day rule, and decide whether a stated return window is already true.

Related: [Track L index](INDEX.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md) · [63 Event currency](63%20Events%20with%20their%20own%20currency%20and%20shop.md) · [Collection completion and long-term ownership](../../Development%20Studies/Economy%20and%20progression/Collection%20completion%20and%20long-term%20ownership.md)
