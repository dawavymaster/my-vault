---
title: "Collisions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/properties/collisions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/properties/collisions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/properties/collisions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Collisions

Section anchor. ^rst-aab0dce65a65b8d8

**UI reference**
:Panel:     **Physics → Rigid Body → Collisions**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_rigid-body_properties_collisions_panel.png).
Rigid Body Collisions panel.

Reference anchor: `bpy.types.RigidBodyObject.collision_shape`. ^rst-e75f2ff318366c97

**Shape**
Determines the collision shape of the object;
these can be broken into two categories: primitive shapes and mesh based shapes.

Primitive shapes (*Box*, *Sphere*, *Capsule*, *Cylinder*, and *Cone*)
are best in terms of memory and performance but do not
necessarily reflect the actual shape of the object.
The size of the shape is calculated based on the object's bounding box.
The center of gravity is always in the geometric center of the shape.
Primitive shapes can be shown in the 3D Viewport by enabling
[Extras Overlay](../../../editors/3dview/display/overlays.md#^rst-50f94059fb805db8).

Mesh based shapes (*Convex Hull* and *Mesh*) are calculated based on the geometry of the object
so they are a better representation of the object.
The center of gravity for these shapes is the object origin.

**:Box:**
Box-like shapes (e.g. cubes), including planes (e.g. ground planes).
The size per axis is calculated from the bounding box.
**:Sphere:**
Sphere-like shapes. The radius is the largest axis of the bounding box.
**:Capsule:**
This points up the Z axis.
**:Cylinder:**
This points up the Z axis.
The height is taken from the Z axis, while the radius is the larger of the X or Y axes.
**:Cone:**
This points up the Z axis.
The height is taken from the Z axis, while the radius is the larger of the X or Y axes.
**:Convex Hull:**
A mesh-like surface encompassing (e.g. shrink-wrapped over) all vertices (best results with fewer vertices).
A convex approximation of the object, which has good performance and stability.
**:Mesh:**
[Mesh](../../../glossary/index.md#^rst-b9903d1e2147ce02) consisting of triangles only, allowing for more detailed interactions than convex hulls.
Allows simulating concave objects, but is rather slow and unstable.
**:Compound Parent:**
Takes the collision shapes from the object's [children](../../../scene_layout/object/editing/parent.md)
and combines them. This makes it possible to create concave shapes from primitive shapes.
This usually results in a faster simulation than the *Mesh* collision shape
while also being generally more stable.

Reference anchor: `bpy.types.RigidBodyObject.mesh_source`. ^rst-1f74b105226ffdf8

**Source**
Source of the mesh used to create the collision shape.

**:Base:**
The base mesh of the object.
**:Deform:**
Includes any deformations added to the mesh (shape keys, deform modifiers).
**:Final:**
Includes all deformations and modifiers.

Reference anchor: `bpy.types.RigidBodyObject.use_deform`. ^rst-04c2c5896a2ded37

**Deforming**
Mesh shapes can deform during simulation.

## Surface Response

Section anchor. ^rst-d60e62bcf426ef38

Reference anchor: `bpy.types.RigidBodyObject.friction`. ^rst-009e063f8df45d54

**Friction**
Resistance of object to movement. Specifies how much velocity is lost when objects collide with each other.

Reference anchor: `bpy.types.RigidBodyObject.restitution`. ^rst-55390768812bf79a

**Bounciness**
Tendency of object to bounce after colliding with another (0 to 1) (rigid to perfectly elastic).
Specifies how much objects can bounce after collisions.

## Sensitivity

Section anchor. ^rst-70ee01bd2e9ff207

The collision margin is used to improve the performance and stability of rigid bodies.
Depending on the shape, it behaves differently: some shapes embed it,
while others have a visible gap around them.

The margin is *embedded* for these shapes:

- Sphere
- Box
- Capsule
- Cylinder
- Convex Hull: Only allows for uniform scale when embedded.

The margin is *not embedded* for these shapes:

- Cone
- Active Triangle Mesh
- Passive Triangle Mesh: Can be set to 0 most of the time.

Reference anchor: `bpy.types.RigidBodyObject.collision_margin`. ^rst-bf4263a401b7b067

**Margin**
Threshold of distance near the surface where collisions are still considered (best results when nonzero).

Reference anchor: `bpy.types.RigidBodyObject.collision_collections`. ^rst-55204528bb7b051a

## Collections

Section anchor. ^rst-3848486a5dc4fc41

Allows rigid body collisions allocate on different groups (maximum 20).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/properties/collisions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/properties/collisions.html)
