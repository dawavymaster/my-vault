> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Honeypot Remotes

A honeypot is a bait remote or object that no legitimate client code ever uses. Anyone who touches it is almost certainly exploiting.

- Example: a RemoteEvent named like "GiveCash" in ReplicatedStorage that no LocalScript fires; the server flags anyone who fires it.
- Bait values: fake "AdminPanel" folders or attributes that only an exploiter would read and act on.
- Zero false positives if truly unused, so safe to auto-kick or ban.
- Keep the honeypot's handler cheap and never let it grant anything.
- Exploiters share lists of known honeypots, so rotate names occasionally.

```lua
Remotes.GiveCash.OnServerEvent:Connect(function(player)
    flag(player, "honeypot")
end)
```

## Links
[[Networking and Security]] · [[Anti-Cheat Design]] · [[Remote Spy Tools]] · [[Banning and Kicking Exploiters]] · [[RemoteEvents]] · [[Exploits and Cheaters]] · [[Roblox Wiki]]
