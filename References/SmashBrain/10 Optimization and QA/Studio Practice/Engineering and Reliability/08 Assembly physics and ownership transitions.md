---
title: "Assembly physics and ownership transitions"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Assembly physics and ownership transitions

## Evidence and scope

Roblox's **Assemblies** documentation describes connected parts as a physical assembly, with impulses affecting the assembly and anchoring altering its behavior. **Network ownership** explains distributed simulation and warns that client-owned physics is not trustworthy proof of a combat hit. [Assemblies](https://create.roblox.com/docs/physics/assemblies) · [Network ownership](https://create.roblox.com/docs/physics/network-ownership).

Review mode: both documentation bodies read. No live gravity, ownership, collision, or locomotion settings changed. The following examples are original proposed fixtures, not measured SMASH results.

## Original SMASH adaptation: write the physical promise first

A move's visual force and its gameplay displacement are separate decisions. A heavy-looking strike can use torso compression, recoil, sound, and ground-aligned effects without granting permission to launch an opponent. Start by identifying the authorized mechanic, target, duration, and recovery behavior. Consult the current scoped control permissions; older notes with blanket G-only wording are not sufficient authority for a new implementation.

For any permitted physical movement, record which assembly is affected, its current mass, root, anchored state, collision policy, and network owner. Inspect the complete connected mechanism rather than the visible part alone. A decorative attachment can unexpectedly change mass or collision. An imported weapon may appear harmless while becoming part of the character's physical assembly. Diagnose that before compensating with a stronger impulse.

Use a unit contract. State whether a quantity is position, velocity, acceleration, impulse, or duration, and which coordinate frame it uses. For an ideal instantaneous change, the conceptual relationship is impulse equals mass times velocity change. That is a starting model, not a guarantee of the observed trajectory in a colliding humanoid simulation. Existing velocity, gravity, constraints, controller forces, and contacts all affect the result.

## Concrete fixture: the same authorized self-motion on two rigs

Create an isolated synthetic rig pair with different attached prop masses, then apply the same authored self-motion intent through the proposed implementation. Record desired and observed displacement, velocity, ground contact, and recovery. If one travels farther, determine whether the design wants equal velocity change, equal impulse, or equal visible distance. Those are different contracts, and tuning one constant cannot satisfy all three automatically.

For a gravity study, compare an uncluttered reference trajectory with a grounded scenario and a collision scenario. Record the gravity actually configured in the test rather than assuming a terrestrial value. Do not change global gravity to make one cinematic look good; a local presentation or an explicitly owned permitted motion may be the appropriate design. Keep R6 limbs rigid and do not invent knee bending as a physics solution to poor foot placement.

Ownership transitions need a deliberate restore policy. Anchoring and unanchoring can affect ownership behavior, so restoring only a transform is not a complete cleanup plan. Decide whether the prior owner remains valid and whether automatic ownership should resume. A departed player is not a valid long-term owner. Test the transition from both the acting client's view and an observer's view.

## Failure signatures

Different movement with different cosmetics suggests assembly mass or collision changes. A stable server view with a jittery local view suggests ownership or correction behavior. An object that remains frozen after a move suggests an unreleased anchor or constraint. A target damaged without server-observed contact suggests excessive trust in a client-owned touch signal. A foot sliding only while the root is moving suggests an animation/controller mismatch rather than a missing force.

## Acceptance checks and prompting

Require an assembly inspection record, a before/after ownership record, and the current motion contract. Test cancellation, actor replacement, contact with geometry, and restoration after an interrupted action. Verify that decorative VFX do not unexpectedly collide, query as hit candidates, or become authoritative physical evidence.

Ask Claude: “Explain the units and reference frame of every motion quantity, identify the assembly and owner, and show how cancellation restores the current legitimate controller. Distinguish observed physics from the artistic motion of a presentation proxy.” This makes a physics change reviewable while retaining the approved locomotion and the legal move behavior.

Related: [Prediction](03%20Prediction%20without%20false%20contact.md) · [Resource leases](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Remote validation](07%20Remote%20validation%20and%20bounded%20evidence.md) · [Index](INDEX.md).
