---
title: "04 Animation rigs and character presentation"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 04 Animation rigs and character presentation

Read for animation events, avatar appearance and rig-related APIs. Facial, R15 or creation-tool samples are not evidence that a classic R6 rig supports the same assumptions.

These are imported documentation fragments, not reviewed implementations. Inspect the actual rig and joint types first; preserve approved locomotion and distinguish cosmetic pose playback from authoritative outcomes.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

58 unique files are reachable through 62 source occurrences in 19 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### animation/events.md

[Read the containing document](../../Documents/animation/events.md) before combining or changing these fragments.

- [Fence 1 — 19 lines](../Snippets/7d/events--7d10f04cfe6613ab9ef7.luau) · [all provenance](../Snippets/7d/events--7d10f04cfe6613ab9ef7.provenance.json) — Detect events

### animation/expressions.md

[Read the containing document](../../Documents/animation/expressions.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/66/expressions--664ebee95556b69d5b8c.luau) · [all provenance](../Snippets/66/expressions--664ebee95556b69d5b8c.provenance.json) — Create an expression
- [Fence 3 — 7 lines](../Snippets/ee/expressions--ee311410221992d1c81d.luau) · [all provenance](../Snippets/ee/expressions--ee311410221992d1c81d.provenance.json) — Arithmetic and comparisons
- [Fence 4 — 2 lines](../Snippets/0f/expressions--0fd725b59f70686f8427.luau) · [all provenance](../Snippets/0f/expressions--0fd725b59f70686f8427.provenance.json) — Logic and short-circuiting
- [Fence 5 — 1 lines](../Snippets/13/expressions--13bccacf47680cb07969.luau) · [all provenance](../Snippets/13/expressions--13bccacf47680cb07969.provenance.json) — If-then-else expressions
- [Fence 6 — 4 lines](../Snippets/67/expressions--67d4864ee0ba52607d21.luau) · [all provenance](../Snippets/67/expressions--67d4864ee0ba52607d21.provenance.json) — Math library
- [Fence 7 — 5 lines](../Snippets/4b/expressions--4bd086be9723a0803a1e.luau) · [all provenance](../Snippets/4b/expressions--4bd086be9723a0803a1e.provenance.json) — Vector construction and member access
- [Fence 8 — 2 lines](../Snippets/3e/expressions--3eac17552088a4ee6e7f.luau) · [all provenance](../Snippets/3e/expressions--3eac17552088a4ee6e7f.provenance.json) — Color3 construction and member access
- [Fence 9 — 5 lines](../Snippets/b3/expressions--b34393d0a743306e72ac.luau) · [all provenance](../Snippets/b3/expressions--b34393d0a743306e72ac.provenance.json) — CFrame construction, member access, and operations
- [Fence 10 — 1 lines](../Snippets/33/expressions--33611be3cbbb60aa6feb.luau) · [all provenance](../Snippets/33/expressions--33611be3cbbb60aa6feb.provenance.json) — String concatenation
- [Fence 11 — 3 lines](../Snippets/89/expressions--896382fe2cc2cd9cff3a.luau) · [all provenance](../Snippets/89/expressions--896382fe2cc2cd9cff3a.provenance.json) — Local variables and multi-line expressions

### animation/graph-editor.md

[Read the containing document](../../Documents/animation/graph-editor.md) before combining or changing these fragments.

- [Fence 1 — 11 lines](../Snippets/19/graph-editor--19781cd08d2e35988ff5.luau) · [all provenance](../Snippets/19/graph-editor--19781cd08d2e35988ff5.provenance.json) — API integration

### art/characters/facial-animation/moods.md

[Read the containing document](../../Documents/art/characters/facial-animation/moods.md) before combining or changing these fragments.

- [Fence 1 — 13 lines](../Snippets/34/moods--3465cafc073106640e97.luau) · [all provenance](../Snippets/34/moods--3465cafc073106640e97.provenance.json) — Edit AnimationIds
- [Fence 2 — 7 lines](../Snippets/8f/moods--8fc07021903da81774a6.luau) · [all provenance](../Snippets/8f/moods--8fc07021903da81774a6.provenance.json) — Use the HumanoidDescription
- [Fence 3 — 13 lines](../Snippets/b2/moods--b23f99340acc5914df22.luau) · [all provenance](../Snippets/b2/moods--b23f99340acc5914df22.provenance.json) — Disable moods

### art/characters/manually-update-catalog-heads.md

[Read the containing document](../../Documents/art/characters/manually-update-catalog-heads.md) before combining or changing these fragments.

- [Fence 1 — 39 lines](../Snippets/aa/manually-update-catalog-heads--aab702846be46f357311.luau) · [all provenance](../Snippets/aa/manually-update-catalog-heads--aab702846be46f357311.provenance.json) — 1. Verify the catalog head asset fails validation

