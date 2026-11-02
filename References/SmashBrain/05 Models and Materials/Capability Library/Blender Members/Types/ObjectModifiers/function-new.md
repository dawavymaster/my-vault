---
title: "bpy.types.ObjectModifiers.new (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "ObjectModifiers:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "8ecd36fcc8f141f6a6a86d1dcb6a0aceb391dbd03722417d32c5d88568f56d47"
source_json_path: "types.ObjectModifiers.own_functions[0]"
---

# bpy.types.ObjectModifiers.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ObjectModifiers.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a new modifier

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> New name for the modifier

- `identifier`: `"name"`
- `name`: `""`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"Name"`

### 2. type — input

> Modifier type to add

- `identifier`: `"type"`
- `name`: `""`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"SUBSURF"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| GREASE\_PENCIL\_VERTEX\_WEIGHT\_PROXIMITY | Vertex Weight Proximity | Generate vertex weights based on distance to object | 76 |
| DATA\_TRANSFER | Data Transfer | Transfer several types of data (vertex groups, UV maps, vertex colors, custom normals) from one mesh to another | 49 |
| MESH\_CACHE | Mesh Cache | Deform the mesh using an external frame-by-frame vertex transform cache | 46 |
| MESH\_SEQUENCE\_CACHE | Mesh Sequence Cache | Deform the mesh or curve using an external mesh cache in Alembic format | 52 |
| NORMAL\_EDIT | Normal Edit | Modify the direction of the surface normals | 50 |
| WEIGHTED\_NORMAL | Weighted Normal | Modify the direction of the surface normals using a weighting method | 54 |
| UV\_PROJECT | UV Project | Project the UV map coordinates from the negative Z axis of another object | 15 |
| UV\_WARP | UV Warp | Transform the UV map using the difference between two objects | 45 |
| VERTEX\_WEIGHT\_EDIT | Vertex Weight Edit | Modify of the weights of a vertex group | 36 |
| VERTEX\_WEIGHT\_MIX | Vertex Weight Mix | Mix the weights of two vertex groups | 37 |
| VERTEX\_WEIGHT\_PROXIMITY | Vertex Weight Proximity | Set the vertex group weights based on the distance to another target object | 38 |
| GREASE\_PENCIL\_COLOR | Hue/Saturation | Change hue/saturation/value of the strokes | 63 |
| GREASE\_PENCIL\_TINT | Tint | Tint the color of the strokes | 64 |
| GREASE\_PENCIL\_OPACITY | Opacity | Change the opacity of the strokes | 61 |
| GREASE\_PENCIL\_VERTEX\_WEIGHT\_ANGLE | Vertex Weight Angle | Generate vertex weights based on stroke angle | 74 |
| GREASE\_PENCIL\_TIME | Time Offset | Offset keyframes | 80 |
| GREASE\_PENCIL\_TEXTURE | Texture Mapping | Change stroke UV texture values | 86 |
| ARRAY | Array | Create copies of the shape with offsets | 12 |
| BEVEL | Bevel | Generate sloped corners by adding geometry to the mesh's edges or vertices | 24 |
| BOOLEAN | Boolean | Use another shape to cut, combine or perform a difference operation | 11 |
| BUILD | Build | Cause the faces of the mesh object to appear or disappear one after the other over time | 4 |
| DECIMATE | Decimate | Reduce the geometry density | 6 |
| EDGE\_SPLIT | Edge Split | Split away joined faces at the edges | 13 |
| NODES | Geometry Nodes |  | 57 |
| MASK | Mask | Dynamically hide vertices based on a vertex group or armature | 27 |
| MIRROR | Mirror | Mirror along the local X, Y and/or Z axes, over the object origin | 5 |
| MESH\_TO\_VOLUME | Mesh to Volume |  | 58 |
| MULTIRES | Multiresolution | Subdivide the mesh in a way that allows editing the higher subdivision levels | 29 |
| REMESH | Remesh | Generate new mesh topology based on the current shape | 41 |
| SCREW | Screw | Lathe around an axis, treating the input mesh as a profile | 34 |
| SKIN | Skin | Create a solid shape from vertices and edges, using the vertex radius to define the thickness | 42 |
| SOLIDIFY | Solidify | Make the surface thick | 33 |
| SUBSURF | Subdivision Surface | Split the faces into smaller parts, giving it a smoother appearance | 1 |
| TRIANGULATE | Triangulate | Convert all polygons to triangles | 44 |
| VOLUME\_TO\_MESH | Volume to Mesh |  | 60 |
| WELD | Weld | Find groups of vertices closer than dist and merge them together | 55 |
| WIREFRAME | Wireframe | Convert faces into thickened edges | 48 |
| GREASE\_PENCIL\_ARRAY | Array | Duplicate strokes into an array | 75 |
| GREASE\_PENCIL\_BUILD | Build | Grease Pencil build modifier | 84 |
| GREASE\_PENCIL\_LENGTH | Length | Grease Pencil length modifier | 73 |
| LINEART | Line Art | Generate Line Art from scene geometries | 78 |
| GREASE\_PENCIL\_MIRROR | Mirror | Duplicate strokes like a mirror | 68 |
| GREASE\_PENCIL\_MULTIPLY | Multiple Strokes | Generate multiple strokes around original strokes | 72 |
| GREASE\_PENCIL\_SIMPLIFY | Simplify | Simplify stroke reducing number of points | 85 |
| GREASE\_PENCIL\_SUBDIV | Subdivide | Grease Pencil subdivide modifier | 62 |
| GREASE\_PENCIL\_ENVELOPE | Envelope | Create an envelope shape | 81 |
| GREASE\_PENCIL\_OUTLINE | Outline | Convert stroke to outline | 82 |
| ARMATURE | Armature | Deform the shape using an armature object | 8 |
| CAST | Cast | Shift the shape towards a predefined primitive | 17 |
| CURVE | Curve | Bend the mesh using a curve object | 3 |
| DISPLACE | Displace | Offset vertices based on a texture | 14 |
| HOOK | Hook | Deform specific points using another object | 9 |
| LAPLACIANDEFORM | Laplacian Deform | Deform based a series of anchor points | 47 |
| LATTICE | Lattice | Deform using the shape of a lattice object | 2 |
| MESH\_DEFORM | Mesh Deform | Deform using a different mesh, which acts as a deformation cage | 18 |
| SHRINKWRAP | Shrinkwrap | Project the shape onto another object | 25 |
| SIMPLE\_DEFORM | Simple Deform | Deform the shape by twisting, bending, tapering or stretching | 28 |
| SMOOTH | Smooth | Smooth the mesh by flattening the angles between adjacent faces | 16 |
| CORRECTIVE\_SMOOTH | Smooth Corrective | Smooth the mesh while still preserving the volume | 51 |
| LAPLACIANSMOOTH | Smooth Laplacian | Reduce the noise on a mesh surface with minimal changes to its shape | 43 |
| SURFACE\_DEFORM | Surface Deform | Transfer motion from another mesh | 53 |
| WARP | Warp | Warp parts of a mesh to a new location in a very flexible way thanks to 2 specified objects | 35 |
| WAVE | Wave | Adds a ripple-like motion to an object's geometry | 7 |
| VOLUME\_DISPLACE | Volume Displace | Deform volume based on noise or other vector fields | 59 |
| GREASE\_PENCIL\_HOOK | Hook | Deform stroke points using objects | 77 |
| GREASE\_PENCIL\_NOISE | Noise | Generate noise wobble in Grease Pencil strokes | 67 |
| GREASE\_PENCIL\_OFFSET | Offset | Change stroke location, rotation, or scale | 66 |
| GREASE\_PENCIL\_SMOOTH | Smooth | Smooth Grease Pencil strokes | 65 |
| GREASE\_PENCIL\_THICKNESS | Thickness | Change stroke thickness | 69 |
| GREASE\_PENCIL\_LATTICE | Lattice | Deform strokes using a lattice object | 70 |
| GREASE\_PENCIL\_DASH | Dot Dash | Generate dot-dash styled strokes | 71 |
| GREASE\_PENCIL\_ARMATURE | Armature | Deform stroke points using armature object | 79 |
| GREASE\_PENCIL\_SHRINKWRAP | Shrinkwrap | Project the shape onto another object | 83 |
| CLOTH | Cloth | Physic simulation for cloth | 22 |
| COLLISION | Collision | For colliders participating in physics simulation, control which level in the modifier stack is used as the collision surface | 23 |
| DYNAMIC\_PAINT | Dynamic Paint | Turn objects into paint canvases and brushes, creating color attributes, image sequences, or displacement | 40 |
| EXPLODE | Explode | Break apart the mesh faces and let them follow particles | 21 |
| FLUID | Fluid | Physics simulation for fluids, like water, oil and smoke | 56 |
| OCEAN | Ocean | Generate a moving ocean surface | 39 |
| PARTICLE\_INSTANCE | Particle Instance | Duplicate mesh at the location of particles | 20 |
| PARTICLE\_SYSTEM | Particle System | Spawn particles from the shape | 19 |
| SOFT\_BODY | Soft Body | Simulate soft deformable objects | 10 |
| SURFACE | Surface |  | 30 |

### 3. modifier — output

> Newly created modifier

- `identifier`: `"modifier"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Modifier"`
- `srna`: `null`

## Recorded type relationships

- [modifier.fixed\_type → Modifier](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Modifier.md) · [documented own members](../Modifier/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `8ecd36fcc8f141f6a6a86d1dcb6a0aceb391dbd03722417d32c5d88568f56d47`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_object.cc:2466](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object.cc#L2466) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_object.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
