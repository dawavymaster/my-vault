> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Purchase Granting Security

Every paid reward must be granted by the server from a Roblox-verified source, never from a client message.

- Valid grant sources: ProcessReceipt receipts, `UserOwnsGamePassAsync`, `PromptGamePassPurchaseFinished` on the server, subscription status checks.
- Invalid: a RemoteEvent like `BoughtCoins:FireServer(1000)`. Exploiters can fire any remote with any arguments.
- The client may ask the server to prompt, or prompt itself, but the server decides what was bought.
- Validate product IDs against a server-side table; ignore unknown IDs.
- Test-only "give" commands must check the creator's UserId and be disabled in live servers.
- Watch for [[Trading Economies and Scams]] that move paid items between accounts.

## Links
[[Monetization and Economy]] ProcessReceipt [[UserOwnsGamePassAsync]] [[Receipt Handling with DataStores]] [[Server Authority]] [[RemoteEvents]] [[Exploits and Cheaters]] [[Roblox Wiki]]
