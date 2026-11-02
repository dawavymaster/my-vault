---
title: "Individual reward odds and actual outcomes"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Individual reward odds and actual outcomes

Rarity percentages do not necessarily explain what a buyer can receive. Roblox's current paid-random-item guidance requires all final outcomes and actual numerical odds before purchase; itemized details must be accessible with descriptive wording. The implementation and disclosure need to describe the same distribution. [Official odds requirements](https://create.roblox.com/docs/production/monetization/paid-random-items).

For SMASH, the October 13 vault settings list Common 50, Uncommon 25, Rare 14, Legendary 8 and Mythical 3 percent. These are historical settings, not a verified current distribution. Inspect how a rarity becomes a particular hero, how duplicates resolve and whether ownership changes the pool. Generate the proposed disclosure from those actual rules rather than dividing by an assumed equal roster count.

Failure cases include a rarity total that looks correct while individual hero weights differ, a removed release hero remaining in the details, or a duplicate outcome presented as a new unlock. A visually elaborate reveal must not imply a better chance than the disclosed generator provides.

Validate totals, eligibility and duplicate outcomes against a deterministic distribution table before any random sampling. Then use simulation to find implementation mismatches, recognizing that sampling cannot prove exact probabilities. Review the Details route with touch and controller users before purchase. Record rounding behavior explicitly and recheck current policy whenever the outcome pool or modifiers change.

Research basis: [Roblox — Paid random items policy guidelines](https://create.roblox.com/docs/production/monetization/paid-random-items) — paid random outcomes, actual odds and per-user restrictions. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md) — source of explicitly historical October 13 rarity settings.

Related: [Economy and progression index](INDEX.md), [Paid random rewards and eligibility boundaries](Paid%20random%20rewards%20and%20eligibility%20boundaries.md), [Duplicate compensation and perceived value](Duplicate%20compensation%20and%20perceived%20value.md), [Economic scenarios before price changes](Economic%20scenarios%20before%20price%20changes.md)
