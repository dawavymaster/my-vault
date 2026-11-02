---
title: "bpy.types.BoidRule"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.BoidRule.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.BoidRule

[Archive index](../INDEX.md) · [Subject route](../Subjects/Physics%20and%20Simulation.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [BoidRule](https://docs.blender.org/api/4.4/bpy.types.BoidRule.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `BoidRule`
- Python name exposed in `bpy.types`: `BoidRule`
- RNA display name: Boid Rule

_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Archived immediate RNA subclasses: [BoidRuleAverageSpeed](BoidRuleAverageSpeed.md), [BoidRuleAvoid](BoidRuleAvoid.md), [BoidRuleAvoidCollision](BoidRuleAvoidCollision.md), [BoidRuleFight](BoidRuleFight.md), [BoidRuleFollowLeader](BoidRuleFollowLeader.md), [BoidRuleGoal](BoidRuleGoal.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_boid.cc:446](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_boid.cc#L446) · [preserved source](../Sources/source/blender/makesrna/intern/rna_boid.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

Boid rule name

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"GOAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `GOAL` | Goal | Go to assigned object or loudest assigned signal source | 1 |
| `AVOID` | Avoid | Get away from assigned object or loudest assigned signal source | 2 |
| `AVOID_COLLISION` | Avoid Collision | Maneuver to avoid collisions with other boids and deflector objects in near future | 3 |
| `SEPARATE` | Separate | Keep from going through other boids | 4 |
| `FLOCK` | Flock | Move to center of neighbors and match their velocity | 5 |
| `FOLLOW_LEADER` | Follow Leader | Follow a boid or assigned object | 6 |
| `AVERAGE_SPEED` | Average Speed | Maintain speed, flight level or wander | 7 |
| `FIGHT` | Fight | Go to closest enemy and attack when in range | 8 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_in_air

Use rule when boid is flying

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

### property use_on_land

Use rule when boid is on land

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

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BoidSettings](BoidSettings.md) — property `active_boid_state`.
- [BoidState](BoidState.md) — property `active_boid_rule`.
- [BoidState](BoidState.md) — property `rules`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of BoidRule](../../../Capability%20Library/Blender%20Members/Types/BoidRule/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