### avatar/in-experience-creation-makeup.md

[Read the containing document](../../Documents/avatar/in-experience-creation-makeup.md) before combining or changing these fragments.

- [Fence 1 — 21 lines](../Snippets/21/in-experience-creation-makeup--214f1edd3502d46e3e1d.luau) · [all provenance](../Snippets/21/in-experience-creation-makeup--214f1edd3502d46e3e1d.provenance.json) — Paint a makeup texture on the player's head
- [Fence 2 — 9 lines](../Snippets/5a/in-experience-creation-makeup--5a5ba374e5695f6b0a06.luau) · [all provenance](../Snippets/5a/in-experience-creation-makeup--5a5ba374e5695f6b0a06.provenance.json) — Move a texture between cage space and target space
- [Fence 3 — 87 lines](../Snippets/a8/in-experience-creation-makeup--a8eb102cb70eac48fc62.luau) · [all provenance](../Snippets/a8/in-experience-creation-makeup--a8eb102cb70eac48fc62.provenance.json) — Create the decal and submit for creation

### avatar/in-experience-creation.md

[Read the containing document](../../Documents/avatar/in-experience-creation.md) before combining or changing these fragments.

- [Fence 1 — 72 lines](../Snippets/d7/in-experience-creation--d772ed8955d0872ecf32.luau) · [all provenance](../Snippets/d7/in-experience-creation--d772ed8955d0872ecf32.provenance.json) — Implement editing APIs
- [Fence 2 — 58 lines](../Snippets/4f/in-experience-creation--4f93d20147f4e155433a.luau) · [all provenance](../Snippets/4f/in-experience-creation--4f93d20147f4e155433a.provenance.json) — Implement editing APIs
- [Fence 3 — 22 lines](../Snippets/0d/in-experience-creation--0dfef634c5fcf975e21c.luau) · [all provenance](../Snippets/0d/in-experience-creation--0dfef634c5fcf975e21c.provenance.json) — Implement editing APIs
- [Fence 4 — 29 lines](../Snippets/cd/in-experience-creation--cd337e953e69c8d12805.luau) · [all provenance](../Snippets/cd/in-experience-creation--cd337e953e69c8d12805.provenance.json) — Create creation prompt

### characters/appearance.md

[Read the containing document](../../Documents/characters/appearance.md) before combining or changing these fragments.

- [Fence 10 — 12 lines](../Snippets/b9/appearance--b9ead336d18ab2db9e95.luau) · [all provenance](../Snippets/b9/appearance--b9ead336d18ab2db9e95.provenance.json) — Apply HumanoidDescription

### characters/character-controller-library/custom-abilities.md

[Read the containing document](../../Documents/characters/character-controller-library/custom-abilities.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/f2/custom-abilities--f21e2dcf960d20cbdfb2.luau) · [all provenance](../Snippets/f2/custom-abilities--f21e2dcf960d20cbdfb2.provenance.json) — Ability module

### characters/character-controller-library/index.md

[Read the containing document](../../Documents/characters/character-controller-library/index.md) before combining or changing these fragments.

- [Fence 4 — 11 lines](../Snippets/1e/index--1e009b535d851f7bbe32.luau) · [all provenance](../Snippets/1e/index--1e009b535d851f7bbe32.provenance.json) — Conditions
- [Fence 5 — 22 lines](../Snippets/a9/index--a96825c07c26610f69a0.luau) · [all provenance](../Snippets/a9/index--a96825c07c26610f69a0.provenance.json) — Conflicts
- [Fence 6 — 11 lines](../Snippets/88/index--88ad01a5a8bf07bf6cef.luau) · [all provenance](../Snippets/88/index--88ad01a5a8bf07bf6cef.provenance.json) — Inputs
- [Fence 7 — 12 lines](../Snippets/9a/index--9a992e1668d38d31fe82.luau) · [all provenance](../Snippets/9a/index--9a992e1668d38d31fe82.provenance.json) — Inputs
- [Fence 8 — 10 lines](../Snippets/83/index--8319c357d1871230e2a9.luau) · [all provenance](../Snippets/83/index--8319c357d1871230e2a9.provenance.json) — Inputs

### characters/emotes.md

