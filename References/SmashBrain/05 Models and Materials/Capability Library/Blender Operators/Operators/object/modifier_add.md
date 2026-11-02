---
title: "bpy.ops.object.modifier_add"
date: 2026-10-17
tags: [blender-operators, official-reference, imported-metadata]
evidence: imported-unreviewed
implementation: false
tested_operator_call: false
tested_poll: false
blender_version: "4.4.3"
build_hash: "802179c51ccc"
license: "GPL-3.0-or-later; upstream notices retained"
---

# bpy.ops.object.modifier_add

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add a procedural operation/effect to the active object

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_modifier_add` |
| Display name | Add Modifier |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SUBSURF" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `GREASE_PENCIL_VERTEX_WEIGHT_PROXIMITY` | Vertex Weight Proximity | 76 | Generate vertex weights based on distance to object |
| `DATA_TRANSFER` | Data Transfer | 49 | Transfer several types of data (vertex groups, UV maps, vertex colors, custom normals) from one mesh to another |
| `MESH_CACHE` | Mesh Cache | 46 | Deform the mesh using an external frame-by-frame vertex transform cache |
| `MESH_SEQUENCE_CACHE` | Mesh Sequence Cache | 52 | Deform the mesh or curve using an external mesh cache in Alembic format |
| `NORMAL_EDIT` | Normal Edit | 50 | Modify the direction of the surface normals |
| `WEIGHTED_NORMAL` | Weighted Normal | 54 | Modify the direction of the surface normals using a weighting method |
| `UV_PROJECT` | UV Project | 15 | Project the UV map coordinates from the negative Z axis of another object |
| `UV_WARP` | UV Warp | 45 | Transform the UV map using the difference between two objects |
| `VERTEX_WEIGHT_EDIT` | Vertex Weight Edit | 36 | Modify of the weights of a vertex group |
| `VERTEX_WEIGHT_MIX` | Vertex Weight Mix | 37 | Mix the weights of two vertex groups |
| `VERTEX_WEIGHT_PROXIMITY` | Vertex Weight Proximity | 38 | Set the vertex group weights based on the distance to another target object |
| `GREASE_PENCIL_COLOR` | Hue/Saturation | 63 | Change hue/saturation/value of the strokes |
| `GREASE_PENCIL_TINT` | Tint | 64 | Tint the color of the strokes |
| `GREASE_PENCIL_OPACITY` | Opacity | 61 | Change the opacity of the strokes |
| `GREASE_PENCIL_VERTEX_WEIGHT_ANGLE` | Vertex Weight Angle | 74 | Generate vertex weights based on stroke angle |
| `GREASE_PENCIL_TIME` | Time Offset | 80 | Offset keyframes |
| `GREASE_PENCIL_TEXTURE` | Texture Mapping | 86 | Change stroke UV texture values |
| `ARRAY` | Array | 12 | Create copies of the shape with offsets |
| `BEVEL` | Bevel | 24 | Generate sloped corners by adding geometry to the mesh's edges or vertices |
| `BOOLEAN` | Boolean | 11 | Use another shape to cut, combine or perform a difference operation |
| `BUILD` | Build | 4 | Cause the faces of the mesh object to appear or disappear one after the other over time |
| `DECIMATE` | Decimate | 6 | Reduce the geometry density |
| `EDGE_SPLIT` | Edge Split | 13 | Split away joined faces at the edges |
| `NODES` | Geometry Nodes | 57 |  |
| `MASK` | Mask | 27 | Dynamically hide vertices based on a vertex group or armature |
| `MIRROR` | Mirror | 5 | Mirror along the local X, Y and/or Z axes, over the object origin |
| `MESH_TO_VOLUME` | Mesh to Volume | 58 |  |
| `MULTIRES` | Multiresolution | 29 | Subdivide the mesh in a way that allows editing the higher subdivision levels |
| `REMESH` | Remesh | 41 | Generate new mesh topology based on the current shape |
| `SCREW` | Screw | 34 | Lathe around an axis, treating the input mesh as a profile |
| `SKIN` | Skin | 42 | Create a solid shape from vertices and edges, using the vertex radius to define the thickness |
| `SOLIDIFY` | Solidify | 33 | Make the surface thick |
| `SUBSURF` | Subdivision Surface | 1 | Split the faces into smaller parts, giving it a smoother appearance |
| `TRIANGULATE` | Triangulate | 44 | Convert all polygons to triangles |
| `VOLUME_TO_MESH` | Volume to Mesh | 60 |  |
| `WELD` | Weld | 55 | Find groups of vertices closer than dist and merge them together |
| `WIREFRAME` | Wireframe | 48 | Convert faces into thickened edges |
| `GREASE_PENCIL_ARRAY` | Array | 75 | Duplicate strokes into an array |
| `GREASE_PENCIL_BUILD` | Build | 84 | Grease Pencil build modifier |
| `GREASE_PENCIL_LENGTH` | Length | 73 | Grease Pencil length modifier |
| `LINEART` | Line Art | 78 | Generate Line Art from scene geometries |
| `GREASE_PENCIL_MIRROR` | Mirror | 68 | Duplicate strokes like a mirror |
| `GREASE_PENCIL_MULTIPLY` | Multiple Strokes | 72 | Generate multiple strokes around original strokes |
| `GREASE_PENCIL_SIMPLIFY` | Simplify | 85 | Simplify stroke reducing number of points |
| `GREASE_PENCIL_SUBDIV` | Subdivide | 62 | Grease Pencil subdivide modifier |
| `GREASE_PENCIL_ENVELOPE` | Envelope | 81 | Create an envelope shape |
| `GREASE_PENCIL_OUTLINE` | Outline | 82 | Convert stroke to outline |
| `ARMATURE` | Armature | 8 | Deform the shape using an armature object |
| `CAST` | Cast | 17 | Shift the shape towards a predefined primitive |
| `CURVE` | Curve | 3 | Bend the mesh using a curve object |
| `DISPLACE` | Displace | 14 | Offset vertices based on a texture |
| `HOOK` | Hook | 9 | Deform specific points using another object |
| `LAPLACIANDEFORM` | Laplacian Deform | 47 | Deform based a series of anchor points |
| `LATTICE` | Lattice | 2 | Deform using the shape of a lattice object |
| `MESH_DEFORM` | Mesh Deform | 18 | Deform using a different mesh, which acts as a deformation cage |
| `SHRINKWRAP` | Shrinkwrap | 25 | Project the shape onto another object |
| `SIMPLE_DEFORM` | Simple Deform | 28 | Deform the shape by twisting, bending, tapering or stretching |
| `SMOOTH` | Smooth | 16 | Smooth the mesh by flattening the angles between adjacent faces |
| `CORRECTIVE_SMOOTH` | Smooth Corrective | 51 | Smooth the mesh while still preserving the volume |
| `LAPLACIANSMOOTH` | Smooth Laplacian | 43 | Reduce the noise on a mesh surface with minimal changes to its shape |
| `SURFACE_DEFORM` | Surface Deform | 53 | Transfer motion from another mesh |
| `WARP` | Warp | 35 | Warp parts of a mesh to a new location in a very flexible way thanks to 2 specified objects |
| `WAVE` | Wave | 7 | Adds a ripple-like motion to an object's geometry |
| `VOLUME_DISPLACE` | Volume Displace | 59 | Deform volume based on noise or other vector fields |
| `GREASE_PENCIL_HOOK` | Hook | 77 | Deform stroke points using objects |
| `GREASE_PENCIL_NOISE` | Noise | 67 | Generate noise wobble in Grease Pencil strokes |
| `GREASE_PENCIL_OFFSET` | Offset | 66 | Change stroke location, rotation, or scale |
| `GREASE_PENCIL_SMOOTH` | Smooth | 65 | Smooth Grease Pencil strokes |
| `GREASE_PENCIL_THICKNESS` | Thickness | 69 | Change stroke thickness |
| `GREASE_PENCIL_LATTICE` | Lattice | 70 | Deform strokes using a lattice object |
| `GREASE_PENCIL_DASH` | Dot Dash | 71 | Generate dot-dash styled strokes |
| `GREASE_PENCIL_ARMATURE` | Armature | 79 | Deform stroke points using armature object |
| `GREASE_PENCIL_SHRINKWRAP` | Shrinkwrap | 83 | Project the shape onto another object |
| `CLOTH` | Cloth | 22 | Physic simulation for cloth |
| `COLLISION` | Collision | 23 | For colliders participating in physics simulation, control which level in the modifier stack is used as the collision surface |
| `DYNAMIC_PAINT` | Dynamic Paint | 40 | Turn objects into paint canvases and brushes, creating color attributes, image sequences, or displacement |
| `EXPLODE` | Explode | 21 | Break apart the mesh faces and let them follow particles |
| `FLUID` | Fluid | 56 | Physics simulation for fluids, like water, oil and smoke |
| `OCEAN` | Ocean | 39 | Generate a moving ocean surface |
| `PARTICLE_INSTANCE` | Particle Instance | 20 | Duplicate mesh at the location of particles |
| `PARTICLE_SYSTEM` | Particle System | 19 | Spawn particles from the shape |
| `SOFT_BODY` | Soft Body | 10 | Simulate soft deformable objects |
| `SURFACE` | Surface | 30 |  |

### `use_selected_objects` — BOOLEAN

Affect all selected objects instead of just the active object

| Metadata | Value |
| --- | --- |
| `name` | "Selected Objects" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | false |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
  "is_skip_save": true,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.modifier_add). Individual endpoint not verified.
