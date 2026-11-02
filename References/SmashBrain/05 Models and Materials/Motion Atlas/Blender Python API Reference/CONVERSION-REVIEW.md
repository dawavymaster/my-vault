---
title: "Blender RNA reference — representative conversion review"
tags: [blender-api, review, evidence]
license: GPL-3.0-or-later
---

# Blender RNA reference — representative conversion review

[Archive index](INDEX.md) · [Automated audit](Records/audit.json)

This is a review of selected conversion sections, not certification of the entire Blender API or any animation. The author inspected the raw metadata, selected rendered sections and relevant source/header evidence. A separate reviewer subsequently compared four selected type pages with the raw snapshot and preserved pinned source. All type notes retain `imported-unreviewed` because these limited reviews are not an individual review of every page.

| Selected record | What was checked | Consequence for use |
|---|---|---|
| [Action](Types/Action.md) and [ActionFCurves](Types/ActionFCurves.md) | Slot/layer links and the first-slot legacy warning survive conversion. Function parameters remain structured metadata. | Do not silently treat the legacy collection as every action slot. |
| [Keyframe](Types/Keyframe.md) | Class description, selection flags, member headings and value metadata are preserved. The exact source declaration points into `rna_fcurve.cc`. | A keyframe record is a tool contract, not a claim of smooth motion. |
| [Object](Types/Object.md) | Data link, transform metadata and `ray_cast` input/output descriptions are retained; the object-space wording remains visible. | Do not reinterpret those ray parameters as world-space merely because the caller uses a world-space camera. |
| [PoseBone](Types/PoseBone.md) | Constraint relationship and the matrix description's armature-object-space qualification are retained. | Do not erase space/evaluation context when generating a rigging snippet. |
| [NodeTree](Types/NodeTree.md) | Item-type links and collection-interface links are distinct. `nodes` refers to Node items and exposes a Nodes collection interface. | Follow the collection interface when looking for creation/manipulation methods. |
| [RenderSettings](Types/RenderSettings.md) | Resolution, frame-rate and engine metadata remain versioned; static enum scope is disclosed. | Installed/context-dependent engine availability still needs a real check. |
| [FCurve](Types/FCurve.md) | Data-path/keyframe links and evaluate/update descriptions are retained with output flags. | Metadata extraction does not test a curve's actual result or an authored pose. |

Two conversion refinements came from review. First, flag enums now use their actual `default_flag` metadata instead of asking for an ordinary enum default. Second, the renderer includes the property's `srna` collection/interface type as well as its `fixed_type` item target. A separate read-only headless check confirmed `NodeTree.nodes` exposes `Nodes` as its collection RNA and `Node` as its fixed item type. This was a metadata check, not a node-editing test.

The final extractor still emitted **29 unique unmapped enum/subtype warnings**. These are preserved in [the warning record](Records/introspection-warnings.json), and affected empty returns are marked in pages. No replacement enum was guessed. The member selection policy compares identifiers against the immediate RNA base; same-name inherited overrides are not expanded. This limit is stated in the pages and reading guide.

The automated audit checks every rendered type's output hash, original record hash, own property/function heading counts, source descriptions, metadata-field presence and type links. It also checks the preserved source hashes, five license/attribution copies, local-link resolution and reachability from this archive's index. These are conversion-integrity checks. They do not execute API operations, render scenes, export assets, test Roblox's importer, or establish artistic quality.

## Limited independent review

The independent reviewer checked **FCurve, PoseBone, Camera and AssetHandle**, covering **135 own properties, 12 functions and 32 parameter records**. Order, emitted metadata, descriptions, referenced type/collection links, local targets and preserved source hashes matched the recorded inputs. No actionable defects were found within that scope. The [independent review receipt](Records/independent-review.json) records the exact page hashes, source checks and limitations.

This review did not execute API behavior, edit or render scenes, test import/export, re-fetch the remote source tree or verify external URLs. It does not elevate all 1,467 pages to independently reviewed status. AssetHandle's source warning remains intact; verifying its conversion does not recommend using that API.
