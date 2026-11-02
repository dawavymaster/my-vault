---
title: "Geometry Attribute Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/relationship/geometry_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/geometry_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/geometry_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Geometry Attribute Constraint
Reference anchor: `bpy.types.GeometryAttributeConstraint`. ^rst-7ceb022c69afbc7c

# Geometry Attribute Constraint

Section anchor. ^rst-f3da2c3072015e10

The *Geometry Attribute* constraint transforms an object or bone according to a target object's
sampled geometry attribute data. This allows motion and deformation to be driven directly by
procedural geometry outputs, such as positions or orientations from Geometry Nodes.

## Options

Section anchor. ^rst-55abe5d995302860

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_geometry-attribute_panel.png).
Geometry Attribute constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The target object to retrieve geometry from.
The supported geometry types are Mesh, Curve, Point Cloud, and Instance.

**Offset with Target Transform**
Apply the target object's world transform on top of the attribute's transform.

**Attribute Name**
Name of the sampled attribute.
The default attribute name is position.

**Data Type**
Data type of the sampled attribute.
The type will determine which components will be used for transforming the constraint object.

**:Vector:**
Vector data type, affects the location.
**:Quaternion:**
Quaternion data type, affects the rotation.
**:4x4 Matrix:**
4x4 Matrix data type, affects the entire transform.
Location, Rotation, and Scale components can be toggled separately, but will remove matrix shearing.

**Domain**
Domain of the sampled attribute.

**:Point:**
Point domain from a Mesh, Curve, or Point Cloud.
**:Edge:**
Edge domain from a Mesh.
**:Face:**
Face domain from a Mesh.
**:Face Corner:**
Face Corner domain from a Mesh.
**:Spline:**
Spline domain from a Curve.
**:Instance:**
Instance domain from an Instance.

**Sample Index**
Index of the geometry element to sample the attribute.
Index values are clamped to what is present on the target geometry.

**Mix Mode**
Specify how the copied and existing transformations are combined.

**:Replace:**
Replace the original transformation with the transform from the attribute.
**:Before Original (Full):**
Apply copied transformation before original, using simple matrix multiplication as if
the constraint target is a parent in Full Inherit Scale mode.
Will create shear when combining rotation and non-uniform scale.
**:Before Original (Split Channels):**
Apply copied transformation before original, handling location, rotation and scale
separately, similar to a sequence of three Copy constraints.
**:After Original Full:**
Apply copied transformation after original, using simple matrix multiplication as if
the constraint target is a child in Full Inherit Scale mode.
Will create shear when combining rotation and non-uniform scale.
**:After Original (Split Channels):**
Apply copied transformation after original, handling location, rotation and scale
separately, similar to a sequence of three Copy constraints.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/geometry_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/relationship/geometry_attribute.html)
