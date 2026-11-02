---
title: "Tool session failure catalogue"
tags: [tools, failures, gotchas, catalogue, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Tool session failure catalogue

## Purpose
Every tool failure mode this project has hit, or that the docs warn about, gathered in one place: symptom, cause, guard and the note with the fix. Scan it before a long tool session and when something behaves strangely.

## Studio
| Symptom | Cause | Guard | Note |
| --- | --- | --- | --- |
| 60 duplicate FX135 clones | `require` of a game module from MCP; it yielded on GameClock150, timed out and was retried | never require game modules from execute_luau; idempotent code | [03](03%20execute_luau%20safe%20patterns.md) |
| Script edits reverted later | `edit_script_lines` while a ChangeHistory recording was stuck; stale writes landed later | check `IsRecordingInProgress`; exact Source replacement; double read-back | [05](05%20Undoable%20edits%20with%20ChangeHistoryService%20recordings.md), [06](06%20Script%20edits%20-%20multi_edit%20versus%20exact%20Source%20replacement.md) |
| Patch "worked" but nothing changed | the V132 priority table overrides director variables | anchor on V132 | [19](19%20Anchor%20design%20for%20source%20patches.md) |
| Marker replacement silently failed | `gsub` with a pattern character `(` | plain `string.find(..., true)` | [19](19%20Anchor%20design%20for%20source%20patches.md) |
| Anchor count 0 in Studio, 1 in the file | CRLF in the Studio source | the applier prints a CR hint; build anchors from real bytes | [19](19%20Anchor%20design%20for%20source%20patches.md) |
| Play didn't start, or "already running" | community `start_playtest` unreliable | official `start_stop_play` plus a `get_studio_state` poll | [07](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md) |
| A second Studio opened | `open_application("Roblox Studio")` | use the taskbar or the protocol URL; list studios | [01](01%20Studio%20MCP%20session%20preflight.md), [15](15%20Studio%20command%20line%20-%20RunScript%20smoke%20tests%20and%20API%20dump.md) |
| `-placeId` launch failed | single dash | `--placeId` with `--universeId` and `--task` (documented) | [15](15%20Studio%20command%20line%20-%20RunScript%20smoke%20tests%20and%20API%20dump.md) |
| Stand-ins sank 2 studs, leg effects hidden | `PivotTo` on cloned characters | `SetPrimaryPartCFrame` | [10](10%20screen_capture%20verification%20loop.md) |
| Clones collide or get health bars | Humanoid re-enables collisions; Presentation087 attaches to any Humanoid | the Ghost189 collision group; skip-names | [10](10%20screen_capture%20verification%20loop.md) |
| Effects silently missing in the lobby | `F.Busy()` above 1500 tracked parts | probe the count; don't route must-show effects through gated helpers | [03](03%20execute_luau%20safe%20patterns.md) |
| Client capture missing far geometry | StreamingEnabled | `RequestStreamAroundAsync`; wait for the subject | [12](12%20StreamingEnabled%20capture%20gotchas.md) |
| BEGIN marker missing from logs | the history cap is 512 entries | a `MessageOut` listener for long runs | [13](13%20Console%20and%20log%20capture.md) |
| Clicks blocked | the Windows TextInputHost popup steals focus | ask the owner to click Studio's title bar | Testing note |
| Studio screenshots can't see the playtest | the Roblox Player window is on top | use the owner's own playtest, or viewport capture tools | [10](10%20screen_capture%20verification%20loop.md) |
| Zoom shows an old frame | computer-use zoom re-crops the last screenshot | take a fresh screenshot first | project memory |

## Blender
| Symptom | Cause | Guard | Note |
| --- | --- | --- | --- |
| Python crashes on this PC | performance cores | E-core affinity mask in `run.cmd` | [43](43%20Blender%20headless%20invocation%20recipe.md) |
| A script error reported as success | no `--python-exit-code` | always pass it | [43](43%20Blender%20headless%20invocation%20recipe.md) |
| Faceted surfaces in Studio | FBX default `mesh_smooth_type='OFF'` | pass `'FACE'` | [45](45%20FBX%20export%20recipe%20for%20Roblox.md) |
| Mirrored or backwards pieces | the importer turns meshes 180° | installer YAW or map yaw correction | [45](45%20FBX%20export%20recipe%20for%20Roblox.md) |
| Pieces 100× too big | importer scale | sizes from the manifest | [49](49%20Manifests%20and%20truth%20files%20from%20Blender.md) |
| Code from the docs fails | docs for 5.x, Blender 4.4 installed | version gate; read enums | [50](50%20Blender%20version%20and%20API%20drift%20gate.md) |
| Node lookup fails on another machine | localised node names | look nodes up by `type` | [44](44%20bpy%20build%20script%20structure.md) |

## Figma
| Symptom | Cause | Guard | Note |
| --- | --- | --- | --- |
| "Cannot write to node with unloaded font" | font not loaded | load the font, then mutate | [51](51%20Figma%20MCP%20session%20recipe.md) |
| Lost references next call | ids not returned | return all ids; pass them as literals | [51](51%20Figma%20MCP%20session%20recipe.md) |
| Variable binding silently missing | the bound paint wasn't reassigned | reassign `setBoundVariableForPaint`'s result | [53](53%20Figma%20components%20variants%20and%20variables%20for%20Theme089.md) |
| ToS warning | text or words in a texture | moderation review before upload | [54](54%20Figma%20to%20Roblox%20export%20pipeline.md) |
| 9-slice corners wrong | SliceCenter in 1× units on a 2× image | record the export scale | [54](54%20Figma%20to%20Roblox%20export%20pipeline.md) |

## Open Cloud and CI
| Symptom | Cause | Guard | Note |
| --- | --- | --- | --- |
| Poller exits early | treated QUEUED as done (the demo checks PROCESSING only) | wait for a terminal state | [33](33%20Open%20Cloud%20Luau%20Execution%20recipe.md) |
| 429 storms | 5 task creates per minute per owner; shared owner limits | batch tests; backoff | [38](38%20Rate%20limits%20and%20long-running%20operation%20polling.md) |
| A CI key stopped working | 60-day auto-expiry | use or touch keys; monitor | [31](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md) |
| Production overwritten | publish or SavePlaceAsync aimed at prod | production-id guard; test universe only | [34](34%20Place%20publishing%20API%20-%20test%20place%20only.md) |
| A key leaked into a log | printing headers | env-only key; scrubbed errors | [38](38%20Rate%20limits%20and%20long-running%20operation%20polling.md) |
| GitHub API 403 rate limit | shared IP quota | release redirects and raw files | [63](63%20Browsing%20MCP%20registry%20and%20awesome%20lists%20within%20budget.md) |

## Process
| Symptom | Cause | Guard |
| --- | --- | --- |
| "Looks good" rejected by the owner | a self-awarded visual pass | owner-facing sheets; L19 for motion |
| Edits by another session clobbered yours | concurrent agents | re-read before reporting; ZZ naming; never delete others' artifacts |
| Vault notes reformatted on disk during the session | a concurrent process rewrites notes | re-read before editing; don't revert |

## Sources
- Project memory (`smash-universe-project.md`) and the [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md).
- Local installer and Blender scripts.
- The notes in this track and their sources.
- The "notes rewritten on disk" row was observed in this session: several notes in this folder changed on disk between writes.

## Evidence limits
These are recorded incidents and documented warnings. The rows are only as current as their sources.

## Next exercise
After each tool session, add any new failure here with a link to its fix.

Related: [Track P index](INDEX.md) · [64 verification loops](64%20Verification%20loop%20library.md) · [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md) · [F01 session failure case studies](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md)
