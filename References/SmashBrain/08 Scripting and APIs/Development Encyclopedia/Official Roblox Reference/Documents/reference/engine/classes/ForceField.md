---
title: ForceField — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ForceField.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ForceField.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ForceField

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ForceField.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Protects a [Humanoid](Humanoid.md) from taking damage dealt through the
[Humanoid:TakeDamage()](Humanoid.md) method and protects [BaseParts](BasePart.md)
from having their joints broken due to an [Explosion](Explosion.md).


A **ForceField** protects a [Humanoid](Humanoid.md) from taking damage dealt through
the [Humanoid:TakeDamage()](Humanoid.md) method and protects
[BaseParts](BasePart.md) from having their joints broken due to an
[Explosion](Explosion.md). A new **ForceField** is created when a character spawns on
a [SpawnLocation](SpawnLocation.md) and the [SpawnLocation.Duration](SpawnLocation.md) property is
greater than zero.

#### Damage and Joints

A **ForceField** influences the instance it's parented to. When parented to a
[Model](Model.md), it protects all of the [BaseParts](BasePart.md) descending
from that model. If parented to a [BasePart](BasePart.md), the part's joints will
only be protected if both the part and the part it's connected to also contain
a **ForceField**.

**ForceField** only protects [Humanoids](Humanoid.md) from damage dealt by
the [Humanoid:TakeDamage()](Humanoid.md) method. Humanoids can still be damaged by
setting [Humanoid.Health](Humanoid.md) directly. For this reason, it's advised that
you use [Humanoid:TakeDamage()](Humanoid.md) to assign damage while accounting for
force field protection.

#### Visualization

When [ForceField.Visible](ForceField.md) is set to true, a particle effect is created.
A number of rules determine where this effect will be emitted from:

- When parented to a [Model](Model.md), if the model includes a [Humanoid](Humanoid.md)
  named **Humanoid** with [Humanoid.RigType](Humanoid.md) set to R15, the effect will
  be emitted from the part named **UpperTorso**. Otherwise, the effect will be
  emitted from the part named **Torso**.
- When parented to a [BasePart](BasePart.md) the effect will be emitted from the
  part's [BasePart.Position](BasePart.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["ForceField-Instantiation"]

## Properties

### ForceField.Visible

Determines whether or not the [ForceField](ForceField.md) particle effect is
visible.


Determines whether or not the [ForceField](ForceField.md) particle effect is
visible. Setting this to `false` lets you replace the default particle
effect with a custom effect as demonstrated in the following code sample.


**Code Samples:** ["Custom-ForceField"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#forcefield) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
