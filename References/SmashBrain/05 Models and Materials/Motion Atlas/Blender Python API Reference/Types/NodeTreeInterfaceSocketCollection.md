---
title: "bpy.types.NodeTreeInterfaceSocketCollection"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.NodeTreeInterfaceSocketCollection.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.NodeTreeInterfaceSocketCollection

[Archive index](../INDEX.md) · [Subject route](../Subjects/Node%20Infrastructure.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [NodeTreeInterfaceSocketCollection](https://docs.blender.org/api/4.4/bpy.types.NodeTreeInterfaceSocketCollection.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `NodeTreeInterfaceSocketCollection`
- Python name exposed in `bpy.types`: `NodeTreeInterfaceSocketCollection`
- RNA display name: Collection Node Socket Interface

Collection socket of a node

## Structural relationships

RNA base: [NodeTreeInterfaceSocket](NodeTreeInterfaceSocket.md).

No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property default_value

Input value used for unconnected socket

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Collection](Collection.md)

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [NodeTreeInterfaceSocket](NodeTreeInterfaceSocket.md): `attribute_domain`, `bl_socket_idname`, `default_attribute_name`, `default_input`, `description`, `force_non_field`, `hide_in_modifier`, `hide_value`, `identifier`, `in_out`, `is_inspect_output`, `layer_selection_field`, `name`, `socket_type`.
- [NodeTreeInterfaceItem](NodeTreeInterfaceItem.md): `index`, `item_type`, `parent`, `position`.

Inherited functions:

- [NodeTreeInterfaceSocket](NodeTreeInterfaceSocket.md): `draw`, `from_socket`, `init_socket`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of NodeTreeInterfaceSocketCollection](../../../Capability%20Library/Blender%20Members/Types/NodeTreeInterfaceSocketCollection/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
