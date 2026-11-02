> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Remote Argument Validation

Every value that arrives in `OnServerEvent` or `OnServerInvoke` is attacker-controlled. Check it before using it.

- **Type**: is it the type you expect? See [[Type Checking Remote Arguments]].
- **Range**: numbers finite and within bounds; strings short; tables small.
- **Existence**: does the item/target ID actually exist in your server-side config?
- **Ownership**: does this player own the item, plot, or pet they reference?
- **Context**: [[Distance Checks]], [[Cooldown Checks]], state (alive, in round, not trading).
- Fail silently (just `return`) for normal mistakes; log or flag repeated impossible requests for [[Anti-Cheat Design]].
- Never accept prices, damage, rewards, or results from the client. Accept only *intent* ("I want to buy X").

```lua
local item = ShopConfig[itemId]
if not item then return end
if data.Coins < item.Price then return end
```

## Links
[[Networking and Security]] · [[Type Checking Remote Arguments]] · [[Server Sanity Checks]] · [[Never Trust the Client]] · [[RemoteEvents]] · [[Rate Limiting Remotes]] · [[Luau Type Checking]] · [[Roblox Wiki]]
