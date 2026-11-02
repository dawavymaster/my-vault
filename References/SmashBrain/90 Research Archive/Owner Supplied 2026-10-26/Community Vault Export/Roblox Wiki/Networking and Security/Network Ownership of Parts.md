> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Network Ownership of Parts

Roblox lets a client simulate physics for unanchored parts near it. The owner's physics results are accepted by the server, which is why movement exploits work.

- Each player's character is owned by that player.
- Unanchored parts are auto-assigned to the nearest player by default; anchored parts have no owner.
- `SetNetworkOwner(player)` sets that player as the owner of this part and every part connected to it. `nil` makes the server the owner. It cannot be set on an anchored part. If the server changes `Anchored`, ownership is affected. Checked 2026-10-22 on [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).
- `CanSetNetworkOwnership` returns whether the call is allowed and a reason string. `SetNetworkOwnershipAuto` hands the choice back to the engine. Call these on the assembly's root part from the server.
- The movement page says an owner can teleport, which is also how they pick up more unanchored assemblies, and can write `Inf` or `NaN` into CFrames and velocities. That flings parts they do not own. See [[Physics Exploits]] and [[Movement Validation]]. Changing [[Replication Focus]] does not change ownership.
- Studio: enable "Are Owners Shown" in Physics settings to visualize owners.

```lua
ball:SetNetworkOwner(nil) -- server simulates the ball
```

## Links
[[Networking and Security]] · [[Replication Focus]] · [[Physics Exploits]] · [[Replication]] · [[Client Changes Do Not Replicate]] · [[Latency Compensation]] · [[Roblox Physics]] · [[BaseParts]] · [[Roblox Wiki]]

## More (from Building and Physics)
Roblox splits physics work: each unanchored assembly is simulated by one machine, the server or a client, called its network owner. Clients usually own their character and nearby loose parts.

- **Auto:** by default the engine gives ownership to the closest player's client.
- **Set:** `part:SetNetworkOwner(player)` (or `nil` for the server); `SetNetworkOwnershipAuto()` to revert; `GetNetworkOwner()` to check. Server only, unanchored root parts only.
- **Why it matters:** the owner sees smooth motion; others see replicated positions with slight delay.
- **Security:** an owning client can move that part however it wants. Exploiters use this to fling or teleport owned parts.
- **Rule:** give the server ownership of anything that matters (game balls, vehicles in competitive modes, NPCs), and validate positions server side.
- **Gotcha:** ownership swapping between players causes visible stutter; pin it with SetNetworkOwner.

## Links
[[Building and Physics]] · [[Roblox Physics]] · [[Physics Assemblies]] · [[AlignPosition and AlignOrientation]] · [[Exploits and Cheaters]] · [[Server Authority]] · [[Replication]] · [[Roblox Wiki]]
- Also in [[Building and Physics]]
