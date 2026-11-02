---
title: "Blender member references — selection and evidence method"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# Selection and evidence method

Related: [Archive index](INDEX.md)

## Selection and identity

The existing snapshot contains 9,800 own-property records and 1,970 own-function records. This expansion selects exactly **9,700**: **7,833 properties** and **1,867 functions**. A record qualifies when its description is nonblank and, after trimming and case normalization, is not exactly its identifier with underscores changed to spaces or its display name. The excluded 2,070 records remain in the full type archive; exclusion is a retrieval-quality choice, not a claim the symbol is invalid or useless.

The source extractor compares identifiers with the immediate RNA base to identify own members. Same-name inherited overrides are not expanded; Python convenience methods outside RNA, operators, dynamic enum results and third-party add-ons are not comprehensively represented. The new selection does not repair those upstream extraction limits.

Identity is **owner type + member kind + identifier**. Filenames include `property-` or `function-` and are grouped under the owning type. This avoids collisions such as the snapshot's property and function both named `RenderEngine.render`; the blank-description property is excluded here, while the function qualifies. Two different owning types with similarly worded metadata remain different symbols, not duplicated inherited cards. There are no cards for individual enum values or individual parameters.

## What metadata means here

The cards preserve recorded descriptions, names, property types/subtypes, units, read-only/required/output/animation flags, defaults, numeric ranges, arrays and static enum items when present. Function parameters retain their recorded order and direction. Absent fields are omitted. Raw flag names are retained rather than translated into stronger behavioral promises. In particular, a read-only flag is not an audit of all mutation pathways of a returned object or collection, and an exposed RNA function is not proof that an arbitrary Python call, context or lifetime is safe.

Static enum lists are only the values exposed by the extraction process. Empty lists are explicitly noted, not filled with guessed values. `default`, `default_array`, `hard_min` and `soft_min` retain their separate names and exact recorded values. They are not converted into recommended artistic settings. `is_registered` and `is_registered_optional` stay visible for callback-style function records; no runnable call signature is invented.

## Relationships and navigation

Every card links the existing full type page, its own type index, the local subject route, the method and licensing record. Additional links come only from `fixed_type` and `srna` fields on the member or its parameters. If a referenced type has no existing standalone page, the route goes to the raw snapshot and names the JSON key. A same-type index provides sibling navigation without pretending adjacent members are behaviorally interchangeable.

Every eligible card is reachable from the archive index through a subject and owner index. Those indexes are navigation documents, not additional API symbols or original research studies. The generated parent-backlink plan is supplied for the coordinator; this helper does not modify existing type pages.

## Evidence and version boundaries

These are **imported metadata references, unreviewed for behavior**. Full record matching and link validation verify conversion fidelity, not successful use. Representative rendered cards are checked against the stored records, but that does not amount to 9,700 behavioral reviews. No continuous footage, audio, native Blender execution, Studio execution, export, rendering or performance test is claimed. The published web API was not newly read.

The API snapshot is Blender 4.4.3; the separate manual archive follows a later main-branch snapshot. Do not combine their capabilities without checking the installed target version. Blender authoring, exported data and imported Roblox behavior require separate verification. This library is a lookup resource, not proof that Claude has been trained or that a SMASH artifact is production-ready.

Current SMASH constraints are external to this general API reference. A Blender mesh API does not authorize mesh VFX where the owner requires non-mesh spatial effects. Preserve approved locomotion/UI, the Green Lantern construct exception and the physical-prop distinction, rigid R6 authoring rules, and G-only stun/knockdown with the specifically approved punch-slowdown exception when implementing project work.

## Validation

The audit checks eligibility, qualified-symbol uniqueness, case-insensitive path uniqueness, metadata/description/parameter/static-enum equality, source hashes, all generated local link targets and fragments, index reachability, unchanged original type pages, and byte-identical license copies. It reports metadata tests separately from representative model text inspection. [Validation receipt](Records/validation.json), [representative conversion review](Records/representative-review.json) and [manifest](Records/manifest.json).
