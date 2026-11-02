---
title: Pooling, cleanup and lifecycle
tags: [vfx, roblox, pooling, cleanup, lifecycle, performance]
date: 2026-10-25
---
# Pooling, cleanup and lifecycle

## Purpose
Keep effects from leaking instances, leaving ghost particles or trails, or stuttering when spawned in combat. This applies to every repeated effect (M1 sparks, dash trails).

## Mechanism (own words)
- Roblox's performance guide says particles, decals and textures don't batch well, so they add draw calls. **Property changes to ParticleEmitters can have a dramatic performance impact.**
- Instance creation and destruction during fights costs CPU. Reuse pre-built templates instead.
- Lifecycle facts:
  - `Enabled` false lets particles finish their lifetimes;
  - `Clear()` removes them instantly;
  - Trails keep old segments until their Lifetime ends unless cleared.
- The Lightning Beams module uses a PartCache (part pool) by default, and its author recommends disabling effects when far away. Community, not official.
- The vault's Forge runtime note: the installed EmitModule returns `Finished` without a `Clear`. "Finished" doesn't prove the visuals are gone.

## Roblox recipe: pool per effect type (client)
```lua
-- ponytail: fixed-size pool per effect; grow-on-demand only if profiling shows misses
local Pool = {}
Pool.__index = Pool

function Pool.new(template: Instance, size: number, parent: Instance)
	local self = setmetatable({ free = {}, template = template, parent = parent }, Pool)
	for _ = 1, size do
		local c = template:Clone()
		c.Parent = parent -- parked far away or under a hidden folder, emitters disabled
		table.insert(self.free, c)
	end
	return self
end

function Pool:take()
	return table.remove(self.free) or self.template:Clone()
end

function Pool:give(c: Instance)
	for _, d in c:GetDescendants() do
		if d:IsA("ParticleEmitter") then d.Enabled = false d:Clear()
		elseif d:IsA("Trail") then d.Enabled = false d:Clear()
		elseif d:IsA("Beam") or d:IsA("Light") then d.Enabled = false end
	end
	table.insert(self.free, c)
end

return Pool
```
**Sizes:** M1 spark pool 12 per client; heavy impact 6; dash 4 per character in view.

**Positioning:** move the pooled carrier with `PivotTo` or by setting the attachment's `WorldCFrame`. Don't reparent per use.

**Cancellation contract (every effect):**
1. Cancel source-phase layers (charge glow) immediately with Clear.
2. Let released world layers (smoke already in the air) finish naturally.
3. Restore any camera or post-processing change.
4. Return to the pool at the computed finish time.

## Failure checklist
- `Destroy()` on an emitter mid-life (particles vanish abruptly) or never destroying (leak).
- Trails re-enabled at a new position without Clear (map-wide streaks).
- Changing emitter properties every frame for animation. Prefer NumberSequences and Emit; animate attachments instead.
- Pools without a cap growing without limit in long sessions.
- Treating Forge's `Finished` as "all particles gone".

## Sources
- Roblox performance guide, local import `.../performance-optimization/improve.md`: particles add draw calls; emitter property changes can hurt performance; transparency overdraw. Online: https://create.roblox.com/docs/performance-optimization/improve
- Roblox ParticleEmitter and Trail references, local imports (Enabled, Clear).
- [DevForum: Lightning Beams v1.1](https://devforum.roblox.com/t/843534): read; PartCache, disable when far (community).
- Vault: [Separate effect birth, cancellation and replay authority](../../Non-mesh%20Production/Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md); [Forge installed-runtime compatibility](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md).

## Evidence limits
The pool code and sizes are untested proposals. The performance claims come from Roblox docs without SMASH measurements.

## Next test
Spam 200 M1 sparks in 60 s with and without the pool, and compare instance count and frame time in the MicroProfiler (`Perform/Scene/UpdateView` covers particle updates).

Related: [Track index](INDEX.md) · [Performance budget](25%20Performance%20budget%20and%20mobile%20limits.md) · [Emit burst and sequencing pattern](23%20Emit%20burst%20and%20sequencing%20pattern.md)
