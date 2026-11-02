---
title: "bpy.types.Collection"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Collection.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Collection

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Collection](https://docs.blender.org/api/4.4/bpy.types.Collection.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Collection`
- Python name exposed in `bpy.types`: `Collection`
- RNA display name: Collection

Collection of Object data-blocks

## Structural relationships

RNA base: [ID](ID.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_collection.cc:633](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_collection.cc#L633) · [preserved source](../Sources/source/blender/makesrna/intern/rna_collection.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property instance_offset

Offset from the origin to use when instancing

- `type`: `"FLOAT"`
- `subtype`: `"TRANSLATION"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `5`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property objects

Objects that are directly in this collection

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Object](Object.md)
- Property collection/interface RNA (`srna`): [CollectionObjects](CollectionObjects.md)

### property all_objects

Objects that are in this collection and its child collections

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Object](Object.md)

### property children

Collections that are immediate children of this collection

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Collection](Collection.md)
- Property collection/interface RNA (`srna`): [CollectionChildren](CollectionChildren.md)

### property collection_objects

Objects of the collection with their parent-collection-specific settings

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [CollectionObject](CollectionObject.md)

### property collection_children

Children collections with their parent-collection-specific settings

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [CollectionChild](CollectionChild.md)

### property exporters

Export Handlers configured for the collection

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [CollectionExport](CollectionExport.md)

### property active_exporter_index

Active index in the exporters list

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property hide_select

Disable selection in viewport

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property hide_viewport

Globally disable in viewports

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property hide_render

Globally disable in renders

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property lineart_usage

How to use this collection in Line Art calculation

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"INCLUDE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INCLUDE` | Include | Generate feature lines for this collection | 0 |
| `OCCLUSION_ONLY` | Occlusion Only | Only use the collection to produce occlusion | 1 |
| `EXCLUDE` | Exclude | Don't use this collection in Line Art | 2 |
| `INTERSECTION_ONLY` | Intersection Only | Only generate intersection lines for this collection | 4 |
| `NO_INTERSECTION` | No Intersection | Include this collection but do not generate intersection lines | 8 |
| `FORCE_INTERSECTION` | Force Intersection | Generate intersection lines even with objects that disabled intersection | 16 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property lineart_use_intersection_mask

Use custom intersection mask for faces in this collection

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property lineart_intersection_mask

Intersection generated by this collection will have this mask value

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `8`
- `array_dimensions`: `[8, 0, 0]`
- `default`: `false`
- `default_array`: `[false, false, false, false, false, false, false, false]`

### property lineart_intersection_priority

The intersection line will be included into the object with the higher intersection priority value

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `255`
- `soft_min`: `0`
- `soft_max`: `255`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property use_lineart_intersection_priority

Assign intersection priority value for this collection

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property color_tag

Color tag for a collection

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"COLOR_01"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None | Assign no color tag to the collection | -1 |
| `COLOR_01` | Color 01 |  | 0 |
| `COLOR_02` | Color 02 |  | 1 |
| `COLOR_03` | Color 03 |  | 2 |
| `COLOR_04` | Color 04 |  | 3 |
| `COLOR_05` | Color 05 |  | 4 |
| `COLOR_06` | Color 06 |  | 5 |
| `COLOR_07` | Color 07 |  | 6 |
| `COLOR_08` | Color 08 |  | 7 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendData](BlendData.md) — property `collections`.
- [BlendDataCollections](BlendDataCollections.md) — function `new`.
- [BlendDataCollections](BlendDataCollections.md) — function `remove`.
- [BooleanModifier](BooleanModifier.md) — property `collection`.
- [ClothCollisionSettings](ClothCollisionSettings.md) — property `collection`.
- [Collection](Collection.md) — property `children`.
- [CollectionChildren](CollectionChildren.md) — function `link`.
- [CollectionChildren](CollectionChildren.md) — function `unlink`.
- [Context](Context.md) — property `collection`.
- [DopeSheet](DopeSheet.md) — property `filter_collection`.
- [DynamicPaintSurface](DynamicPaintSurface.md) — property `brush_collection`.
- [EffectorWeights](EffectorWeights.md) — property `collection`.
- [FluidDomainSettings](FluidDomainSettings.md) — property `effector_group`.
- [FluidDomainSettings](FluidDomainSettings.md) — property `fluid_group`.
- [FluidDomainSettings](FluidDomainSettings.md) — property `force_collection`.
- [FreestyleLineSet](FreestyleLineSet.md) — property `collection`.
- [GeometryNodeInputCollection](GeometryNodeInputCollection.md) — property `collection`.
- [GreasePencilLineartModifier](GreasePencilLineartModifier.md) — property `source_collection`.
- [IDOverrideLibrary](IDOverrideLibrary.md) — function `resync`.
- [LayerCollection](LayerCollection.md) — property `collection`.
- [LightProbe](LightProbe.md) — property `visibility_collection`.
- [NodeSocketCollection](NodeSocketCollection.md) — property `default_value`.
- [NodeTreeInterfaceSocketCollection](NodeTreeInterfaceSocketCollection.md) — property `default_value`.
- [Object](Object.md) — property `instance_collection`.
- [ObjectLightLinking](ObjectLightLinking.md) — property `blocker_collection`.
- [ObjectLightLinking](ObjectLightLinking.md) — property `receiver_collection`.
- [ParticleSettings](ParticleSettings.md) — property `collision_collection`.
- [ParticleSettings](ParticleSettings.md) — property `instance_collection`.
- [RigidBodyWorld](RigidBodyWorld.md) — property `collection`.
- [RigidBodyWorld](RigidBodyWorld.md) — property `constraints`.
- [Scene](Scene.md) — property `collection`.
- [SoftBodySettings](SoftBodySettings.md) — property `collision_collection`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Collection](../../../Capability%20Library/Blender%20Members/Types/Collection/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
