---
title: "11 Physics movement and spatial contact"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 11 Physics movement and spatial contact

Read for spatial queries, movement examples, constraints and physical properties. A tutorial movement mechanic is not authorization to change approved locomotion or add control denial.

These are imported documentation fragments, not reviewed implementations. Separate cosmetic motion from authoritative contact; verify coordinate frames, ownership and cancellation with the actual rig and networking context.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

14 unique files are reachable through 14 source occurrences in 7 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### reference/engine/classes/Humanoid.md

[Read the containing document](../../Documents/reference/engine/classes/Humanoid.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/7e/humanoid--7ee72dd09770f9e57b7f.luau) · [all provenance](../Snippets/7e/humanoid--7ee72dd09770f9e57b7f.provenance.json) — Humanoid.FloorMaterial
- [Fence 2 — 1 lines](../Snippets/de/humanoid--dec945427cad5b356b36.luau) · [all provenance](../Snippets/de/humanoid--dec945427cad5b356b36.provenance.json) — Humanoid.HipHeight
- [Fence 3 — 1 lines](../Snippets/9e/humanoid--9e24fe1d47849a535435.luau) · [all provenance](../Snippets/9e/humanoid--9e24fe1d47849a535435.provenance.json) — Humanoid.HipHeight
- [Fence 4 — 1 lines](../Snippets/67/humanoid--677e54dcf15579d33724.luau) · [all provenance](../Snippets/67/humanoid--677e54dcf15579d33724.provenance.json) — Humanoid.WalkToPart
- [Fence 5 — 7 lines](../Snippets/f0/humanoid--f067f3f15373bfc78e45.luau) · [all provenance](../Snippets/f0/humanoid--f067f3f15373bfc78e45.provenance.json) — Humanoid:GetLimb
- [Fence 6 — 1 lines](../Snippets/07/humanoid--0727899c0ebb70bf4b56.luau) · [all provenance](../Snippets/07/humanoid--0727899c0ebb70bf4b56.provenance.json) — Humanoid:Move

### reference/engine/classes/Tool.md

[Read the containing document](../../Documents/reference/engine/classes/Tool.md) before combining or changing these fragments.

- [Fence 1 — 1 lines](../Snippets/36/tool--3663323496fb73f637d6.luau) · [all provenance](../Snippets/36/tool--3663323496fb73f637d6.provenance.json) — Tool.ToolTip
- [Fence 2 — 1 lines](../Snippets/59/tool--594cefd4711e94d82abc.luau) · [all provenance](../Snippets/59/tool--594cefd4711e94d82abc.provenance.json) — Tool.ToolTip
- [Fence 3 — 1 lines](../Snippets/b9/tool--b9daab0fbab96ae6049c.luau) · [all provenance](../Snippets/b9/tool--b9daab0fbab96ae6049c.provenance.json) — Tool.ToolTip

### reference/engine/classes/WorldRoot.md

[Read the containing document](../../Documents/reference/engine/classes/WorldRoot.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/db/worldroot--dbb625688f2ee7c423c0.luau) · [all provenance](../Snippets/db/worldroot--dbb625688f2ee7c423c0.provenance.json) — WorldRoot:BulkMoveTo

### reference/engine/datatypes/PhysicalProperties.md

[Read the containing document](../../Documents/reference/engine/datatypes/PhysicalProperties.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/2d/physicalproperties--2db06c6bcc023394ebf5.luau) · [all provenance](../Snippets/2d/physicalproperties--2db06c6bcc023394ebf5.provenance.json) — Weighting Behavior

### tutorials/use-case-tutorials/physics/create-elevators.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/physics/create-elevators.md) before combining or changing these fragments.

- [Fence 1 — 11 lines](../Snippets/e9/create-elevators--e96f6f9023fd76dfc057.luau) · [all provenance](../Snippets/e9/create-elevators--e96f6f9023fd76dfc057.provenance.json) — Script elevator movement

### tutorials/use-case-tutorials/physics/create-moving-objects.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/physics/create-moving-objects.md) before combining or changing these fragments.

- [Fence 1 — 13 lines](../Snippets/45/create-moving-objects--45fc42428fe98a4c8e2d.luau) · [all provenance](../Snippets/45/create-moving-objects--45fc42428fe98a4c8e2d.provenance.json) — Use ApplyImpulse

### tutorials/use-case-tutorials/physics/create-spinning-objects.md

[Read the containing document](../../Documents/tutorials/use-case-tutorials/physics/create-spinning-objects.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/b5/create-spinning-objects--b5a2d1576ac2d065ff7f.luau) · [all provenance](../Snippets/b5/create-spinning-objects--b5a2d1576ac2d065ff7f.provenance.json) — Use ApplyAngularImpulse

## Related responsibilities

[All subjects](../README.md) · [Vectors transforms and mathematical data](02%20Vectors%20transforms%20and%20mathematical%20data.md) · [Networking authority and security](09%20Networking%20authority%20and%20security.md)

