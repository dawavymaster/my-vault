> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-monetization
source: "Google Drive folder 'aihivemind' (brain/monetization), imported 2026-10-23, scrubbed"
---
# Receipt and Game Pass Rules
Skills: [[skill_monetization]] (+ [[skill_scripting_luau]])
Source: `sentinelcore/roblox-skills/roblox-monetization/SKILL.md`, `nonlooped/roblox-suite/roblox-gamepasses`
- Exactly one `MarketplaceService.ProcessReceipt` per server; route all products inside it.
- Inside: pcall everything, save the grant to DataStore first, then return `PurchaseGranted`; on any failure return `NotProcessedYet` (Roblox retries).
- Dedupe with `receiptInfo.PurchaseId` stored in the player profile (or a key) so retries never double-grant.
- Ownership checks (`UserOwnsGamePassAsync`) on server; client checks are only for UI.
- Also handle `PromptGamePassPurchaseFinished` to grant passes bought mid-session.
- Check PolicyService before showing paid random items or ads where restricted.
- Pattern: `if profile.receipts[id] then return Granted end; grant(); profile.receipts[id]=true; if save() then return Granted else return NotProcessedYet end`
Related: [[h_monetization_store_patterns]] · [[h_roblox_revenue_products]] · [[n_datastore_rules_gotchas]]
