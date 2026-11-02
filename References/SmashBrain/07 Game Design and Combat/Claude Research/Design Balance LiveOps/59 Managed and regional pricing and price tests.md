---
title: "Managed and regional pricing and price tests"
tags: [research, monetization, roblox, pricing]
date: 2026-10-25
status: research-complete-implementation-false
---
# Managed and regional pricing and price tests

**Purpose.** Understand Roblox's automatic pricing tools so SMASH's Robux prices are fair across regions and testable, and so the UI never shows a wrong price.

## Mechanism
- **Managed pricing** combines price optimisation and regional pricing under one opt-in in Creator Hub > Monetization > Managed Pricing. New games and new items are enrolled by default (item-level opt-out). Subscriptions, private servers and developer servers are regionalised automatically. If hard-coded prices are detected, Roblox asks you to fix them first.
- **Regional pricing** adjusts prices by economic location (purchasing power, exchange rates, local spending), bounded between 30% and 100% of the default price. `MarketplaceService:GetUsersPriceLevelsAsync` helps protect trades and gifts from price differences.
- **Price optimisation**: splits users into test groups seeing different prices for about three weeks, then recommends prices that raise total revenue; applied only if incremental revenue is positive; tests repeat at least every 90 days. Needs roughly 60,000 transactions in the previous 30 days to be meaningful. Prices can't be changed during a test. Only passes and developer products are tested.
- **Dynamic price check tool**: sets fake prices or a fake location for up to five test accounts to reveal which in-game prices are hard-coded. Prices must come from `GetProductInfo` / `GetDeveloperProductsAsync`. For passes with optimisation, read the price on the client so each user sees their personalised price.

## Application to Smash Universe
The vault notes the Robux credit packs were created with Managed Pricing left on ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)). Implications:
- The GET CREDITS buttons must display the price returned by `GetProductInfo` for that player, not the fixed 99/249/499/999 in the UI art. Otherwise a player in a 30%-price region sees 99 R$ but pays less (confusing), or the label is simply wrong after a test.
- The "+10%", "+20%" and BEST VALUE tags compare Credits per Robux; if regional prices differ per product, the comparison can shift. Compute bonus labels from live prices, or phrase them in Credits ("+700 bonus Credits").
- Price optimisation needs about 60k monthly transactions, likely far above SMASH today; regional pricing still applies.
- Run the dynamic price check on a test account before any shop UI change ships.

## Failure checklist
- [ ] Robux prices baked into images or strings.
- [ ] Bonus percentage labels that become false under regional prices.
- [ ] Price changes attempted during an optimisation test.
- [ ] Assuming price tests are available at low transaction volume.
- [ ] Trades or gifts that let players arbitrage regional prices (not relevant unless trading is added).

## Sources
- Roblox, Managed pricing: https://create.roblox.com/docs/production/monetization/managed-pricing. Read in full.
- Roblox, Price optimization: https://create.roblox.com/docs/production/monetization/price-optimization. Read in full.
- Roblox, Regional pricing: https://create.roblox.com/docs/production/monetization/regional-pricing (downloaded; bounds and API referenced via the managed pricing page).
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Displayed prices and managed pricing](../../Development%20Studies/Economy%20and%20progression/Displayed%20prices%20and%20managed%20pricing.md).

## Evidence limits
Whether the current shop UI reads prices dynamically was not checked in code.

## Next exercise
In a read-only session, search the shop client script for literal "99", "249", "499", "999" and list every hard-coded price.

Related: [Track L index](INDEX.md) · [54 Passes and products](54%20Passes%20and%20developer%20products%20for%20a%20fighter.md) · [46 DevEx](46%20DevEx%20earned%20Robux%20and%20revenue%20planning.md) · [44 Experiments](44%20Experiments%20and%20configs%20for%20safe%20tuning.md)
