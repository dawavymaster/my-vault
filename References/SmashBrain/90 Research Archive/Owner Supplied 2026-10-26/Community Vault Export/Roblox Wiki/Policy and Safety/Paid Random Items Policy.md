> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Paid Random Items Policy

If players spend Robux (directly or via a currency bought with Robux) for a random reward, you must show the odds **before** they pay. This covers eggs, crates, gacha and spins.

- **Show odds** for every possible item, as percentages that sum to exactly 100%, before purchase. Long decimals: round to 4+ places past the first non-zero digit and add a rounding note. A long list can sit in a pop-up, but the button needs a word ("Odds", "Info", "Details"); an (i) icon alone is not enough. Odds boosts (luck, pity) must show their effect and update the shown odds live. Keys, tickets and re-roll tokens count. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/paid-random-items)
- **Some countries restrict** paid random items; check `ArePaidRandomItemsRestricted` with PolicyService. When true, do one of: earnable free path, fixed non-random order shown before purchase, sell the exact outcome at expected value, hide/remove it, block the purchase with a message, or keep the user out of that part of the game. Also never let restricted users trade paid-random outcomes (`IsPaidItemTradingAllowed`). (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/paid-random-items)
- **Currency chain counts:** gems bought with Robux, then spent on eggs, are still paid random items.
- **Free random rewards** (earned in-game only) don't need odds, but showing them builds trust.
- **Declare it** in the [[Maturity Questionnaire]].
- **Gotcha:** changing odds silently breaks the rule; update the UI with the data.

## Links
[[Policy and Safety]] · PolicyService · [[Gambling Restrictions on Roblox]] · [[Eggs and Gacha]] · [[Developer Products]] · [[Maturity Questionnaire]] · [[Roblox Wiki]]
