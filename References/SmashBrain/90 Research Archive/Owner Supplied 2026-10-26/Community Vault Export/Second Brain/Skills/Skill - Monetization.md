> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Monetization

Game passes, developer products and economy.

## Key ideas
- Grant developer products in ProcessReceipt and save before returning PurchaseGranted.
- Use ProfileStore to store purchases safely.
- Your existing monetization notes go much deeper.
- Game pass = owned forever (`UserOwnsGamePassAsync`); developer product = consumable, granted only in `ProcessReceipt`. Full code: Guide - Game Passes and Developer Products Shop.
- Never grant products from `PromptProductPurchaseFinished`; return `NotProcessedYet` if the grant can't be saved so Roblox retries.

## How-to guides and references
- Guide - ProfileStore Save System
- Guide - Game Passes and Developer Products Shop
- Guide - Daily Rewards with DataStore
- Guide - Growing a Roblox Game (Rasdevblox Playbook) (step 6: fair monetization, paid random item odds)
- Video - Rasdevblox How Much Do Slop Games Actually Make
- Video - Rasdevblox the dark method to grow your roblox game (read critically)

## Sources
- Repo - Roblox creator-docs
- Repo - sentinelcore roblox-skills

## Related skills
- [[Skill - Data Saving]]
- [[Skill - Game Design]]

## In my existing vault
- Monetization Systems
- Monetization and Economy
- Game Passes
- Developer Products

Back to Second Brain Home