[Read the containing document](../../Documents/characters/emotes.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/ca/emotes--caa971f09fe4f8412297.luau) · [all provenance](../Snippets/ca/emotes--caa971f09fe4f8412297.provenance.json) — Open and close
- [Fence 2 — 18 lines](../Snippets/ce/emotes--cea236b917ec69dbf9b0.luau) · [all provenance](../Snippets/ce/emotes--cea236b917ec69dbf9b0.provenance.json) — Add and remove emotes
- [Fence 3 — 2 lines](../Snippets/9a/emotes--9ae196c3a3c7d4040e04.luau) · [all provenance](../Snippets/9a/emotes--9ae196c3a3c7d4040e04.provenance.json) — Disable
- [Fence 4 — 4 lines](../Snippets/f7/emotes--f7b01ddc541c8f494247.luau) · [all provenance](../Snippets/f7/emotes--f7b01ddc541c8f494247.provenance.json) — Play emotes

### reference/engine/classes/AnimationConstraint.md

[Read the containing document](../../Documents/reference/engine/classes/AnimationConstraint.md) before combining or changing these fragments.

- [Fence 1 — 12 lines](../Snippets/92/animationconstraint--92ad525babd318a645da.luau) · [all provenance](../Snippets/92/animationconstraint--92ad525babd318a645da.provenance.json) — Example: Procedural neck rotation

### reference/engine/classes/AvatarCreationService.md

[Read the containing document](../../Documents/reference/engine/classes/AvatarCreationService.md) before combining or changing these fragments.

- [Fence 1 — 12 lines](../Snippets/cd/avatarcreationservice--cd8e22097e85b4d13c83.luau) · [all provenance](../Snippets/cd/avatarcreationservice--cd8e22097e85b4d13c83.provenance.json) — AvatarCreationService:GetBatchTokenDetailsAsync
- [Fence 3 — 18 lines](../Snippets/8b/avatarcreationservice--8b228166deabdff79848.luau) · [all provenance](../Snippets/8b/avatarcreationservice--8b228166deabdff79848.provenance.json) — AvatarCreationService:PromptSelectAvatarGenerationImageAsync

### reference/engine/classes/AvatarEditorService.md

[Read the containing document](../../Documents/reference/engine/classes/AvatarEditorService.md) before combining or changing these fragments.

- [Fence 1 — 55 lines](../Snippets/ed/avatareditorservice--ede2822479cda2ce94b9.luau) · [all provenance](../Snippets/ed/avatareditorservice--ede2822479cda2ce94b9.provenance.json) — Item Details Response
- [Fence 2 — 39 lines](../Snippets/15/avatareditorservice--15133f816d98543ca30f.luau) · [all provenance](../Snippets/15/avatareditorservice--15133f816d98543ca30f.provenance.json) — AvatarEditorService:GetAvatarRulesAsync
- [Fence 3 — 10 lines](../Snippets/18/avatareditorservice--185caaf9ca5e78175786.luau) · [all provenance](../Snippets/18/avatareditorservice--185caaf9ca5e78175786.provenance.json) — AvatarEditorService:GetInventoryAsync
- [Fence 4 — 35 lines](../Snippets/cf/avatareditorservice--cf9a90f7ae7252ca6148.luau) · [all provenance](../Snippets/cf/avatareditorservice--cf9a90f7ae7252ca6148.provenance.json) — AvatarEditorService:GetOutfitDetailsAsync
- [Fence 5 — 7 lines](../Snippets/7d/avatareditorservice--7d6c1481b28c13cf248c.luau) · [all provenance](../Snippets/7d/avatareditorservice--7d6c1481b28c13cf248c.provenance.json) — AvatarEditorService:GetOutfitsAsync
- [Fence 6 — 26 lines](../Snippets/cc/avatareditorservice--cc6e9a52bc92f02ebaf5.luau) · [all provenance](../Snippets/cc/avatareditorservice--cc6e9a52bc92f02ebaf5.provenance.json) — AvatarEditorService:GetRecommendedAssetsAsync
- [Fence 7 — 34 lines](../Snippets/88/avatareditorservice--88b1ae8c9bbdb88951b5.luau) · [all provenance](../Snippets/88/avatareditorservice--88b1ae8c9bbdb88951b5.provenance.json) — AvatarEditorService:GetRecommendedBundlesAsync

### reference/engine/classes/BodyPartDescription.md

[Read the containing document](../../Documents/reference/engine/classes/BodyPartDescription.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/9a/bodypartdescription--9a5c7e26075ef1813ba8.luau) · [all provenance](../Snippets/9a/bodypartdescription--9a5c7e26075ef1813ba8.provenance.json) — Example

### reference/engine/classes/HumanoidDescription.md

[Read the containing document](../../Documents/reference/engine/classes/HumanoidDescription.md) before combining or changing these fragments.

