---
title: A directed beam with source travel and contact
date: 2026-10-16
tags: [vfx, non-mesh, beams, green-lantern, production-recipe]
status: original-prototype-specification
implementation: false
---

# A directed beam with source travel and contact

## Source boundary and intended result

Roblox beams connect two attachments with a textured surface whose width and curve can be controlled. A beam is a surface in space, not a solid cylinder. [Roblox beam construction](https://create.roblox.com/docs/effects/beams). The recipe below is an original proposal for a Green Lantern ring beam or battery-energy connection. It does not replace his solid constructs, change the dragon finale or imply that the existing effect has been tested here.

The prototype's visible energy is assembled from beams and particles, with no imported visible custom mesh. Hidden carriers locate the start, moving front and contact. Keep the source's exact attachment tied to the inspected animation. A dramatic shot is weakened immediately if the ray visibly comes from the wrist, chest or empty air while the performer presents the ring.

## Layer plan

| Layer and job | Carrier and space | Orientation and phase |
| --- | --- | --- |
| Source collar: show emission | Ring attachment, source-relative | Small glow and short directed particles during preparation/release. |
| Main connection: show force direction | Source and front/contact attachments | Narrow dominant beam; reaches only as far as the intended front. |
| Outer energy body: give material character | Secondary beam sharing the endpoints | Wider, softer and lower value; different internal texture scale. |
| Traveling accents: prevent a static pipe read | Controlled points along the beam axis | Short particles or moving beam accents travel away from the source. |
| Contact corona: identify the endpoint | World-space or target-relative carrier according to approved behavior | Radial or surface-biased burst at actual contact, not at every aim update. |
| Afterglow: show shutdown | Separate source and contact residues | Short decay after the main connection ends, preserving endpoint identity. |

## Construct a line with a beginning and destination

Author the beam texture around a strong longitudinal flow. Use broad energy streaks with quieter gaps, not evenly repeating dots that turn the effect into a conveyor belt. Make a source-to-target gradient deliberate: the viewer should not mistake a bright artifact halfway along the ray for the impact. A core and envelope may share endpoints while carrying different textures, widths and decay envelopes. They should not merely duplicate one another at full brightness.

Decide whether the move requires a traveling front or an effectively immediate connection. If a front is desired, animate the endpoint along the approved path and enable contact effects only on arrival. Stretching the full beam to its final target from the first visible frame would communicate a different event. This is visual staging, not a proposal to delay authoritative damage. Match the current combat timing or flag the conflict.

When the target or aim moves, distinguish smooth tracking from a genuinely new endpoint. A contact corona should not smear through walls because it inherited every position of a remote target. Do not curve the primary beam around an obstacle just to keep it visually connected if the move is meant to travel straight. Correct source/endpoint placement and gameplay meaning before decorative noise.

## AI authoring controls and revision test

Ask the AI author to expose front progress, core width, envelope width, axial flow and endpoint brightness as named controls. Build a small deterministic preview with a fixed source and moving endpoint. Then move the source while keeping the endpoint stable. This reveals whether the assembly belongs to the intended points or is effectively a screen overlay. Test the beam nearly along the camera's viewing direction, where a broad glow can hide both ends.

The generated texture must have a clean alpha boundary and a consistent directional texture rhythm. Produce original texture candidates or verify an asset's permitted use separately; do not extract another creator's atlas from their video. Inspect whether texture repetition changes distracting detail scale as the beam length changes. A short beam and a very long beam should still belong to the same power identity, though their decoration can differ.

Compare the main connection alone, core plus envelope, and the full assembly. If the full version loses the readable direction, identify the responsible layer. Keep a visible body silhouette near the source and enough empty space around the endpoint to read the result. The historical local Lantern note describes several revisions; current owner direction and actual code remain authoritative during any later implementation.

## Failures, reduced tier and prompt

Reject a beam that reads as a flat wide banner, a contact flash that precedes arrival, a detached source, or a line that remains after cancellation. Do not claim volumetric geometry because two crossing surfaces improve side visibility. That is a tested illusion only if the requested views were actually inspected.

For a reduced tier, preserve source, primary connection and endpoint cue. Remove secondary moving streaks before removing the causal line. Reduce width and coverage carefully so the effect remains recognizable without using extra overlapping glow to compensate.

Claude prompt: “Build a non-mesh Lantern energy connection whose source, travel and contact are separately readable. Author the phase graph and original directional textures. Show source-moving, target-moving, short-range, long-range and camera-aligned tests. Preserve the approved targeting and damage contract. State where the surface construction is visible and how the reduced tier retains the same action.”

Related: [Recipe index](INDEX.md), [Charge aura](02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md), [Lightning](04%20Lightning%20with%20stable%20connections%20and%20brief%20branches.md), [Green Lantern](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md).
