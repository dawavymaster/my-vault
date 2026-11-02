> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-monetization
source: "Google Drive folder 'aihivemind' (brain/monetization), imported 2026-10-23, scrubbed"
---
# Dev Product ProcessReceipt (safe granting)
Skills: [[skill_monetization]] (+ [[skill_scripting_luau]])
Source: `MadStudioRoblox/ProfileStore/docs/devproducts`
- Only ONE server script may set `MarketplaceService.ProcessReceipt`.
- Map handlers: `handlers[productId] = function(receipt, player, profile) ... end`.
- In callback: find player by `receipt.PlayerId`; wait until their profile is loaded (loop while player still in game).
- Run handler in `pcall`; success -> return `PurchaseGranted`; anything else -> `NotProcessedYet` (Roblox retries later, even next join).
- After giving currency, call `profile:Save()` so a crash can't lose the purchase.
- Safer variant: store `receipt.PurchaseId` in profile data (keep last ~N ids) and only return Granted after the save with that id succeeds. Check id first to never grant twice.
- ProcessReceipt may yield, so waiting for the save is allowed.
- Never grant from a client remote; the receipt callback is the only trust source.
Related: [[k_profilestore_player_data]] · [[h_monetization_store_patterns]] · [[h_roblox_revenue_products]]
