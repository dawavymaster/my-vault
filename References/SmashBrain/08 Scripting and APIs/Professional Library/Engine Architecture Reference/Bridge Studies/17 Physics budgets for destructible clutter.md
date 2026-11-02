---
title: "17 Physics budgets for destructible clutter"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 17 Physics budgets for destructible clutter

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Question and source boundary

An action scene becomes slow after an explosion scatters many objects. The hypothesis is that too many active interacting bodies remain in simulation, rather than the explosion's initial particle burst. Godot's rigid-body guidance establishes a distinction between authored placement and simulated motion. Roblox assemblies, constraints, collision filtering, and ownership must be inspected in their own current API context.

## Baseline and capture

Create a repeatable isolated explosion with fixed object count, shape complexity, initial arrangement, and authored impulse policy. Capture active body counts, observed physics cost, contact density where available, and frame-time behavior during the burst and settling period. Include a control with the same visual clutter but no permitted gameplay interaction to distinguish decorative needs from mechanical requirements.

Do not benchmark only the first second. Watch the long tail when objects pile up, constraints remain connected, or small movements prevent settling. Record whether the workload returns near its intended quiet state. A scene that gradually degrades over repeated explosions needs a lifetime investigation as well as a single-frame budget.

## Candidate experiment

Test a deliberate separation between authoritative interactive debris and cosmetic presentation. Preserve the few pieces that affect traversal or combat and give purely decorative fragments a bounded lifetime or supported simplified representation. This is a design proposal, not permission to remove gameplay collision indiscriminately. Any client-local cosmetic version must not become the basis for authoritative hit results.

Compare shape complexity or collision participation only where the intended mechanic allows it. Include a player standing among debris, a fast object crossing the region, and a cleanup triggered during a cinematic. Ensure that deleting a decorative object does not leave an attachment, sound, or callback alive. Do not drive a simulated object every render frame to make it appear calmer.

## Quality-preserving acceptance and rollback

Accept when the relevant physics cost and settling tail improve while the explosion retains its directed weight, major trajectories, and gameplay consequences. Review the result from the gameplay camera and in a close cinematic shot. A mechanically harmless fragment may still be visually important at contact and should not disappear before it communicates force.

Retain the prior effect package and collision policy in the isolated branch. Revert if traversal, authoritative contact, or the intended impact changes. Document the exact decorative-versus-interactive classification so later content does not accidentally promote an untracked cosmetic object into gameplay authority.

## Claude prompt

“Profile the explosion and its settling tail. Classify every fragment by gameplay and visual role, then test one bounded simplification without changing approved character motion or gravity. Validate player interaction, cleanup, and normal-speed weight. Provide rollback criteria for altered collision, missing force cues, or retained physics work.”

Source: [Godot 4.7 reference](../Reference/tutorials/physics/rigid_body.md). Review scope: Full source page read; motion ownership and physics integration are the selected transfer concepts.

Related: [Bridge index](INDEX.md) · [03 One motion owner through a cinematic handoff](03%20One%20motion%20owner%20through%20a%20cinematic%20handoff.md) · [12 Optimization begins with the players bad moment](12%20Optimization%20begins%20with%20the%20players%20bad%20moment.md) · [Library index](../INDEX.md).
