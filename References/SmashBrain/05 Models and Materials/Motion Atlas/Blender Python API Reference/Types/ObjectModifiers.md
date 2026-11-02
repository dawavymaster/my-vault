---
title: "bpy.types.ObjectModifiers"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ObjectModifiers.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ObjectModifiers

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ObjectModifiers](https://docs.blender.org/api/4.4/bpy.types.ObjectModifiers.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ObjectModifiers`
- Python name exposed in `bpy.types`: `ObjectModifiers`
- RNA display name: Object Modifiers

Collection of object modifiers

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_object.cc:2466](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object.cc#L2466) · [preserved source](../Sources/source/blender/makesrna/intern/rna_object.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property active

The active modifier in the list

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Modifier](Modifier.md)

## Functions defined at this RNA level


### function new

Add a new modifier

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter name

New name for the modifier

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"Name"`

#### parameter type

Modifier type to add

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"SUBSURF"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `GREASE_PENCIL_VERTEX_WEIGHT_PROXIMITY` | Vertex Weight Proximity | Generate vertex weights based on distance to object | 76 |
| `DATA_TRANSFER` | Data Transfer | Transfer several types of data (vertex groups, UV maps, vertex colors, custom normals) from one mesh to another | 49 |
| `MESH_CACHE` | Mesh Cache | Deform the mesh using an external frame-by-frame vertex transform cache | 46 |
| `MESH_SEQUENCE_CACHE` | Mesh Sequence Cache | Deform the mesh or curve using an external mesh cache in Alembic format | 52 |
| `NORMAL_EDIT` | Normal Edit | Modify the direction of the surface normals | 50 |
| `WEIGHTED_NORMAL` | Weighted Normal | Modify the direction of the surface normals using a weighting method | 54 |
| `UV_PROJECT` | UV Project | Project the UV map coordinates from the negative Z axis of another object | 15 |
| `UV_WARP` | UV Warp | Transform the UV map using the difference between two objects | 45 |
| `VERTEX_WEIGHT_EDIT` | Vertex Weight Edit | Modify of the weights of a vertex group | 36 |
| `VERTEX_WEIGHT_MIX` | Vertex Weight Mix | Mix the weights of two vertex groups | 37 |
| `VERTEX_WEIGHT_PROXIMITY` | Vertex Weight Proximity | Set the vertex group weights based on the distance to another target object | 38 |
| `GREASE_PENCIL_COLOR` | Hue/Saturation | Change hue/saturation/value of the strokes | 63 |
| `GREASE_PENCIL_TINT` | Tint | Tint the color of the strokes | 64 |
| `GREASE_PENCIL_OPACITY` | Opacity | Change the opacity of the strokes | 61 |
| `GREASE_PENCIL_VERTEX_WEIGHT_ANGLE` | Vertex Weight Angle | Generate vertex weights based on stroke angle | 74 |
| `GREASE_PENCIL_TIME` | Time Offset | Offset keyframes | 80 |
| `GREASE_PENCIL_TEXTURE` | Texture Mapping | Change stroke UV texture values | 86 |
| `ARRAY` | Array | Create copies of the shape with offsets | 12 |
| `BEVEL` | Bevel | Generate sloped corners by adding geometry to the mesh's edges or vertices | 24 |
| `BOOLEAN` | Boolean | Use another shape to cut, combine or perform a difference operation | 11 |
| `BUILD` | Build | Cause the faces of the mesh object to appear or disappear one after the other over time | 4 |
| `DECIMATE` | Decimate | Reduce the geometry density | 6 |
| `EDGE_SPLIT` | Edge Split | Split away joined faces at the edges | 13 |
| `NODES` | Geometry Nodes |  | 57 |
| `MASK` | Mask | Dynamically hide vertices based on a vertex group or armature | 27 |
| `MIRROR` | Mirror | Mirror along the local X, Y and/or Z axes, over the object origin | 5 |
| `MESH_TO_VOLUME` | Mesh to Volume |  | 58 |
| `MULTIRES` | Multiresolution | Subdivide the mesh in a way that allows editing the higher subdivision levels | 29 |
| `REMESH` | Remesh | Generate new mesh topology based on the current shape | 41 |
| `SCREW` | Screw | Lathe around an axis, treating the input mesh as a profile | 34 |
| `SKIN` | Skin | Create a solid shape from vertices and edges, using the vertex radius to define the thickness | 42 |
| `SOLIDIFY` | Solidify | Make the surface thick | 33 |
| `SUBSURF` | Subdivision Surface | Split the faces into smaller parts, giving it a smoother appearance | 1 |
| `TRIANGULATE` | Triangulate | Convert all polygons to triangles | 44 |
| `VOLUME_TO_MESH` | Volume to Mesh |  | 60 |
| `WELD` | Weld | Find groups of vertices closer than dist and merge them together | 55 |
| `WIREFRAME` | Wireframe | Convert faces into thickened edges | 48 |
| `GREASE_PENCIL_ARRAY` | Array | Duplicate strokes into an array | 75 |
| `GREASE_PENCIL_BUILD` | Build | Grease Pencil build modifier | 84 |
| `GREASE_PENCIL_LENGTH` | Length | Grease Pencil length modifier | 73 |
| `LINEART` | Line Art | Generate Line Art from scene geometries | 78 |
| `GREASE_PENCIL_MIRROR` | Mirror | Duplicate strokes like a mirror | 68 |
| `GREASE_PENCIL_MULTIPLY` | Multiple Strokes | Generate multiple strokes around original strokes | 72 |
| `GREASE_PENCIL_SIMPLIFY` | Simplify | Simplify stroke reducing number of points | 85 |
| `GREASE_PENCIL_SUBDIV` | Subdivide | Grease Pencil subdivide modifier | 62 |
| `GREASE_PENCIL_ENVELOPE` | Envelope | Create an envelope shape | 81 |
| `GREASE_PENCIL_OUTLINE` | Outline | Convert stroke to outline | 82 |
| `ARMATURE` | Armature | Deform the shape using an armature object | 8 |
| `CAST` | Cast | Shift the shape towards a predefined primitive | 17 |
| `CURVE` | Curve | Bend the mesh using a curve object | 3 |
| `DISPLACE` | Displace | Offset vertices based on a texture | 14 |
| `HOOK` | Hook | Deform specific points using another object | 9 |
| `LAPLACIANDEFORM` | Laplacian Deform | Deform based a series of anchor points | 47 |
| `LATTICE` | Lattice | Deform using the shape of a lattice object | 2 |
| `MESH_DEFORM` | Mesh Deform | Deform using a different mesh, which acts as a deformation cage | 18 |
| `SHRINKWRAP` | Shrinkwrap | Project the shape onto another object | 25 |
| `SIMPLE_DEFORM` | Simple Deform | Deform the shape by twisting, bending, tapering or stretching | 28 |
| `SMOOTH` | Smooth | Smooth the mesh by flattening the angles between adjacent faces | 16 |
| `CORRECTIVE_SMOOTH` | Smooth Corrective | Smooth the mesh while still preserving the volume | 51 |
| `LAPLACIANSMOOTH` | Smooth Laplacian | Reduce the noise on a mesh surface with minimal changes to its shape | 43 |
| `SURFACE_DEFORM` | Surface Deform | Transfer motion from another mesh | 53 |
| `WARP` | Warp | Warp parts of a mesh to a new location in a very flexible way thanks to 2 specified objects | 35 |
| `WAVE` | Wave | Adds a ripple-like motion to an object's geometry | 7 |
| `VOLUME_DISPLACE` | Volume Displace | Deform volume based on noise or other vector fields | 59 |
| `GREASE_PENCIL_HOOK` | Hook | Deform stroke points using objects | 77 |
| `GREASE_PENCIL_NOISE` | Noise | Generate noise wobble in Grease Pencil strokes | 67 |
| `GREASE_PENCIL_OFFSET` | Offset | Change stroke location, rotation, or scale | 66 |
| `GREASE_PENCIL_SMOOTH` | Smooth | Smooth Grease Pencil strokes | 65 |
| `GREASE_PENCIL_THICKNESS` | Thickness | Change stroke thickness | 69 |
| `GREASE_PENCIL_LATTICE` | Lattice | Deform strokes using a lattice object | 70 |
| `GREASE_PENCIL_DASH` | Dot Dash | Generate dot-dash styled strokes | 71 |
| `GREASE_PENCIL_ARMATURE` | Armature | Deform stroke points using armature object | 79 |
| `GREASE_PENCIL_SHRINKWRAP` | Shrinkwrap | Project the shape onto another object | 83 |
| `CLOTH` | Cloth | Physic simulation for cloth | 22 |
| `COLLISION` | Collision | For colliders participating in physics simulation, control which level in the modifier stack is used as the collision surface | 23 |
| `DYNAMIC_PAINT` | Dynamic Paint | Turn objects into paint canvases and brushes, creating color attributes, image sequences, or displacement | 40 |
| `EXPLODE` | Explode | Break apart the mesh faces and let them follow particles | 21 |
| `FLUID` | Fluid | Physics simulation for fluids, like water, oil and smoke | 56 |
| `OCEAN` | Ocean | Generate a moving ocean surface | 39 |
| `PARTICLE_INSTANCE` | Particle Instance | Duplicate mesh at the location of particles | 20 |
| `PARTICLE_SYSTEM` | Particle System | Spawn particles from the shape | 19 |
| `SOFT_BODY` | Soft Body | Simulate soft deformable objects | 10 |
| `SURFACE` | Surface |  | 30 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter modifier

Newly created modifier

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Modifier](Modifier.md)

### function remove

Remove an existing modifier from the object

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter modifier

Modifier to remove

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Modifier](Modifier.md)

### function clear

Remove all modifiers from the object

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function move

Move a modifier to a different position

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter from_index

Index to move

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

#### parameter to_index

Target index

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Object](Object.md) — property container/interface `modifiers`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ObjectModifiers](../../../Capability%20Library/Blender%20Members/Types/ObjectModifiers/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
