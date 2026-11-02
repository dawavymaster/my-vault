---
title: UniversalConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UniversalConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UniversalConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Ensures two axes on two bodies remain perpendicular.


A **UniversalConstraint** ensures two axes on two bodies remain perpendicular.
Contextually, this constraint is more restrictive than a
[BallSocketConstraint](BallSocketConstraint.md) but less restrictive than a
[HingeConstraint](HingeConstraint.md) by one degree of freedom.

Example applications of this constraint include transmitting power between the
transmission and drive shafts of cars, robotics, and more.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Limits

Enabling the [LimitsEnabled](UniversalConstraint.md) property
exposes the [MaxAngle](UniversalConstraint.md) limit to restrict
tilt within a cone, as well as
[Restitution](UniversalConstraint.md) which defines the
elasticity of the attachments when they reach the limit.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### UniversalConstraint.LimitsEnabled

Determines whether the angular motion of attachments' primary axes is
limited.


This property, when enabled, limits the relative angular motion of the
primary axes of attachments through a cone constraint. The default value
is false.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Universal

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### UniversalConstraint.MaxAngle

The max angle, in degrees, of the constraint's limiting cone.


This property determines the max angle, in degrees, of the constraint's
limiting cone, formed from [Attachment0](Constraint.md) and
its primary axis. The default value is 45 degrees.

In order for this property to take affect, the constraint's
[LimitsEnabled](UniversalConstraint.md) property must be
set to true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### UniversalConstraint.Radius

The constraint's visualization radius.


This property indicates the constraint's visualization radius, in studs.
Default value is 0.2.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### UniversalConstraint.Restitution

The restitution coefficient of the cone constraint.


This property determines the restitution of the two
[Attachments](Attachment.md) connected by the
[UniversalConstraint](UniversalConstraint.md) when they reach the end of the range specified
by [MaxAngle](UniversalConstraint.md). The value defaults to 0
and can be any floating number in the range of 0 to 1. Only applies when
[LimitsEnabled](UniversalConstraint.md) is set to true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#universalconstraint) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
