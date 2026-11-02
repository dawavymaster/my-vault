---
title: TorsionSpringConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TorsionSpringConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TorsionSpringConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A rotational spring that opposes the angular motion between two axes.


A **TorsionSpringConstraint** applies a torque based on a relative angle and a
relative angular velocity. Specifically, torsion springs try to bring two axes
from two parts together in a compliant way.

Correct orientation of a torsion spring's attachments is important. The
constraint will attempt to bring the
[SecondaryAxis](Attachment.md) of each attachment into
alignment. When building mechanisms like swinging doors, ensure that the
secondary axes are **perpendicular** to the intended axis of rotation.

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.

#### Damping

The [Damping](TorsionSpringConstraint.md) value controls how fast
the spring's oscillation dies down. A value of 0 allows the spring to
oscillate endlessly, while higher values bring the spring to a rest more
quickly.

#### Stiffness

[Stiffness](TorsionSpringConstraint.md) sets the torsional
strength of the spring. Higher values create a spring that responds with more
force.

#### Limits

Enabling the [LimitsEnabled](TorsionSpringConstraint.md)
property exposes the [MaxAngle](TorsionSpringConstraint.md) value
to restrict the spring's range within a cone; it also exposes the
[Restitution](TorsionSpringConstraint.md) value which defines
the elasticity of the attachments when they reach their limit.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

## Properties

### TorsionSpringConstraint.Coils

The number of coils visualized for the constraint.


This property indicates the number of spring coils for visualization.
Default value is 8.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.CurrentAngle

The current angle, in degrees, of the limiting cone.


The current angle, in degrees, of the torsion spring's limiting cone. The
limiting cone is formed at the position of the constraint's
[Attachment0](Constraint.md) around its secondary axis with
an angle equal to [MaxAngle](TorsionSpringConstraint.md).


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Derived

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.Damping

Damping constant for the [TorsionSpringConstraint](TorsionSpringConstraint.md). Multiplied to
the velocity of the constraint's [Attachments](Attachment.md) to reduce
the spring force applied.


Damping constant for the [TorsionSpringConstraint](TorsionSpringConstraint.md). Multiplied to
the velocity of the constraint's [Attachments](Attachment.md) to reduce
the spring force applied.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.LimitEnabled

**Type:** boolean

**Tags:** ["Hidden", "Deprecated"]

**Deprecation Message:** This property is deprecated. Use
`Class.TorsionSpringConstraint.LimitsEnabled|LimitsEnabled` instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.LimitsEnabled

Limits the relative angular motion of the secondary axes of attachments
through a cone constraint.


This property, when enabled, limits the relative angular motion of the
secondary axes of attachments through a cone constraint. The default value
is false.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.MaxAngle

The maximum angle of the constraint's limiting cone.


This property determines the maximum angle (in degrees) of the torsion
spring's limiting cone. The limiting cone is formed at the position of the
constraint's [Attachment0](Constraint.md) around its
secondary axis with an angle equal to
[MaxAngle](TorsionSpringConstraint.md). Default value is 45
degrees.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.MaxTorque

The maximum allowable torque provided by the torsion spring.


This property determines the maximum torque supported by the torsion
spring. Defaults to 1000.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.Radius

The visualization radius of the spring.


This property indicates the visualization radius of the spring, in studs.
Default value is 0.4.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.Restitution

The restitution coefficient of the cone constraint.


This property defines how elastic [Attachments](Attachment.md) connected
by a [TorsionSpringConstraint](TorsionSpringConstraint.md) are when they reach the end of the
range specified by [MaxAngle](TorsionSpringConstraint.md), when
[LimitEnabled](TorsionSpringConstraint.md) is true. The
value defaults to 0 and can be any floating number within the range of 0
and 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### TorsionSpringConstraint.Stiffness

The torsional stiffness of the spring.


In the absence of damping, this property is proportional to the opposing
torque of the spring. For instance, higher stiffness results in a larger
opposing torque, and smaller stiffness results in a smaller opposing
torque. The larger the torque value, the faster the axes are pushed
together when the relative angle is positive (or away from each other if
the relative angle is negative). The value defaults to 100.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Spring

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#torsionspringconstraint) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
