---
title: Lightning with stable connections and brief branches
date: 2026-10-16
tags: [vfx, non-mesh, lightning, thor, flash, production-recipe]
status: original-prototype-specification
implementation: false
---

# Lightning with stable connections and brief branches

## Source boundary and intended result

This is an original design recipe grounded in Roblox's attachment-and-beam mechanism and Riot's emphasis on visual hierarchy. It is not a reconstruction of an unidentified lightning video. [Beams](https://create.roblox.com/docs/effects/beams), [VFX hierarchy](https://www.riotgames.com/en/portfolio-and-reel-suggestions). The hero notes identify Thor with cool thunder and Flash with gold lightning. Borrow that identity while preserving their existing kits; do not introduce extra chained hits or stuns through a visual experiment.

The selected prototype is Thor energy connecting Mjolnir to an approved endpoint. Use a network of short beam spans plus particles, with no imported visible lightning mesh. A separate Flash variant can reuse authoring controls, but should express fast shedding and short-lived motion rather than a stationary thunder connection. Shared tooling does not require identical behavior or a palette swap as the entire design.

## Layer plan

| Layer and job | Carrier and space | Orientation and phase |
| --- | --- | --- |
| Main conductive path: explain the connection | Ordered world-space nodes from actual source to endpoint | Short beam spans, stable over a deliberately chosen pulse. |
| Bright inner path: sharpen the primary stroke | Same node network with smaller width | Narrow high-value accent during the pulse peak. |
| Branches: suggest discharge away from the path | Secondary node chains born from the primary path | Shorter, dimmer and shorter-lived than the main path. |
| Source crackle: reveal origin | Hammer or body attachment | Small local spans/particles before and after release. |
| Endpoint burst: show arrival | Contact carrier under the current targeting contract | Compact directional sparks at contact; no new hit logic. |
| Residual motes: separate strike from aftermath | World-space particles | Sparse departure after the main path clears. |

## A coherent lightning graph

Define a primary spine between source and destination. Add bounded lateral offsets to intermediate nodes, with the ends fixed. Treat the offset pattern as a designed shape that lasts for a pulse rather than redrawing every node independently every render frame. New pulse shapes can be generated from recorded seeds. This makes comparison reproducible and avoids a connection that vibrates into an unreadable fuzzy band.

Place branches at selected nodes with a clear hierarchy. Most should end before reaching the destination; otherwise the result reads as several equally important attacks. Vary branch length and direction while retaining a common force field around the main connection. Avoid an evenly spaced comb or a regular zigzag. A mathematically tidy pattern can look less energetic than an asymmetrical pattern whose dominant route remains legible.

For a source that moves, update its endpoint attachment coherently and decide whether interior nodes follow the current spine or represent a briefly persistent world-space discharge. Mixing those interpretations without a contract creates rubber-band bends. If the target disappears or the effect is cancelled, terminate the network and its residual layers according to the existing lifecycle. Decorative branches must not imply additional targets, hitboxes or control denial.

## Pulse design and AI authoring

Request a graph schema containing source, destination, primary nodes, branch parents, widths, pulse envelopes and random seeds. The AI can generate candidate graph shapes, but it must inspect them at the final screen scale. A thin branch that looks elegant in a large editor screenshot may become noise or vanish during play. A bright spine can survive with fewer branches if its rhythm and contact are strong.

Separate shape variation from brightness variation. Compare a fixed network with a changing intensity envelope, then compare alternative networks with the same envelope. This reveals whether energy comes from the geometry of the path, the pulse timing or merely excessive flashing. No universal pulse frequency is prescribed here. Favor a short, readable discharge and record actual presentation behavior; do not use continuous high-frequency flicker as a shortcut for power.

For Flash's variant, attach emission to the approved running motion and leave a small amount of residue in world space. Keep the runner visible and the sprint technique unchanged. A long persistent cage around the body can obscure the footwork and turn rapid movement into an indistinct glowing mass. The variant is a proposed authoring exercise, not authorization to replace approved locomotion or current VFX.

## Failure, reduced tier and prompt

Reject dangling arcs with no meaningful source, branches as bright as the primary stroke, nodes that jump across the body, and an endpoint corona that floats away from contact. Review bright and dark backgrounds, a distant observer and the camera looking almost along the main path. Test a repeated cast so old branches do not survive into the next discharge.

The reduced tier keeps a strong main route, source and contact while reducing branches and motes. It should preserve where the strike goes rather than preserving all decorative crackle. Runtime cost is unknown until the actual segment count, overlap and update behavior are profiled.

Claude prompt: “Generate a seeded lightning network with one dominant connection and subordinate branches. Separate shape and brightness experiments. Show the node graph, phase envelopes, repeated-cast cleanup and target-camera view. Preserve Thor or Flash identity through motion behavior as well as color. Use no visible imported lightning mesh and make no gameplay changes.”

Related: [Recipe index](INDEX.md), [Directed beam](03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md), [Impact and dust](06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md), [Thor](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Thor.md), [Flash](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/The%20Flash.md).
