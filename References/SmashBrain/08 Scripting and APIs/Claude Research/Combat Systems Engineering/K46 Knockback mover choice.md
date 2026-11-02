---
title: K46 Knockback mover choice
tags: [research, combat, physics, knockback, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K46 Knockback mover choice

**Purpose:** compare the four ways to push a character on Roblox and pick one per use, based on the API documentation rather than forum folklore.

## Mechanism

| Method | What it does (docs) | Duration | Ownership rule | Good for |
|---|---|---|---|---|
| Set `AssemblyLinearVelocity` | Sets the assembly's velocity once; docs warn direct setting can look unrealistic and suggest constraints or impulses | One instant, then gravity, friction and the Humanoid's own control decay it | Server-owned: set from server. Client-owned through **automatic** ownership: either side may set it. A client cannot set a server-owned part | Small pushes (M1 shove) |
| `ApplyImpulse(v)` | Instant impulse at the center of mass; resulting velocity depends on mass, so heavier assemblies need a bigger impulse | Instant | Same rule as above | Explosions; scale by `AssemblyMass` |
| `LinearVelocity` constraint | Applies whatever force is needed (up to `MaxForce`) to **hold** a velocity along a vector, line or plane; `ForceLimitMode` PerAxis can exclude axes | As long as it exists | It is an instance: created on the server it replicates; the owner simulates it | Consistent-distance launches regardless of ground or air |
| `AlignPosition` | Drives an attachment toward a target position | As long as it exists | Same | Scripted paths, pulls toward a point |

Community leads (DevForum, unverified): server `ApplyImpulse` on a player character "did nothing" because the player owns it; server velocity writes "work but decay"; a server-made LinearVelocity looked like teleporting on other screens for one poster; client-side LinearVelocity was the accepted answer in one thread; AlignPosition left airborne targets floating until removed; values must be tuned per character. These match the ownership rules above: whoever simulates the victim decides how the push looks.

## Recommendation for Smash Universe

| Use | Method |
|---|---|
| M1 shove (non-finisher) | Small velocity change, tolerant of being partly lost; or none (owner: punches slow, very short tail) |
| M1 finisher push | Short-lived `LinearVelocity` (0.12 to 0.2 s) with horizontal-only axes, then removal; no knockdown |
| G launches | `LinearVelocity` for the launch phase with server ownership for its duration, then free fall ([K48](K48%20Knockback%20recipes%20for%20finisher%20and%20G.md)) |
| Explosion pushes on props and debris | `ApplyImpulse` scaled by mass |
| Scripted carries | CFrame or AlignPosition under server ownership ([K44](K44%20Grabs%20pulls%20and%20paired%20control.md)) |

Always remove constraints by deadline with a generation guard, and never leave a LinearVelocity on a character that dies.

## Failure checklist
- Impulse with a constant value across heroes of different mass (Godzilla vs Ant-Man).
- Velocity set on a client-owned root with no ownership plan.
- LinearVelocity with `MaxForce = math.huge` left on (character cannot land or be hit away by others).
- Knockback applied by an X/C/V that reads as a knockdown.

## Sources
- [BasePart reference: AssemblyLinearVelocity, ApplyImpulse, SetNetworkOwner](https://create.roblox.com/docs/reference/engine/classes/BasePart) (read).
- [LinearVelocity guide](https://create.roblox.com/docs/physics/constraints/linear-velocity) and [reference](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity) (read).
- [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints) (read legacy conversion notes).
- [Assemblies](https://create.roblox.com/docs/physics/assemblies) (read root part and velocity table).
- DevForum leads: [battleground knockback](https://devforum.roblox.com/t/2545817) (read via summary), plus search-result summaries of three other knockback threads (not opened).

## Evidence limits
No knockback test was run; forum reports are anecdotal.

## Next exercise
In a 2-client test, apply each method to a player character from the server and record the victim's and a bystander's view at the 4G preset.

Related: [K Combat Systems Engineering](INDEX.md) · [K47 Ownership during knockback](K47%20Ownership%20during%20knockback.md) · [EP46 Mass-aware impulses and authority without accidental spin](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP46%20Mass-aware%20impulses%20and%20authority%20without%20accidental%20spin.md)
