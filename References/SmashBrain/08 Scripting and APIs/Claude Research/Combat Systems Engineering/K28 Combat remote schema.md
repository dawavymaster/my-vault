---
title: K28 Combat remote schema
tags: [research, combat, networking, remotes, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K28 Combat remote schema

**Purpose:** a small, typed message set for all combat traffic, so every hero pack speaks the same protocol and validation lives in one place.

## Mechanism

Design rules from the sources: clients send intent, never results; payloads are flat and typed; actions are a closed set; each action carries an identity so replies and cues can refer to it; continuous or cosmetic data goes on an unreliable channel with a sequence number.

## Schema

**Client to server (reliable `Combat.Request`)**

| Field | Type | Rule |
|---|---|---|
| `action` | string from a fixed set: `M1`, `X`, `C`, `V`, `G`, `Q`, `Block`, `Dash` | Unknown strings rejected |
| `seq` | integer 0..65535 | Increments per intent; wraps |
| `pressed` | boolean | For hold actions (Block) |
| `aim` | Vector3 unit-ish | Finite, magnitude 0.5..1.5, normalized on server |

**Server to attacker (reliable `Combat.Result`)**: `seq`, `outcome` (`Rejected`, `Started`, `Whiff`, `Hit`, `Blocked`, `Parried`, `Armored`), optional `reason` code for Rejected.

**Server to all (reliable `Combat.FX`)**: `kind`, `attacker`, `target?`, `activationId`, `serverTime`, `moveKey`. Clients look up visuals from `moveKey` in shared move data.

**Client to server (unreliable `Combat.Aim`)**: `seq`, `aim` while charging or channeling; server keeps the newest.

## Luau sketch (shared types)

```lua
--!strict
export type Action = "M1" | "X" | "C" | "V" | "G" | "Q" | "Block" | "Dash"
local ACTIONS: { [string]: true } = { M1 = true, X = true, C = true, V = true, G = true, Q = true, Block = true, Dash = true }

local function readIntent(action: unknown, seq: unknown, pressed: unknown, aim: unknown): (Action?, number?, boolean?, Vector3?)
	if type(action) ~= "string" or not ACTIONS[action] then return nil end
	if type(seq) ~= "number" or seq ~= seq or seq % 1 ~= 0 or seq < 0 or seq > 65535 then return nil end
	if pressed ~= nil and type(pressed) ~= "boolean" then return nil end
	local dir: Vector3? = nil
	if typeof(aim) == "Vector3" then
		local m = (aim :: Vector3).Magnitude
		if m == m and m > 0.5 and m < 1.5 then dir = (aim :: Vector3).Unit end
	end
	return action :: Action, seq :: number, pressed :: boolean?, dir
end
```

## Application to Smash Universe

The live game has one combat remote with `(action, value)` and a separate FX remote; that is already close. Add `seq` and the `Result` reply, keep action names a closed set shared with the data module, and stop sending per-hero ad-hoc payloads. Remote names: the access-control guide advises against predictable descriptive names for sensitive instances; that is low value here because the protocol is intent-only, so readability wins.

Buffer-packed libraries ([K34](K34%20Networking%20library%20survey.md)) are not needed: an M1 intent is a handful of bytes, and combat traffic is far below the 500 per second budget.

## Failure checklist
- Remote accepts a target or damage field.
- Action name strings built from user data (string concat).
- Aim used without normalizing (a 1e9 vector becomes a teleport or NaN).
- Per-hero remotes created at runtime with different validation.

## Sources
- [Remote events guide](https://create.roblox.com/docs/scripting/events/remote) (read).
- [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) (read).
- [Access control](https://create.roblox.com/docs/scripting/security/access-control): naming advice (read).
- [Gambetta prediction article](https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html): sequence numbers (read).

## Evidence limits
Schema not implemented; payload sizes not measured.

## Next exercise
List every `FireServer` call in client scripts and map each to this schema; anything that does not fit is a validation risk.

Related: [K Combat Systems Engineering](INDEX.md) · [K30 Validating combat remote arguments](K30%20Validating%20combat%20remote%20arguments.md) · [K20 Predicted presentation with authoritative hits](K20%20Predicted%20presentation%20with%20authoritative%20hits.md) · [Payload design before compression](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Payload%20design%20before%20compression.md)
