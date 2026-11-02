---
title: Security Standards
created: 2026-11-02
tags:
  - system
  - luau
  - security
  - networking
type: system
status: active
---

# Security Standards

## TL;DR
- The client is hostile: it sends only intent, never amounts, prices or results.
- Type-check every remote argument, add sanity checks and cooldowns; includes a reference handler.

Client-server networking rules. Every Service and Controller in [[Luau-Architecture]] follows them. Saved data also follows [[DataStore-Protocol]].

> [!warning] Core principle
> **The client is hostile.** Exploiters can fire any remote with any arguments, at any rate, at any time. Everything a client sends is a *request*, never a *fact*.

## 1. Never Trust the Client
1. The client never sends **amounts, prices, stats, levels, tiers, rewards or results**. It sends only intent: `RequestIslandTierUnlock()`, not `SetTier(4)`.
2. Currency, inventory, stats and progression exist only in server memory (the profile) and are changed only by Services.
3. The server derives every value from its own state and config: costs from tier tables, rewards from [[Reward-Formulas]], prices from `EconomyManager`.
4. Values replicated to the client (attributes, `CrewStateChanged`) are **display copies**. The server never reads them back.
5. No `RemoteFunction` invokes the client (`InvokeClient`). A client can hang or error it forever.
6. Client-side checks (greyed-out buttons) are only for user experience; the server repeats every check.
7. Secrets, tuning tables that must stay hidden, and server-only logic never go in `src/shared` or `src/client` ([[CLAUDE#3. Project Structure]]).

## 2. Type-Check Every Remote Argument
1. Type every handler parameter after `player` as `unknown` and narrow it with `typeof`. Never trust a type annotation on a remote.
2. Reject on the first failure and **return silently**. Don't send error details that help probe the server.
3. Numbers: reject NaN (`n ~= n`), ±`math.huge` and non-integers where integers are expected, and clamp to a range.
4. Strings: check the length (`#s <= max`) and match against an allow-list of known IDs. Never use them as a raw table key or instance path without checking.
5. Instances: check `typeof(x) == "Instance"`, `x:IsA(...)` and ownership or existence (for example `target.Parent == Players`).
6. Tables: avoid them. If one is needed, check every field and the key count, and never pass it on to `DataStore` or other clients unchanged.

## 3. Sanity Checks & Cooldowns
1. **Rate-limit every remote** for each player and remote. Drop requests over the limit without replying.
2. **Range checks:** the player's character exists and is alive, and the target is within interaction distance (compare `(a - b).Magnitude` against the config value).
3. **State checks:** the action is allowed now (in an expedition, in the hub, the item is owned, the tier is unlocked).
4. **Atomic changes:** check and apply in the same synchronous block, with no `task.wait` and no yielding call between them, so two requests can't both pass the same check.
5. Log suspicious patterns (repeated rejects, impossible values) to telemetry. Don't kick on a single failure.

## 4. Reference Handler
```lua
--!strict
local COOLDOWN = 0.5
local MAX_QTY = 999
local lastCall: { [Player]: number } = {}

local function allow(player: Player): boolean
	local now = os.clock()
	if now - (lastCall[player] or 0) < COOLDOWN then
		return false
	end
	lastCall[player] = now
	return true
end

sellRemote.OnServerEvent:Connect(function(player: Player, materialId: unknown, quantity: unknown)
	if not allow(player) then return end
	if typeof(materialId) ~= "string" or #materialId > 32 then return end
	if typeof(quantity) ~= "number" or quantity ~= quantity then return end
	if quantity < 1 or quantity > MAX_QTY or quantity % 1 ~= 0 then return end

	local profile = ProfileService.Get(player)
	local price = EconomyManager.npcSellBackPrice(materialId, quantity) -- server-derived price
	if not profile or not price or (profile.materials[materialId] or 0) < quantity then return end

	profile.materials[materialId] -= quantity -- check + apply, no yield in between
	profile.wallet.Scrap += price
end)
-- Clear lastCall[player] on PlayerRemoving; see [[Memory-Management]].
```

---

## Related
- Bridges: [[Multiplayer-Mechanics]] · [[GDD/Core-Loop]] · [[Economy]]
- [[Luau-Architecture]] · [[DataStore-Protocol]] · [[Memory-Management]]
- [[Agent-Core-Directives]] · [[CLAUDE]]

## LihFolk References
- [[Server Authority and Validation]]
- [[RemoteEvents RemoteFunctions and Unreliable Remotes]]
- [[Remote Abuse Patterns and Rate Limiting in Practice]]
- [[How Exploits Work - The Client Boundary]]
