> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Secure Currency Handling

Coins, gems, and other currency should live only in server memory and the DataStore; the client just displays them.

- Keep balances in a server-side data table; mirror to `leaderstats` or attributes for display only.
- All earn/spend goes through one server module (`Currency.add(player, n, reason)`) that validates `n` and logs the reason.
- Never have a remote like `AddCoins(amount)`. Remotes say what happened ("CollectedOrb(id)") and the server decides the reward.
- Check balance and deduct in the same step before granting the item, so a failed grant cannot leave free items.
- Watch for [[Data Duplication Bugs]] in trades and saves.
- Log big or unusual changes to Analytics to spot exploits and inflation.

```lua
function Currency.spend(player, amount)
    local d = Data[player]
    if not d or d.Coins < amount then return false end
    d.Coins -= amount
    return true
end
```

## Links
[[Networking and Security]] · [[Server Authority]] · [[Server-Side Purchase Validation]] · [[Data Duplication Bugs]] · [[DataStore Session Locking]] · DataStoreService · Monetization · [[Roblox Wiki]]
