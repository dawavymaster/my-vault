---
title: Emit burst and sequencing pattern
tags: [vfx, roblox, emit, scripting, timing]
date: 2026-10-25
---
# Emit burst and sequencing pattern

## Purpose
Play a multi-layer effect on an exact timeline (core at 0.00 s, ring at 0.02 s, smoke at 0.05 s), using attributes on each emitter, compatible with how Forge-style templates are described.

## Mechanism (own words)
- Community practice (DevForum): set `Rate` 0 or `Enabled` false and call `Emit(count)` from script for bursts; tune Lifetime so particles end on time.
- Official docs: `Emit()` spawns instantly (default 16 if no count); `Clear()` removes existing particles.
- A DevForum thread found that cloning a template and calling Emit the same moment produced nothing until a 0.1 s wait. No cause was confirmed. The safe pattern is to **keep templates already parented in the world (pooled) or defer one frame** after parenting.
- Forge templates use attributes such as `EmitDelay`, `EmitCount` and `EmitDuration` (per its docs). The vault's Forge runtime note found the docs' EmitDuration description ambiguous and the installed module treating it separately, so match the installed module, not this sketch.

## Roblox recipe: attribute-driven sequencer (client)
Attribute convention for a template folder (use only where Forge isn't driving the effect):
- ParticleEmitter: `EmitDelay` (s), `EmitCount` (int).
- Beam/Trail: `EmitDelay` (s), `EnableDuration` (s).

```lua
-- Plays one effect template already cloned to its world position.
-- Returns the time when everything is expected to be gone.
local RunService = game:GetService("RunService")

local function play(root: Instance): number
	RunService.Heartbeat:Wait() -- one frame after parenting (see DevForum Emit issue)
	local finish = 0
	for _, inst in root:GetDescendants() do
		local delay = inst:GetAttribute("EmitDelay") or 0
		if inst:IsA("ParticleEmitter") then
			local count = inst:GetAttribute("EmitCount") or 0
			task.delay(delay, inst.Emit, inst, count)
			finish = math.max(finish, delay + inst.Lifetime.Max)
		elseif inst:IsA("Beam") or inst:IsA("Trail") then
			local dur = inst:GetAttribute("EnableDuration") or 0
			task.delay(delay, function() inst.Enabled = true end)
			task.delay(delay + dur, function() inst.Enabled = false end)
			local tail = inst:IsA("Trail") and inst.Lifetime or 0
			finish = math.max(finish, delay + dur + tail)
		end
	end
	return finish
end
```
The caller schedules cleanup at `finish + 0.1` (return to pool or Destroy; see [pooling](24%20Pooling%20cleanup%20and%20lifecycle.md)).

**Server-client split:** the server validates the hit and fires one RemoteEvent with (effectId, CFrame, attacker, seed). Every client plays the effect locally. The server never creates particles for gameplay hits. The attacker may play predictively at input, with the impact gated on confirmation (see the vault replication note).

## Failure checklist
- Template cloned and emitted in the same frame (empty burst).
- `wait()` chains instead of scheduled delays (drift across layers).
- Lifetime.Max ignored when computing cleanup, so particles get cut off.
- Effects created on the server, so they replicate as instances (bandwidth, latency).
- Attribute names colliding with Forge's semantics in a Forge-managed template.

## Sources
- [DevForum: breakdown on how VFX work](https://devforum.roblox.com/t/breakdown-on-how-vfx-work/1827443): read; Rate 0 plus Emit pattern (community).
- [DevForum: Emit() not running](https://devforum.roblox.com/t/emit-not-running/2851677): read; same-frame clone issue, no confirmed cause (community).
- Roblox ParticleEmitter reference, local import: Emit, Clear, Enabled semantics.
- [VFX Forge particle docs](https://docs.zilibobi.dev/vfx-forge/effects/particle/): read; EmitCount, EmitDelay, EmitDuration wording.
- Vault: [Forge installed-runtime compatibility](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md); [Replicate approved effect intent](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md).

## Evidence limits
The code is an untested sketch. The one-frame defer is a hypothesis-driven safeguard, not a confirmed fix.

## Next test
In a test place, clone a template and Emit with no wait, one Heartbeat, and 0.1 s, then record which bursts appear.

Related: [Track index](INDEX.md) · [Pooling, cleanup and lifecycle](24%20Pooling%20cleanup%20and%20lifecycle.md) · [VFX Forge and community tools](28%20VFX%20Forge%20and%20community%20tool%20landscape.md)
