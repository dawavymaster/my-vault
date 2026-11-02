---
title: Motor6D — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Motor6D.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor6D.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Motor6D

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor6D.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Creates an animatable joint between two [BaseParts](BasePart.md). Superseded
by [AnimationConstraint](AnimationConstraint.md) for avatar/character rigs. Motor6D is no longer
used by default for player characters when
[AvatarJointUpgrade](StarterPlayer.md) is enabled.


#### Description

**Motor6D** joins two [BaseParts](BasePart.md)
([Part0](JointInstance.md) and [Part1](https://create.roblox.com/docs/reference/engine/classes/JointInstance.md%29)
together in an animatable way. The [Transform](Motor6D.md)
property determines the offset between these parts. This can be set manually
using [RunService.PreSimulation](RunService.md) or through an [Animator](Animator.md).

Models whose parts are joined by [Motor6D](Motor6D.md) are usually referred to as
**rigs**, typically for [Humanoids](Humanoid.md). Motor6D remains
appropriate for non-avatar mechanical rigs (doors, turrets, vehicles) where
physical simulation is not needed.

#### Transitioning to AnimationConstraint for Avatar rigs

As of the
[Avatar Joint Upgrade](https://devforum.roblox.com/t/avatar-joint-upgrade-for-physically-simulated-character-movement-is-now-live/4298561),
R15 player characters spawn with
[AnimationConstraints](AnimationConstraint.md) instead of Motor6Ds when
[AvatarJointUpgrade](StarterPlayer.md) is enabled (the
default for new experiences). Code that assumes character joints are Motor6Ds
— such as `character:FindFirstChildOfClass("Motor6D")` or
`joint:IsA("Motor6D")` — will not find joints on upgraded characters. Use
[AnimationConstraint](AnimationConstraint.md) for new avatar rig code. See the migration notes
on the [AnimationConstraint](AnimationConstraint.md) page.


**Inherits:** [Motor](Motor.md)

**Memory Category:** BaseParts

## Properties

### Motor6D.ChildName

Read-only name of the joint's child part, mirroring the
[Name](Instance.md) of [Part1](JointInstance.md).


A read-only string that reflects the [Name](Instance.md) of the
part assigned to [Part1](JointInstance.md) (the joint's child).
The value is derived from `Part1`, so writing to it has no effect. When
[Part1](JointInstance.md) is not set, this property is an empty
string.

The animation system uses this name to match the joint against the
corresponding pose channel in an animation, so a rig's part names must
line up with the names authored in its animations.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animatable

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

### Motor6D.ParentName

Read-only name of the joint's parent part, mirroring the
[Name](Instance.md) of [Part0](JointInstance.md).


A read-only string that reflects the [Name](Instance.md) of the
part assigned to [Part0](JointInstance.md) (the joint's parent).
The value is derived from `Part0`, so writing to it has no effect. When
[Part0](JointInstance.md) is not set, this property is an empty
string.

The animation system uses this name to match the joint against the
corresponding pose channel in an animation, so a rig's part names must
line up with the names authored in its animations.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animatable

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

### Motor6D.Transform

Describes the current animation offset of the [Motor6D](Motor6D.md) joint.


The internal [CFrame](../datatypes/CFrame.md) that is manipulated when a [Motor6D](Motor6D.md)
is being animated. It is recommended to use this property for custom
animations rather than [JointInstance.C0](JointInstance.md) and
[JointInstance.C1](JointInstance.md).

##### Timing

[Motor6D](Motor6D.md) transforms are not applied immediately, unlike updating
[C0](JointInstance.md) and [C1](JointInstance.md), but rather as
a batch in a parallel job after [RunService.PreSimulation](RunService.md),
immediately before physics steps. The deferred batch update is much more
efficient than many immediate updates.

If the [Motor6D](Motor6D.md) is part of an animated model with an
[Animator](Animator.md), then [Motor6D.Transform](Motor6D.md) will usually be
overwritten every frame by the [Animator](Animator.md) after
[RunService.PreAnimation](RunService.md) and before
[RunService.PreSimulation](RunService.md).


**Type:** CFrame

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#motor6d) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
