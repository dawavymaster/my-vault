---
title: PartOperation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PartOperation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PartOperation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class that all parts based on solid modeling inherit from.


An abstract class that all parts based on
[solid modeling](../../../parts/solid-modeling.md) inherit from.


**Inherits:** [TriangleMeshPart](TriangleMeshPart.md)

**Descendants:** [IntersectOperation](IntersectOperation.md), [NegateOperation](NegateOperation.md), [UnionOperation](UnionOperation.md)

**Memory Category:** Instances

## Properties

### PartOperation.RenderFidelity

The level of detail used to render the solid modeled part.


This property determines the level of detail that the solid modeled part
will be shown in. It can be set to the possible values of the
[RenderFidelity](../enums/RenderFidelity.md) enum except for
[Performance](../enums/RenderFidelity.md).

The default value is [Automatic](../enums/RenderFidelity.md), meaning
the part's detail is based on its distance from the camera as outlined in
the following table.

<table>
    <thead>
        <tr>
            <th>Distance From Camera</th>
            <th>Render Fidelity</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Less than 250 studs</td>
            <td>Highest</td>
        </tr>
        <tr>
            <td>250-500 studs</td>
            <td>Medium</td>
        </tr>
        <tr>
            <td>500 or more studs</td>
            <td>Lowest</td>
        </tr>
    </tbody>
</table>


**Type:** RenderFidelity

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "CSG"]

### PartOperation.SmoothingAngle

An angle in degrees which affects the smooth shading of a solid modeled
part.


This property represents an angle in degrees for a threshold value between
face normals on a [solid modeled](../../../parts/solid-modeling.md) part.
If the normal difference is less than the value, normals will be adjusted
to smooth the difference. While a value between 30 and 70 degrees usually
produces a good result, values between 90 and 180 are not recommended as
they may cause a "shadowing" effect on unions with sharp edges.

Note that smoothing does not affect the normals between different
materials or different colors.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "CSG"]

### PartOperation.TriangleCount

The number of polygons in this solid model.


The number of polygons in this solid model.


**Type:** int

**Security:** {"read": "None", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "CSG"]

### PartOperation.UsePartColor

Sets whether the [PartOperation](PartOperation.md) can be recolored using inherited
color properties.


Sets whether the [PartOperation](PartOperation.md) can be recolored using the
[BasePart.Color](BasePart.md) or [BasePart.BrickColor](BasePart.md) properties. When
true, the entire union will be colored as per [Color](BasePart.md)
or [BrickColor](BasePart.md). When false, the parts in the
union will maintain their original colors from before the onion operation
was performed.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "CSG"]

## Methods

### PartOperation:SubstituteGeometry

Substitutes the geometry of this [PartOperation](PartOperation.md) with the geometry
of another [PartOperation](PartOperation.md).


Substitutes the geometry of this [PartOperation](PartOperation.md) with the geometry
of another [PartOperation](PartOperation.md). This makes it easier to utilize the
geometry of a solid modeling operation like
[UnionAsync()](GeometryService.md),
[SubtractAsync()](GeometryService.md), or
[IntersectAsync()](GeometryService.md) but maintain
properties, attributes, tags, and children of the main part such as
[Attachments](Attachment.md), [Constraints](Constraint.md),
[ParticleEmitters](ParticleEmitter.md), light objects, decals, and more.
This approach also circumvents the potential "flicker" of completely
replacing the original [PartOperation](PartOperation.md) with another.

Note that if you're calling this method on a [PartOperation](PartOperation.md) with
child [Attachments](Attachment.md) or [Constraints](Constraint.md),
you should calculate the affected instances with
[CalculateConstraintsToPreserve()](GeometryService.md),
then drop those whose recommended parent is `nil`.


**Code Samples:** ["PartOperation-SubstituteGeometry"]

**Parameters**

- source (`Instance`): The [PartOperation](PartOperation.md) whose geometry will substitute the geometry
of this [PartOperation](PartOperation.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "CSG"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#partoperation) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
