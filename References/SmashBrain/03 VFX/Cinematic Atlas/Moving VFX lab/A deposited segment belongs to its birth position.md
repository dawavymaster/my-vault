---
title: "A deposited segment belongs to its birth position"
date: 2026-10-16
tags: [vfx, motion, trail, offline-experiment]
status: offline-tested-runtime-untested
---

# A deposited segment belongs to its birth position

A moving object and its residual effect need separate coordinate decisions. In this prototype, the cyan head evaluates the current path position. Each blue segment stores two path positions from its birth interval, then receives a small authored drift perpendicular to its original path tangent. It does not rebuild those endpoints around the current head. The result leaves a spatial history behind the source rather than dragging a rigid blue accessory along with it.

The birth ledger names twenty-four records, from trace-000 through trace-023. Each contains an absolute source birth time, two original endpoints and a deterministic drift vector. Random choices are derived from the record identity, channel name and seed. The history can therefore be evaluated directly at a requested time without replaying a mutable simulation from frame zero. The same seed reproduces the saved pixels in a fresh audit process, while a changed seed alters the trail drift. This is reproducibility of an authored model on the current environment, not a network synchronization result.

The script specifically checks trace-010 at several later times. Its endpoint equals its stored birth endpoint plus drift multiplied by age. That relationship is independent of where the head has traveled in the meantime. It is a small but meaningful ownership check: a future refactor that accidentally transforms every old segment by the current source position would violate the declared model. The intended behavior is visible in the layer sheet, where the head moves through the curve while older marks occupy earlier regions.

The term trail here describes the appearance and retained position history, not a literal Roblox Trail implementation. The official Roblox documentation describes a Trail using two moving attachments and connecting their recorded positions into a surface. The offline renderer instead composites analytic capsules with independently aged endpoints. No attachment pair, engine ribbon, texture-coordinate mode or camera-facing behavior was tested. Converting this design into a native trail or into particles would be a separate representation choice with different constraints.

The drift is also an artistic parameter, not a physical prediction. There is no velocity field, drag solver or turbulence simulation. Each mark moves along its assigned normal at a constant rate, which contributes to the beaded silhouette. This makes the cause easy to inspect, but it does not justify claims of smoke, plasma or realistic dissipation. A future design could use stationary history, a shared flow field or connected geometry; each should be compared against the intended image responsibility rather than chosen because its technical name sounds more advanced.

An AI authoring brief should name the coordinate owner of every layer. Specify whether a glow stays with the actor, whether expelled marks stay near their birth positions, and what independent movement is allowed after emission. Request a stopped-source test and a layer-isolated image, not only a beauty render while everything is moving. For teleportation or cinematic relocation, define what happens to the old history before reconnecting the new source. The current experiment contains no discontinuity, so it leaves that reset behavior as an explicit future requirement rather than implying that a continuous-path test covers it.

Evidence: [Deterministic birth ledger](Artifacts/birth-ledger.json) · [Authoring source](Artifacts/moving_lab.py) · [Roblox Trail guide](https://create.roblox.com/docs/effects/trails)

Related: [Emission cadence belongs to effect time rather than update count](Emission%20cadence%20belongs%20to%20effect%20time%20rather%20than%20update%20count.md) · [Emission space and inherited motion on moving heroes](../../Development%20Studies/VFX%20production/Emission%20space%20and%20inherited%20motion%20on%20moving%20heroes.md) · [Trail attachment frames and ribbon twisting](../../Development%20Studies/VFX%20production/Trail%20attachment%20frames%20and%20ribbon%20twisting.md)
