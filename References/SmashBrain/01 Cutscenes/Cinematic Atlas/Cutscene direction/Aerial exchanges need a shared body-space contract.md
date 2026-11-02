---
title: "Aerial exchanges need a shared body-space contract"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Aerial exchanges need a shared body-space contract

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

When two characters fight in the air, the ground no longer supplies an obvious support reference. Direction must establish how the bodies relate: who is carrying momentum, who is rotating around whom, and what causes each change. Without that contract, both actors can appear to slide along independent animation curves while their hands or feet briefly overlap by accident.

Define a shared action frame for each exchange. It may follow the attacker, the receiver or a point between them, but its ownership must be explicit. Record the intended separation, facing and contact surfaces at the beginning, contact and release. A carried target requires a grip relation; a struck target requires a believable transition from incoming momentum to recoil. The two cases should not share an unexplained attachment throughout the entire sequence.

Preserve a reference for gravity and scale even when the camera moves freely. A distant horizon, rotating city below or a stable approach vector can orient the viewer. Deliberate inversion may be exciting, but it should be motivated by the choreography rather than accidental camera roll. Costume movement, limbs and effects should respond to the same implied travel, otherwise the shot contains several contradictory directions.

A failure is an aerial throw where the receiver changes velocity before the attacker releases the grip. Another is a midair contact that succeeds for one body size but penetrates or misses another. Test with simple colored rigs and visible contact markers before effects. Review the exchange from the final camera and a diagnostic side view. The camera view establishes readability; the side view exposes hidden interpenetration. Deliver the shared-frame contract, ownership changes and representative proportion cases. Any gameplay capture or control denial belongs only to authorized G behavior. If the target disappears, cancel the relational animation rather than letting the attacker continue holding an empty offset and pretending the hit occurred.

## Production evidence and limits

Disney’s dynamics paper separates directed explosive motion from later collision-solving when that additional work is needed. [Interactive Script Based Dynamics in Big Hero 6](https://media.disneyanimation.com/uploads/production/publication_asset/142/asset/0218_Interactive_Script_Based_Dynamics_in_Big_Hero_6.pdf)

Retrieval scope: Complete one-page primary paper text read; figures not directly visually inspected. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [Preserving the opponent as a believable participant](Preserving%20the%20opponent%20as%20a%20believable%20participant.md) — gives the receiver a purposeful reaction.
- [Flight choreography built from destinations and decisions](Flight%20choreography%20built%20from%20destinations%20and%20decisions.md) — connects the exchange to a destination and route.
- [Camera clearance as a swept volume problem](../../Development%20Studies/Cinematography/Camera%20clearance%20as%20a%20swept%20volume%20problem.md) — tests both actors and the moving camera inside the shared aerial corridor.
