> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Client-Server Model

Every Roblox game runs on one authoritative server plus one client per player. The server owns the true game state; clients render it and send requests.

- **Server**: runs `Script`s (RunContext Server), holds DataStore access, HTTP, purchases, and the real copy of the world.
- **Client**: each player's device runs `LocalScript`s, handles input, camera, UI, and local effects.
- Since [[FilteringEnabled History|FilteringEnabled]] became mandatory, client changes do not reach the server or other players unless the server makes them.
- The two sides talk through [[RemoteEvents]] and [[RemoteFunctions]] (and [[UnreliableRemoteEvent]]).
- Rule of thumb: the client *asks*, the server *decides*. See [[Server Authority]].
- Studio Play Solo simulates both sides in one process, so test with "Start Server + Clients" to catch replication bugs.

```lua
-- Client asks
Remotes.BuyItem:FireServer("Sword")
-- Server decides
Remotes.BuyItem.OnServerEvent:Connect(function(player, itemId)
    -- validate itemId, price, and balance here
end)
```

## Links
[[Networking and Security]] · [[Replication]] · [[Server Authority]] · [[Never Trust the Client]] · [[Script vs LocalScript vs ModuleScript]] · RunService · [[Roblox Wiki]]
