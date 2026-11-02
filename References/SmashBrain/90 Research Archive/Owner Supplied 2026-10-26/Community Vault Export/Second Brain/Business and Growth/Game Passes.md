> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/monetization]
---
# Game Passes

**Summary:** A pass is a **one-time** Robux purchase that gives a permanent perk inside one game, such as VIP, a restricted area, or a permanent power-up. For anything a player buys more than once, use Developer Products instead. ([Passes docs](https://create.roblox.com/docs/production/monetization/game-passes), checked 2026-10-23)

## Key facts (verified)
- **Revenue split:** "You receive 70% of Robux spent. The remaining 30% is Roblox's Marketplace Fee." You still need DevEx to turn it into cash. ([How do I make money?](https://create.roblox.com/docs/get-started/monetization), checked 2026-10-23)
- **Hold:** Robux from passes and dev products land after a hold of "approximately 5 days". The docs state this on the subscriptions page. ([Subscriptions docs](https://create.roblox.com/docs/production/monetization/subscriptions), checked 2026-10-23)
- **Icon:** max 512×512, circular crop (keep the important details inside the circle), .jpg/.png/.bmp. ([Passes docs](https://create.roblox.com/docs/production/monetization/game-passes), checked 2026-10-23)
- **Cross-game pass sales** are disabled starting **May 30, 2026**. Roblox recommends Robux transfers for cross-game mechanics. ([Passes docs](https://create.roblox.com/docs/production/monetization/game-passes), checked 2026-10-23)
- **Buy Robux page promotion:** a promoted pass that is on sale must cost **more than 49 and less than 801 Robux**. It must have a thumbnail, cannot grant paid random items, and must follow Community Standards. ([Passes docs](https://create.roblox.com/docs/production/monetization/game-passes), checked 2026-10-23)
- Minimum and maximum pass prices: **not stated on the passes page I fetched (unverified)**. The dev product range (1 to 1 billion Robux) is on the Developer Products page and may not apply to passes.

## How to create a pass
1. Publish the game first.
2. Creator Hub, then Creations, then your game, then **Monetization > Passes > Create pass**.
3. Upload the icon, add a name and description, choose a shop category, and create the pass.
4. Copy the ID: hover the pass, click ⋯, then **Copy Asset ID**.
5. Optional: to sell outside the game (Home, search, the post-Robux-purchase page), go to **Monetization > Shop** and mark it **Listed**. Add a custom icon.

## Scripting checklist
- [ ] Show price/name with `MarketplaceService:GetProductInfo(id, Enum.InfoType.GamePass)` wrapped in `pcall`.
- [ ] Before prompting, check `UserOwnsGamePassAsync` and don't prompt if the player already owns it.
- [ ] Prompt with `PromptGamePassPurchase(player, id)`.
- [ ] On the **server**, grant the perk in `PromptGamePassPurchaseFinished` **and** on `PlayerAdded` (owners rejoining). Put the script in ServerScriptService.
- [ ] If you use price optimization, run the price display on the client so players see personalized prices.
- [ ] Roblox does not keep per-user pass purchase history for you. Store it yourself if you need it (see Guide - ProfileStore Save System).
- [ ] Paid random rewards from a pass fall under the paid random items rules in [[Roblox Policies and Age Guidelines]].

## Design tips
- Mix durable passes (VIP, 2x) with consumables (Developer Products) so both short-term and long-term players have something to buy. ([Monetization analytics](https://create.roblox.com/docs/en-us/production/analytics/monetization.md), checked 2026-10-23)
- Discounts must be genuine. Don't run fake "always on sale" prices or countdown timers that reset. ([Monetization docs](https://create.roblox.com/docs/production/monetization), checked 2026-10-23)
- Track results under Monetization > Passes > **Analytics** tab. See [[Analytics and Retention Metrics]].

## Related
- Developer Products · [[Subscriptions]] · DevEx · [[Business and Growth Home]]
- Guide - Game Passes and Developer Products Shop · Skill - Monetization

## Sources
- [Passes, Creator Hub docs](https://create.roblox.com/docs/production/monetization/game-passes), checked 2026-10-23
- [How do I make money?, Creator Hub](https://create.roblox.com/docs/get-started/monetization), checked 2026-10-23
- [Monetization overview](https://create.roblox.com/docs/production/monetization), checked 2026-10-23
- [Subscriptions (hold period)](https://create.roblox.com/docs/production/monetization/subscriptions), checked 2026-10-23
