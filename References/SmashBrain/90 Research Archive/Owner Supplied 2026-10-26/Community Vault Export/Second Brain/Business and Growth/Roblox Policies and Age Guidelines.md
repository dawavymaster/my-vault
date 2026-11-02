> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/policy]
---
# Roblox Policies and Age Guidelines

**Summary:** These are the rules that decide whether a game can be monetized, who can see and play it, and how randomized purchases must be disclosed. Check these before each release that touches monetization or content. Policies change often, so re-read the linked pages instead of trusting this note forever.

## Terms of Use: monetization points (from the [Terms of Use](https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use), checked 2026-10-23; the page shows an effective date of **Nov 1, 2026** with a summary of upcoming changes)
- Robux and virtual content **can't be sold, traded, or used off-platform** for real money. Such transactions are void. **Selling accounts is prohibited.**
- Only users who have reached the **age of majority** may buy Robux or make other real-money transactions. Younger users need a parent or guardian.
- In the U.S., commerce features require users to be **13+**.
- Paid access priced in local currency can be refunded within **48 hours**.
- Game titles must not use "Roblox" or "Blox".
- **Community Standards** have moved to `about.roblox.com/community-standards`. The old help-center article now only points there. That page was **not fetched in this pass**, so its contents aren't summarized here. ([Help-center redirect notice](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards), checked 2026-10-23)

## Monetization guidelines (from [Monetization docs](https://create.roblox.com/docs/production/monetization), checked 2026-10-23)
- Discounts must be **genuine**: no fake "original" prices, and timers must not reset.
- Avoid pressure language like "GET IT NOW!!".
- Don't paywall the core loop. Purchases should make the game better, not make it playable.
- Using paid random items means using **PolicyService** (below).

## Content maturity labels (from [Content maturity docs](https://create.roblox.com/docs/en-us/production/promotion/content-maturity.md) and [Kids & Select](https://create.roblox.com/docs/en-us/production/publishing/kids-and-select.md), checked 2026-10-23)
| Label | Who can play |
|---|---|
| **Minimal / Mild** | Eligible for Roblox Kids (ages **5–8**) and Roblox Select (ages **9–15**), plus everyone older |
| **Moderate** | Select and standard Roblox (**16+**) |
| **Content May Vary** | Age-checked **16+** |
| **Restricted** | ID-verified **18+**. Unplayable in Korea, Saudi Arabia, and Türkiye |
- If you **don't complete the maturity questionnaire**, your game's playability is restricted. **Re-submit** whenever content changes.
- Social hangouts are **16+** (**18+** if they have private spaces). Free-form creation is **16+**. Strong language, alcohol, and romance push a game to **18+**.
- Help-center version: [Content Maturity Labels](https://en.help.roblox.com/hc/en-us/articles/8862768451604-Content-Maturity-Labels) (checked 2026-10-23).

## Paid random items (loot boxes) (from [Paid random items docs](https://create.roblox.com/docs/en-us/production/monetization/paid-random-items.md), checked 2026-10-23)
- Covers any random reward bought **directly or indirectly** with Robux, including Robux → keys/tickets → crate.
- **Before purchase**, disclose **every** possible outcome with **numeric odds as percentages that sum to 100%**.
- A bare ⓘ icon is **not** enough. The button needs a word like "Info", "Details", or "Odds".
- If luck boosts change the odds, show the **updated** odds.
- Check `PolicyService:GetPolicyInfoForPlayerAsync(player)`:
  - `ArePaidRandomItemsRestricted`: if true, don't sell paid random items to that player. The docs list six ways to handle this, such as showing a fixed-reward version or hiding the feature.
  - `IsPaidItemTradingAllowed`: if false, disable trading of paid items for that player.
- Example: the help center says Belgian players can't buy paid random items. ([Help: Promoting items to younger audiences](https://en.help.roblox.com/hc/en-us/articles/47965190783892-Promoting-Items-to-Younger-Audiences), checked 2026-10-23)

## PolicyService fields worth checking (from [PolicyService reference](https://create.roblox.com/docs/reference/engine/classes/PolicyService.md), checked 2026-10-23)
- `AreAdsAllowed`, `ArePaidRandomItemsRestricted`, `IsPaidItemTradingAllowed`, `IsEligibleToPurchaseSubscription`, `IsEligibleToPurchaseCommerceProduct`, `AllowedExternalLinkReferences`, and others.
- Always call it on the **server** inside `pcall`, and default to the **most restrictive** behavior if the call fails.

## Pre-release policy checklist
- [ ] Maturity questionnaire up to date for the new content
- [ ] Paid random items: odds shown, sum to 100%, labelled button, PolicyService gating
- [ ] Sale prices genuine, timers honest, no pressure text
- [ ] No off-platform links or URLs in the game (see [[Social Media Marketing]])
- [ ] Nothing in the title or thumbnails that breaks the Terms of Use (see [[Thumbnails and Icons (Second Brain)|Thumbnails and Icons]])

## Related
- Game Passes · Developer Products · [[Subscriptions]] · [[Commissions and Freelancing]] · [[Business and Growth Home]]
- Skill - Security and Anti-Exploit

## Sources
- [Roblox Terms of Use](https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use), checked 2026-10-23
- [Community Standards help-center redirect](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards), checked 2026-10-23
- [Monetization overview](https://create.roblox.com/docs/production/monetization), checked 2026-10-23
- [Content maturity](https://create.roblox.com/docs/en-us/production/promotion/content-maturity.md), checked 2026-10-23
- [Roblox Kids and Select](https://create.roblox.com/docs/en-us/production/publishing/kids-and-select.md), checked 2026-10-23
- [Help: Content Maturity Labels](https://en.help.roblox.com/hc/en-us/articles/8862768451604-Content-Maturity-Labels), checked 2026-10-23
- [Paid random items](https://create.roblox.com/docs/en-us/production/monetization/paid-random-items.md), checked 2026-10-23
- [PolicyService reference](https://create.roblox.com/docs/reference/engine/classes/PolicyService.md), checked 2026-10-23
- [Help: Promoting Items to Younger Audiences](https://en.help.roblox.com/hc/en-us/articles/47965190783892-Promoting-Items-to-Younger-Audiences), checked 2026-10-23
