---
title: K30 Validating combat remote arguments
tags: [research, combat, security, validation, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K30 Validating combat remote arguments

**Purpose:** the exact type and value checks every combat remote handler runs before touching game state.

## Mechanism

Roblox lists the attacker's powers plainly: exploiters can fire any remote at any rate with any arguments except the first Player argument, decompile replicated scripts, own their character's physics, and change anything locally. Validation layers, in order:
1. **Type and structure:** exact types with `typeof`; reject tables where instances are expected (a table can impersonate an instance with fake `ClassName` and `Parent` fields); bound string lengths and table sizes.
2. **Value:** `math.isfinite` on every number (NaN passes `typeof` and fails every comparison silently, so a range check alone lets it through; infinity breaks math); enums from a closed set; vectors normalized and finite.
3. **Context and permission:** is the character alive, in a match, not in the lobby, not in a cinematic, allowed this action now.

The `t` library offers declarative runtime type checks and exists precisely to stop bad remote data crashing servers; hand-written checks are fine for a small schema.

## Luau sketch

```lua
--!strict
local function finite(n: unknown): boolean
	return type(n) == "number" and math.isfinite(n :: number)
end

local function finiteVector(v: unknown): boolean
	if typeof(v) ~= "Vector3" then return false end
	local x = v :: Vector3
	return math.isfinite(x.X) and math.isfinite(x.Y) and math.isfinite(x.Z)
end

local function isFighterModel(v: unknown): boolean
	return typeof(v) == "Instance" and (v :: Instance):IsA("Model")
		and (v :: Model):IsDescendantOf(workspace)
		and (v :: Model):FindFirstChildOfClass("Humanoid") ~= nil
end

-- Self-check
assert(not finite(0/0) and not finite(math.huge) and finite(3))
assert(not finiteVector({ X = 1, Y = 2, Z = 3 })) -- table impersonation rejected
```

## Application to Smash Universe

- `SpiderCombatServer` checks `type(action) == "string"` only; `value` is passed straight into `Combat.Action`. Every action branch must validate `value` for its own type (boolean for Block, Vector3 for aim, nothing else).
- The current protocol never accepts targets, which removes the biggest class of bugs; keep it.
- Context checks already exist (`busy`, `locked`, lobby flags); centralize them in the admission function so new kits cannot skip them ([K35](K35%20Combat%20state%20machine%20reference.md)).
- Admin remotes (`OwnerAdmin134.Command`) are out of scope here but deserve the same checks.

## Failure checklist
- `if value < 0 or value > max` with no `isfinite`.
- `typeof(x) == "table"` accepted where an Instance is expected.
- String inputs used as table keys without a whitelist (`Combat[action](...)` style dispatch on user strings).
- Errors thrown from handlers on bad input (fill logs; prefer silent reject plus a counter).

## Sources
- [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics) (read).
- [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary): read type/structure, value validation, NaN section.
- [t README](https://github.com/osyrisrblx/t) (read).
- Local export `SpiderCombatServer.lua`.

## Evidence limits
The self-check asserts were not executed. `Combat.Action` branches were not all read.

## Next exercise
Read every branch of `Combat.Action` in live source and record which ones validate `value`.

Related: [K Combat Systems Engineering](INDEX.md) · [K28 Combat remote schema](K28%20Combat%20remote%20schema.md) · [Finite numbers units and range validation](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Finite%20numbers%20units%20and%20range%20validation.md) · [Structural validation before expensive work](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Structural%20validation%20before%20expensive%20work.md)
