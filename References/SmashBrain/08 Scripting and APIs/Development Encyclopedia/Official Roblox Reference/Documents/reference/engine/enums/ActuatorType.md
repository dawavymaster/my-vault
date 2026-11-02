---
title: ActuatorType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ActuatorType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActuatorType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ActuatorType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActuatorType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The active physics component of the constraint.


The active physics component of the constraint.


## Items

### None

The motor and servo components are both disabled.


**Value:** 0

### Motor

The motor component is enabled. Motor properties are active and the
actuator will apply continuous force.


**Value:** 1

### Servo

The servo component is enabled. Servo properties are active and the
actuator will apply force to approach the servo's target.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
