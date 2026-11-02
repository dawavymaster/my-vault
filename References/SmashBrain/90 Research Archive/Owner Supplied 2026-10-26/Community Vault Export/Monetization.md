> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Monetization

All prices in Robux. IDs are in `GameBalance.Monetization`.

## Game passes
| Pass | Price | ID |
|---|---|---|
| Auto Rebirth | 149 | 2006726285 |
| 2x Speed | 29 | 1998567698 |
| Starter Pack | 19 (was 199) | 2003036339 |
| Ocean Training (bag ×10) | 90 | 2002904345 |
| Royal Training (bag ×50) | 180 | 2001338566 |
| Galaxy Training (bag ×250) | 585 | 2003198307 |
| Gear 5 Luffy | 270 | 2002742488 |
| Ultra Instinct Goku | 270 | 1999287827 |
| Kurama Naruto | 540 | 1998585625 |

## Developer products (main ones)
| Product | Price | ID |
|---|---|---|
| Power Boost 1x | 36 | 3715908655 |
| Power Boost 10x | 180 | 3715908813 |
| Power Boost 100x | 360 | 3715908862 |
| Golden Emperor (limited 100) | 149 | 3715544381 |
| Revive | 9 | 3715733777 |
| Revenge | 18 (was 19) | 3715733719 |
| Skip Boss | 29 | 3715569505 |
| Skip Rebirth | 45 | 3715544401 |
| Offline Double | 19 | 3715544419 |
| Boost Bundle | 135 (was 199) | 3715542901 |
| Mega Pack | 360 / 450 | 3715542017 / 3715542079 |
| Potions ×3 (Wins/Power/Luck) | 45 each | 3715543063 / 3715542971 / 3715543127 |
| Wins packs | 18 / 45 / 90 / 180 | 3715541301 / 388 / 532 / 850 |
| 10x Wins pads W1 | 9 / 12 / 15 / 19 / 25 | 3715542372 … 696 |
| 10x Wins pads W2 | 29 / 39 / 49 / 59 / 75 | 3715634830 … 5070 |
| Dominus Egg | 54 / 135 / 315 | 3715538467 / 674 / 747 |
| Neon Egg | 90 / 225 / 540 | 3715538997 / 9140 / 40598 |
| Reward Crate | 45 / 120 / 280 | 3715540891 / 972 / 1083 |

Permanent multiplier upgrades (2x Wins from 49, 2x Power from 4) each have one product per level.

## Notes
- **Power boosts scale with the player**: amount = 1×/10×/100× a round power of ten near your current power (or 10% of the next rebirth right after a rebirth).
- Power boosts + Auto Rebirth have **managed pricing off**, so the price always matches the button.
- Rules: [[Design Rules]] (cheap hooks, bundle discounts).
- First sale: 5 Robux on 2026-10-01.

## Added 2026-10-02
| Item | Price | ID |
|---|---|---|
| VIP pass (+50% Power & Wins, chat tag) | 199 | 2005196300 |
| Lucky Spins x1 / x5 / x15 | 19 / 79 / 199 | 3715925911 / 3715926001 / 3715926121 |
| Notification "Your free Lucky Spin is ready!" | - | a7732f68-b74b-744c-bf8c-2baeea0e051f |
- Roblox Premium: +10% Power & Wins (no price - ~~Roblox pays Premium payouts for engagement~~). Premium Payouts ended 2025-07-24 (now Creator Rewards); Premium was replaced by Roblox Plus on 2026-04-30. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/engagement-based-payouts)

## 2026-10-02 changes
- Passes renamed: Ultra Instinct Gokuu (1999287827), Kurama Narutto (1998585625), Gear 5 Luffee (2002742488, description fixed to "+500 Power every click!").
- Paid random items: restricted players are blocked from PremiumEgg, RewardCrate, Spins, Potion2xLuck, Wins packs, MegaPack(s), TenX pads and StarterPack (`Balance.IsPaidRandomKey`, `P.Blocked` in Purchases). See Policies, Safety and Age Ratings.
- Premium Payouts no longer exist (replaced by Creator Rewards, July 2025).


## Tiny micro-tx (updated 2026-10-02)
Full playbook: Tiny MTX Playbook 2026-10-02. Key correction: permanent 2× is rarely 3–10 R$ — that band is for **timed/repeatable** boosts; durable 2×/auto-farm sits higher in top sims.

- Coach ladder: Cheap Hooks Playbook

## Prompt conversion (2026-10-02)
- Same-day note: Prompt conversion 2026-10-02
- Seat notes: Monetization Coach