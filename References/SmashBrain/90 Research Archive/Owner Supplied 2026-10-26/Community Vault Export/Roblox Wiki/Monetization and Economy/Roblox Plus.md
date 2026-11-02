> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Plus

> [!success] Checked 2026-10-22
> [Roblox Plus](https://create.roblox.com/docs/production/monetization/roblox-plus).

Plus is a subscriber product. It is not [[Creator Rewards]] and it is not the ended [[Premium Payouts]] program.

What a subscriber gets:

- 10% off eligible Robux purchases for the first two months, then 20% from the third month. Cancel and resubscribe and the discount goes back to 10%.
- Paid private servers at no cost to them. You can still earn. See [[Roblox Plus Private Servers]].
- Free Robux transfers, with age rules and parental consent. Robux they receive cannot be DevExed. Your cut can. See [[Robux Transfers in Experience]].
- Marketplace access that Premium subscribers also have: trade and resell limiteds, publish and sell avatar items.

Roblox pays the discount. On a 100 Robux item you still earn 70. The buyer pays 90 at 10% off, or 80 at 20% off. The page's table calls that a 78% or 88% effective share.

Eligible: developer products, passes, developer subscriptions, paid access, avatar items. Not eligible: price above 1,000,000 Robux, marketplace publishing fees, ad credits, group fees.

A hard-coded price label will not show the discount. Read [[GetProductInfo Live Prices]]. `PriceDiscountDetails` on that result is where the Plus discount shows up.

Check `player.HasRobloxSubscription` or `GetRobloxSubscriptionDetailsAsync`. That is a different check from `MembershipType.Premium`.

## Links
[[Roblox Plus Signup Payout]] · [[Roblox Plus Private Servers]] · [[Robux Transfers in Experience]] · [[Creator Rewards]] · [[GetProductInfo Live Prices]] · [[Monetization and Economy]]