- [Fence 1 — 9 lines](../Snippets/d4/humanoiddescription--d496784c76298ca1c22a.luau) · [all provenance](../Snippets/d4/humanoiddescription--d496784c76298ca1c22a.provenance.json) — Example
- [Fence 2 — 5 lines](../Snippets/73/humanoiddescription--730e655a76290b702b29.luau) · [all provenance](../Snippets/73/humanoiddescription--730e655a76290b702b29.provenance.json) — Example
- [Fence 3 — 7 lines](../Snippets/6e/humanoiddescription--6e88428c0a88db996c04.luau) · [all provenance](../Snippets/6e/humanoiddescription--6e88428c0a88db996c04.provenance.json) — Example
- [Fence 4 — 5 lines](../Snippets/ac/humanoiddescription--acb9e4fb0c212680cb61.luau) · [all provenance](../Snippets/ac/humanoiddescription--acb9e4fb0c212680cb61.provenance.json) — Example
- [Fence 5 — 7 lines](../Snippets/d3/humanoiddescription--d304cae48b799a194690.luau) · [all provenance](../Snippets/d3/humanoiddescription--d304cae48b799a194690.provenance.json) — Example
- [Fence 6 — 5 lines](../Snippets/73/humanoiddescription--730e655a76290b702b29.luau) · [all provenance](../Snippets/73/humanoiddescription--730e655a76290b702b29.provenance.json) — Example
- [Fence 7 — 6 lines](../Snippets/2d/humanoiddescription--2d7dae2693914840b2a2.luau) · [all provenance](../Snippets/2d/humanoiddescription--2d7dae2693914840b2a2.provenance.json) — Example
- [Fence 8 — 1 lines](../Snippets/2f/humanoiddescription--2f328b57e5ad7304c31a.luau) · [all provenance](../Snippets/2f/humanoiddescription--2f328b57e5ad7304c31a.provenance.json) — Example
- [Fence 9 — 5 lines](../Snippets/ac/humanoiddescription--acb9e4fb0c212680cb61.luau) · [all provenance](../Snippets/ac/humanoiddescription--acb9e4fb0c212680cb61.provenance.json) — Example
- [Fence 10 — 5 lines](../Snippets/73/humanoiddescription--730e655a76290b702b29.luau) · [all provenance](../Snippets/73/humanoiddescription--730e655a76290b702b29.provenance.json) — HumanoidDescription.EmotesChanged
- [Fence 11 — 8 lines](../Snippets/68/humanoiddescription--685590424ad9f88b0248.luau) · [all provenance](../Snippets/68/humanoiddescription--685590424ad9f88b0248.provenance.json) — Example
- [Fence 12 — 5 lines](../Snippets/ac/humanoiddescription--acb9e4fb0c212680cb61.luau) · [all provenance](../Snippets/ac/humanoiddescription--acb9e4fb0c212680cb61.provenance.json) — Example

### reference/engine/classes/WrapTextureTransfer.md

[Read the containing document](../../Documents/reference/engine/classes/WrapTextureTransfer.md) before combining or changing these fragments.

- [Fence 1 — 23 lines](../Snippets/42/wraptexturetransfer--4225372a8b44ce74d754.luau) · [all provenance](../Snippets/42/wraptexturetransfer--4225372a8b44ce74d754.provenance.json) — WrapTextureTransfer:PrepareProjectionMeshDataAsync

### reference/engine/datatypes/CatalogSearchParams.md

[Read the containing document](../../Documents/reference/engine/datatypes/CatalogSearchParams.md) before combining or changing these fragments.

- [Fence 1 — 11 lines](../Snippets/fa/catalogsearchparams--fae5dab877785f0c56f9.luau) · [all provenance](../Snippets/fa/catalogsearchparams--fae5dab877785f0c56f9.provenance.json) — CatalogSearchParams

### tutorials/use-case-tutorials/animation/play-character-animations.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/animation/play-character-animations.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/89/play-character-animations--89af045aa494f0c33490.luau) · [all provenance](../Snippets/89/play-character-animations--89af045aa494f0c33490.provenance.json) — Create script
- [Fence 2 — 17 lines](../Snippets/ce/play-character-animations--ce7531390ff4b6242768.luau) · [all provenance](../Snippets/ce/play-character-animations--ce7531390ff4b6242768.provenance.json) — Replace asset ID
- [Fence 3 — 26 lines](../Snippets/05/play-character-animations--05f3bfbbd6190440ba51.luau) · [all provenance](../Snippets/05/play-character-animations--05f3bfbbd6190440ba51.provenance.json) — Create script

## Related responsibilities

[All subjects](../README.md) · [Vectors transforms and mathematical data](02%20Vectors%20transforms%20and%20mathematical%20data.md) · [Camera viewports and cinematic framing](05%20Camera%20viewports%20and%20cinematic%20framing.md) · [VFX lighting and surface appearance](06%20VFX%20lighting%20and%20surface%20appearance.md)

