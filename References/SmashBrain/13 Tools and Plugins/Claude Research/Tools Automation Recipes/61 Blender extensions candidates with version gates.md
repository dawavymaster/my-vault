---
title: "Blender extensions candidates with version gates"
tags: [tools, blender, extensions, evaluation, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Blender extensions candidates with version gates

## Purpose
Screen the official Blender Extensions platform for add-ons that would help the SMASH pipelines (references, baking, dimensions export, cameras, previews). Gate each by the **installed Blender 4.4**, because many current extensions require 5.x.

## Mechanism
The platform publishes a machine-readable index at `extensions.blender.org/api/v1/extensions/`, the same index Blender's own "Get Extensions" uses. On 2026-10-25 it held 1,560 entries. Each entry has an id, version, `blender_version_min`, maintainer, licence (mostly GPL-3.0-or-later), declared permissions (files, network and so on), platforms, and an `archive_url` with a sha256 hash.

## Shortlist (filtered by relevance, read from the index)
| Extension | Version | Min Blender | Use for SMASH | Gate result |
| --- | --- | --- | --- | --- |
| QuickRef (`quickref`) | 1.5.2 | 4.2 | manage reference images in the viewport (the reference-first rule) | **compatible with 4.4**; permission "load reference images selected by the user" |
| RefBoard (`refboard`) | 1.5.2 | 4.2 | arrange references in a node editor | compatible; Windows x64 build |
| Export Object Dimensions | 2.0.0 | 4.2 | export sizes to CSV or JSON | compatible, but **redundant**: the kit's manifest already writes sizes ([49](49%20Manifests%20and%20truth%20files%20from%20Blender.md)) |
| Render Animated GIF | 1.9.0 | 4.2 | quick GIF previews | compatible on Windows. A contact sheet of stills is better for review ([59](59%20Capture%20change%20detection%20and%20contact%20sheets.md)) |
| Flat UV Mapper | 1.1.0 | 4.2 | planar box-style UVs | compatible; possibly useful for map kit textures |
| Texture Wrangler | 1.0.0 | 4.2 | organise texture maps | compatible; low value |
| Bake To Single Material | 1.0.2 | **5.1** | bake several materials into one, as Roblox needs one material per mesh | **blocked** on 4.4 |
| Camera Grid | 1.7.0 | **5.1** | switch named cameras from a grid | blocked |
| Origin Master Tools | 2.2.0 | **5.0** | batch origin placement | blocked |
| Offset Rest Pose | 1.4.0 | **5.2** | keep animations when applying a rest pose | blocked (relevant to R6 rig work later) |
| Dynamic Head Property Manager | (in index) | (not read) | facial properties for Roblox bundles | not relevant to R6 classic heads |

## Recommendation
- **No installs now.** The toolkit plus the Skins327 kit already cover dimensions, comparisons and captures.
- **If the owner wants a reference tool inside Blender,** QuickRef is the single candidate that passes the gate: 4.2 minimum, GPL, file-read permission only.
- **Put Bake To Single Material on the list for a future Blender 5.1+ upgrade.** It would serve PBR props with SurfaceAppearance.

## Applying it to SMASH
Any extension install is owner-approved and recorded. Verify its archive's sha256 against the index, and install with `--factory-startup` runs in mind: extensions don't load in factory-startup headless runs unless they are enabled explicitly with `--addons`.

## Failure checklist
- Recommending 5.x-only extensions for a 4.4 install.
- Installing add-ons that request network permission without review.
- Duplicating what the kit does.
- Forgetting that headless runs use `--factory-startup` and won't load user add-ons.

## Sources
- [extensions.blender.org API index](https://extensions.blender.org/api/v1/extensions/): fetched as JSON (1 MB, 1,560 entries) and filtered by script on 2026-10-25. The ids, versions, minimum versions, licences, permissions and platforms in the table come from that file.
- Owner rule: one material per mesh, from [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications).

## Evidence limits
The index was read, but no extension page was opened and no add-on downloaded or run. Quality is unknown.

## Next exercise
None until the owner asks for an in-Blender reference tool or plans a Blender upgrade.

Related: [Track P index](INDEX.md) · [50 drift gate](50%20Blender%20version%20and%20API%20drift%20gate.md) · [C43 retargeting add-ons](../Tools%20Plugins%20Integrations/43%20Blender%20retargeting%20-%20Retarget%20extension%20Expy%20Kit%20Rokoko%20add-on%20Auto-Rig%20Pro.md) · [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md)
