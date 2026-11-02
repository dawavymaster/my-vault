> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RemoteEvents

A RemoteEvent sends one-way, fire-and-forget messages across the client-server boundary. It is the main way clients ask the server to do things.

- Client -> server: `remote:FireServer(...)`, server receives `OnServerEvent(player, ...)`. The `player` argument is added by the engine and cannot be faked.
- Server -> client: `FireClient(player, ...)`, `FireAllClients(...)`; client listens on `OnClientEvent`.
- Put remotes in ReplicatedStorage so both sides can find them. Create them on the server, not the client.
- Every `OnServerEvent` handler is a public API exploiters can call with any arguments. Always do [[Remote Argument Validation]] and [[Rate Limiting Remotes]].
- Ordered and reliable. For high-frequency, droppable data use [[UnreliableRemoteEvent]].
- Client `FireServer` shares about 500 calls per second with every other RemoteEvent. See [[Remote FireServer Budget]].
- With no listener, a reliable remote buffers a large number of fires before the log says the invocation was discarded.

```lua
Remotes.Attack.OnServerEvent:Connect(function(player, targetId)
    if typeof(targetId) ~= "string" then return end
    -- server checks range, cooldown, then applies damage
end)
```

## Links
[[Networking and Security]] · [[RemoteFunctions]] · [[UnreliableRemoteEvent]] · [[Remote FireServer Budget]] · [[Remote Payload Rules]] · [[Never Trust the Client]] · [[Client-Server Model]] · [[ModuleScripts]] · [[Roblox Wiki]]
