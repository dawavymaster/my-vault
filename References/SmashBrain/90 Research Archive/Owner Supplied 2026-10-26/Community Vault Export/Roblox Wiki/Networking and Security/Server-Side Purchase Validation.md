> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server-Side Purchase Validation

Robux purchases must be granted only by server code that Roblox calls or confirms, never by a client message saying "I bought it".

- Developer Products: grant inside `MarketplaceService.ProcessReceipt` on the server; return `PurchaseGranted` only after the reward is saved. See ProcessReceipt.
- Track `PurchaseId` in player data so a receipt is never granted twice.
- Game Passes: check `MarketplaceService:UserOwnsGamePassAsync(userId, passId)` on the server (cache it), and listen to `PromptGamePassPurchaseFinished` on the server to grant mid-session.
- Client `PromptPurchaseFinished`-style events are only for UI feedback.
- In-game currency shops: server checks price from its own config and the player's saved balance. See [[Secure Currency Handling]].

## Links
[[Networking and Security]] · ProcessReceipt · [[Developer Products]] · [[Game Passes]] · MarketplaceService · [[Secure Currency Handling]] · Monetization · [[Roblox Wiki]]
