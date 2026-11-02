---
title: "Verification loop library"
tags: [tools, verification, loops, library, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Verification loop library

## Purpose
One page listing every verification loop in this track. Each loop names what it proves, what it **doesn't** prove, the tools it uses and its pass condition. Before claiming any change is done, pick the loops that match the claim. Vault rule: no visual completion claim from code execution or a self-awarded score.

## How to read a loop
**Trigger, then act, then observe, then compare, then decide.** The loop ends with a receipt ([67](67%20Evidence%20receipt%20format%20for%20tool%20work.md)), never with "should work".

## The loops
| # | Loop | Proves | Doesn't prove | Tools | Pass condition |
| --- | --- | --- | --- | --- | --- |
| L1 | **Preflight** | the right Studio, mode, route and starting errors | anything about the change | [01](01%20Studio%20MCP%20session%20preflight.md) | the place id matches, no stuck recording, errors recorded |
| L2 | **Write and read back** | a script write landed and stayed | that it behaves correctly | [06](06%20Script%20edits%20-%20multi_edit%20versus%20exact%20Source%20replacement.md) | `Source == planned`, immediately and again after a few seconds |
| L3 | **Installer dry run, then apply** | anchors and counts match, compiles, backups made | gameplay correctness | [17](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) | DRY RUN clean, then "applied N/N", no "did not stick" |
| L4 | **Rollback rehearsal** | the undo path restores exactly | that the change was good | [20](20%20Rollback%20scripts%20and%20backup%20provenance.md) | the snapshot diff after rollback is empty |
| L5 | **Lint gate** | no undefined variables or new lint | logic correctness | [25](25%20selene%20lint%20recipe.md) | `undefined_variable` = 0; style counts within the baseline |
| L6 | **Limits audit** | scripts stay under the char and local limits | runtime behaviour | [30](30%20Offline%20script%20limits%20audit.md) | no FLAG lines on the patched source |
| L7 | **Unit tests (pure modules)** | function contracts | integration or feel | [33](33%20Open%20Cloud%20Luau%20Execution%20recipe.md), [42](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md) | task COMPLETE with failed = 0 |
| L8 | **Play smoke** | the server applies damage and cooldowns for the scripted input | multiplayer, feel, visuals | [07](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md) | the expected state delta, no new errors between markers ([13](13%20Console%20and%20log%20capture.md)) |
| L9 | **Two-client scenario** | replication and interaction rules (grabs, trades, cutscene locks) | real-network latency | [08](08%20Multi-client%20tests%20with%20StudioTestService.md), [09](09%20VirtualInput%20scripted%20combat%20input.md) | `EndTest` report matches the expected values |
| L10 | **Static visual regression** | the shot changed where intended and nowhere else | quality or taste | [10](10%20screen_capture%20verification%20loop.md), [57](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md), [59](59%20Capture%20change%20detection%20and%20contact%20sheets.md) | the change gate fires on target shots and stays quiet on controls |
| L11 | **Reference comparison** | proportions and placement against the reference | aesthetic acceptance | [47](47%20Blender%20orthographic%20comparison%20renders.md), the toolkit's `reference_compare.py` | measured landmarks within tolerance, plus the owner's look |
| L12 | **Import round trip** | the FBX matches the manifest (names, sizes, tris, smoothing) | how it looks in Studio | `check_import.py` ([44](44%20bpy%20build%20script%20structure.md)) | `IMPORT CHECK True` |
| L13 | **Studio after import** | yaw, scale and material came through | motion | [45](45%20FBX%20export%20recipe%20for%20Roblox.md), L10 | front, side and back captures match the Blender renders |
| L14 | **Clothing texture gate** | size, coverage and seams | style | [56](56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md) | no unexpected coverage flags; seam outliers reviewed |
| L15 | **Flipbook gate** | grid divisibility and frame order | VFX readability | [58](58%20PIL%20flipbook%20sheet%20packer.md) | no FlipbookIncompatible; Lifetime = frames ÷ fps |
| L16 | **Streaming-safe client shot** | the client actually sees the subject | edit-mode art quality | [12](12%20StreamingEnabled%20capture%20gotchas.md) | the subject exists on the client before capture |
| L17 | **Performance snapshot** | triangle, memory and orphan deltas under matched conditions | frame time | [14](14%20SceneAnalysisService%20performance%20probes.md) | deltas within budget, noise floor recorded |
| L18 | **Upload gate** | the asset id exists and moderation is approved | that the art is right | [35](35%20Assets%20API%20upload%20recipe.md) | `done` with an APPROVED state, recorded in the ledger |
| L19 | **Motion review (animation and VFX)** | fluidity, contacts, phase timing | — | the exported candidate at normal speed (vault workflow), with contact sheets only to find intervals | the owner or reviewer watched at normal speed; known failure intervals checked |

## Matching claims to loops
- "Fixed the ability bug": L2 or L3, L5, L8, and L9 if it involves two players.
- "New skin ready": L12, L13, L14, L11, plus the owner's look. **Never** just L12.
- "Cutscene improved": L19 is mandatory. L10 can't stand in for it.
- "Optimised the lobby": L17 with matched captures.
- "UI updated": L10 on device presets, plus the E-track checklist.

## Failure checklist
- Claiming a higher-level property from a lower-level loop (a lint pass offered as "works").
- Skipping the control shots in L10.
- Running L19 on stills.
- No receipt.

## Sources
- The notes in this track, each linked above.
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) and the vault CLAUDE.md rules on visual completion claims.

## Evidence limits
Of these loops, the ones exercised in this research session are L5 (selene on the snapshot), L6 (limits audit on the snapshot), L14 (Skins327 textures), the PIL parts of L10 and L15 (synthetic tests), and mocked client logic for L7. The rest are documented procedures that haven't been run.

## Next exercise
On the next real change, attach a receipt listing which loops ran and which were skipped, and why.

Related: [Track P index](INDEX.md) · [65 prompt pack](65%20Claude%20prompt%20pack%20for%20tool%20use.md) · [67 receipts](67%20Evidence%20receipt%20format%20for%20tool%20work.md) · [F12 verification-first prompting](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/12%20Verification-first%20prompting.md)
