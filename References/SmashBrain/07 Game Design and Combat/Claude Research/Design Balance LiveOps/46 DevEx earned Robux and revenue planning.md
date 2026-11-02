---
title: "DevEx, earned Robux and revenue planning"
tags: [research, roblox, monetization, devex]
date: 2026-10-25
status: research-complete-implementation-false
---
# DevEx, earned Robux and revenue planning

**Purpose.** Give realistic numbers for turning SMASH revenue into money, so pricing and effort decisions use real conversion rates and rules.

## Mechanism
From Roblox's Earn and DevEx pages:
- **Creator share**: about 70% of Robux from in-game sales (passes, developer products, subscriptions in Robux). Marketplace avatar items keep 30% for creators. Subscriptions in local currency pay 70% in the first month and 100% after (Subscriptions page).
- **Earned Robux** includes in-game sales, paid private servers, paid access, Roblox Plus incentives, ads, Creator Store sales, Marketplace sales and Creator Rewards. It excludes bought Robux, Premium stipends, trading or resale, transfers, gift cards, template-game passes without real visits, and moderated content.
- **Exchange rate**: 0.0038 USD per Earned Robux (30,000 = $114). A higher 0.0054 applies to certain earnings from U.S. players age-verified 18+ (dev products, passes, subscriptions, private servers) in eligible games. Balances earned before 5 Sept 2025 cash out first at the old 0.0035.
- **Eligibility**: 13+, at least 30,000 Earned Robux, verified email, DevEx portal account, W-9 or W-8 tax form, full Terms compliance. One completed cash-out per calendar month; requests can't be cancelled; first payout review around 10 business days. Legal name required.

## Application to Smash Universe
Worked example with SMASH's Robux credit packs ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)):
- 99 R$ pack sale -> about 69 Earned Robux to the creator -> about $0.26 at 0.0038.
- 999 R$ pack -> about 699 Earned Robux -> about $2.66.
- Reaching the 30,000 minimum needs roughly 43 sales of the 999 R$ pack, or about 433 of the 99 R$ pack (before regional price adjustments).
Planning implications:
- Revenue on Roblox is volume-driven; the honest path is more engaged players (retention), not higher prices on a small base.
- Managed/regional pricing can lower some players' prices to 30-100% of default ([59](59%20Managed%20and%20regional%20pricing%20and%20price%20tests.md)), so real per-sale earnings vary.
- Group ownership: if the game moves to a group, payout rules and who holds the verified account matter.
- The owner must handle DevEx personally (identity, tax forms); Claude must never enter financial or identity details.

## Failure checklist
- [ ] Revenue forecasts use 100% of the Robux price.
- [ ] Earned and bought Robux mixed in planning.
- [ ] Assuming the 0.0054 rate applies to all sales.
- [ ] A template or test place sells passes without real visits (excluded).
- [ ] Anyone other than the owner handles tax or payout details.

## Sources
- Roblox, Earn on Roblox overview: https://create.roblox.com/docs/production/earn-on-roblox (summary of the page; figures as stated there).
- Roblox, Developer Exchange Program: https://create.roblox.com/docs/production/monetization/developer-exchange. Read in full.
- Roblox, Subscriptions (payout splits): https://create.roblox.com/docs/production/monetization/subscriptions. Relevant table read.
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Displayed prices and managed pricing](../../Development%20Studies/Economy%20and%20progression/Displayed%20prices%20and%20managed%20pricing.md).

## Evidence limits
The 70% figure is the general in-game share; exact fees for every product type were not verified individually. Rates change over time.

## Next exercise
Build a one-row-per-product revenue sheet (price, expected monthly sales, 70% share, 0.0038 conversion) to sanity-check any monetisation proposal before it reaches the owner.

Related: [Track L index](INDEX.md) · [45 Creator Rewards](45%20Creator%20Rewards%20and%20what%20actually%20earns.md) · [54 Passes and products](54%20Passes%20and%20developer%20products%20for%20a%20fighter.md) · [59 Pricing](59%20Managed%20and%20regional%20pricing%20and%20price%20tests.md)
