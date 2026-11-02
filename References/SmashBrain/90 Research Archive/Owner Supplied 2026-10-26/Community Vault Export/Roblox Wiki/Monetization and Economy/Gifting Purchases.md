> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gifting Purchases

Gifting lets one player buy something for another; Roblox has no built-in gift receipt, so you build it with developer products.

- Before prompting, store a pending gift on the server: `pendingGift[buyerId] = {target = recipientId, item = ...}`.
- Use a dedicated "Gift X" [[Developer Products|Developer Product]]; in ProcessReceipt, look up the pending gift and grant to the recipient.
- If the recipient is offline, save the gift into their data (UpdateAsync on their key) for next join.
- Game passes can't be bought for someone else, so sell a gift-version product that grants the pass perk in your own data.
- Make it idempotent like any receipt ([[ProcessReceipt Idempotency]]).
- Gotcha: validate the recipient server-side and filter any gift message ([[Text Filtering]]).

## Links
[[Monetization and Economy]] [[Developer Products]] ProcessReceipt [[PurchaseId and Receipt Info]] [[Receipt Handling with DataStores]] [[Text Filtering]] [[Roblox Wiki]]
