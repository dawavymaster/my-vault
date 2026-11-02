---
title: "03 Instances events and lifecycle"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 03 Instances events and lifecycle

Read for object creation, events, attributes, ownership and cleanup. A small example may omit disconnection or repeated-use handling.

These are imported documentation fragments, not reviewed implementations. Identify the resource owner and cancellation path; test a destroyed object and repeated activation without changing live code.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

61 unique files are reachable through 62 source occurrences in 15 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### reference/engine/classes/BaseScript.md

[Read the containing document](../../Documents/reference/engine/classes/BaseScript.md) before combining or changing these fragments.

- [Fence 1 — 1 lines](../Snippets/de/basescript--dee9ab46ad7d0a360cf3.luau) · [all provenance](../Snippets/de/basescript--dee9ab46ad7d0a360cf3.provenance.json) — BaseScript.LinkedSource

### reference/engine/classes/CollectionService.md

[Read the containing document](../../Documents/reference/engine/classes/CollectionService.md) before combining or changing these fragments.

- [Fence 1 — 25 lines](../Snippets/95/collectionservice--95edf76ffbbc4e2c3804.luau) · [all provenance](../Snippets/95/collectionservice--95edf76ffbbc4e2c3804.provenance.json) — CollectionService:CreateCollection

### reference/engine/classes/DataModel.md

[Read the containing document](../../Documents/reference/engine/classes/DataModel.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/8f/datamodel--8fe8c08ac8d81e849d83.luau) · [all provenance](../Snippets/8f/datamodel--8fe8c08ac8d81e849d83.provenance.json) — DataModel.PrivateServerOwnerId
- [Fence 2 — 8 lines](../Snippets/91/datamodel--9173540c44fd727d1fcd.luau) · [all provenance](../Snippets/91/datamodel--9173540c44fd727d1fcd.provenance.json) — DataModel:GetJobsInfo
- [Fence 3 — 8 lines](../Snippets/81/datamodel--81241c020716114003f8.luau) · [all provenance](../Snippets/81/datamodel--81241c020716114003f8.provenance.json) — DataModel:GetJobsInfo
- [Fence 4 — 1 lines](../Snippets/3e/datamodel--3e6f6c5b44073871a2e6.luau) · [all provenance](../Snippets/3e/datamodel--3e6f6c5b44073871a2e6.provenance.json) — DataModel:IsGearTypeAllowed
- [Fence 5 — 3 lines](../Snippets/b9/datamodel--b9200d3cead6fd773fc0.luau) · [all provenance](../Snippets/b9/datamodel--b9200d3cead6fd773fc0.provenance.json) — DataModel:IsLoaded
- [Fence 6 — 1 lines](../Snippets/1e/datamodel--1e9f46d4a3831fef56ca.luau) · [all provenance](../Snippets/1e/datamodel--1e9f46d4a3831fef56ca.provenance.json) — DataModel.GraphicsQualityChangeRequest
- [Fence 7 — 3 lines](../Snippets/b9/datamodel--b9200d3cead6fd773fc0.luau) · [all provenance](../Snippets/b9/datamodel--b9200d3cead6fd773fc0.provenance.json) — DataModel.Loaded

### reference/engine/classes/Debris.md

[Read the containing document](../../Documents/reference/engine/classes/Debris.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/ac/debris--ac6a0450888a45c1cdc0.luau) · [all provenance](../Snippets/ac/debris--ac6a0450888a45c1cdc0.provenance.json) — Advantages
- [Fence 2 — 3 lines](../Snippets/05/debris--050258b7955515c9af06.luau) · [all provenance](../Snippets/05/debris--050258b7955515c9af06.provenance.json) — Advantages
- [Fence 3 — 1 lines](../Snippets/4d/debris--4dc1d6d16ed845478246.luau) · [all provenance](../Snippets/4d/debris--4dc1d6d16ed845478246.provenance.json) — Advantages
- [Fence 4 — 1 lines](../Snippets/9f/debris--9f1b8e6cf339ea5094e3.luau) · [all provenance](../Snippets/9f/debris--9f1b8e6cf339ea5094e3.provenance.json) — Advantages

### reference/engine/classes/Instance.md

[Read the containing document](../../Documents/reference/engine/classes/Instance.md) before combining or changing these fragments.

- [Fence 2 — 6 lines](../Snippets/ce/instance--cebf27543c027d564008.luau) · [all provenance](../Snippets/ce/instance--cebf27543c027d564008.provenance.json) — Object Replication
- [Fence 5 — 7 lines](../Snippets/fa/instance--fa154d407d56eb1e0a25.luau) · [all provenance](../Snippets/fa/instance--fa154d407d56eb1e0a25.provenance.json) — Instance:Destroy
- [Fence 11 — 4 lines](../Snippets/f0/instance--f040e9117031e3ba2d8d.luau) · [all provenance](../Snippets/f0/instance--f040e9117031e3ba2d8d.provenance.json) — Checking the Existence of an Object
- [Fence 12 — 6 lines](../Snippets/dd/instance--dd35d114ae68a711cf07.luau) · [all provenance](../Snippets/dd/instance--dd35d114ae68a711cf07.provenance.json) — Checking the Existence of an Object
- [Fence 13 — 6 lines](../Snippets/34/instance--34637f363d3ce79a61ef.luau) · [all provenance](../Snippets/34/instance--34637f363d3ce79a61ef.provenance.json) — Finding a Child Whose Name Matches a Property
- [Fence 14 — 3 lines](../Snippets/d6/instance--d62c5477b57d80a19f8e.luau) · [all provenance](../Snippets/d6/instance--d62c5477b57d80a19f8e.provenance.json) — Instance:FindFirstChildWhichIsA
- [Fence 16 — 7 lines](../Snippets/d2/instance--d2eecd74e846af7b2f99.luau) · [all provenance](../Snippets/d2/instance--d2eecd74e846af7b2f99.provenance.json) — Instance:GetAttribute
- [Fence 17 — 10 lines](../Snippets/60/instance--60f0ccd8a7960c52a6e3.luau) · [all provenance](../Snippets/60/instance--60f0ccd8a7960c52a6e3.provenance.json) — Instance:GetAttributeChangedSignal
- [Fence 18 — 9 lines](../Snippets/89/instance--89a828892a2a9632c3e3.luau) · [all provenance](../Snippets/89/instance--89a828892a2a9632c3e3.provenance.json) — Instance:GetAttributes
- [Fence 19 — 8 lines](../Snippets/72/instance--7294fa8af3c73afd453e.luau) · [all provenance](../Snippets/72/instance--7294fa8af3c73afd453e.provenance.json) — Instance:GetChildren
- [Fence 20 — 7 lines](../Snippets/f4/instance--f495c72a3d2150b8b6e2.luau) · [all provenance](../Snippets/f4/instance--f495c72a3d2150b8b6e2.provenance.json) — Instance:GetChildren
- [Fence 21 — 18 lines](../Snippets/09/instance--090b7646383b58e89076.luau) · [all provenance](../Snippets/09/instance--090b7646383b58e89076.provenance.json) — Selectors
- [Fence 22 — 13 lines](../Snippets/ef/instance--efe4f58642654aa8183c.luau) · [all provenance](../Snippets/ef/instance--efe4f58642654aa8183c.provenance.json) — Combinators
- [Fence 23 — 18 lines](../Snippets/4f/instance--4fd9f9425a66b70ebc3f.luau) · [all provenance](../Snippets/4f/instance--4fd9f9425a66b70ebc3f.provenance.json) — Pseudo-class selectors
- [Fence 24 — 4 lines](../Snippets/11/instance--11883ba9e5cb0f8fb939.luau) · [all provenance](../Snippets/11/instance--11883ba9e5cb0f8fb939.provenance.json) — Instance:SetAttribute
- [Fence 25 — 9 lines](../Snippets/6b/instance--6bb75292707c3c703469.luau) · [all provenance](../Snippets/6b/instance--6bb75292707c3c703469.provenance.json) — Instance.AttributeChanged

### reference/engine/classes/Object.md

[Read the containing document](../../Documents/reference/engine/classes/Object.md) before combining or changing these fragments.

- [Fence 1 — 13 lines](../Snippets/2a/object--2a16857defe9d656961d.luau) · [all provenance](../Snippets/2a/object--2a16857defe9d656961d.provenance.json) — Object:IsA

### reference/engine/classes/Workspace.md

[Read the containing document](../../Documents/reference/engine/classes/Workspace.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/e0/workspace--e0e9baca54d6ad3b6f64.luau) · [all provenance](../Snippets/e0/workspace--e0e9baca54d6ad3b6f64.provenance.json) — Workspace:BreakJoints
- [Fence 3 — 7 lines](../Snippets/87/workspace--87ad01751b99ff321d87.luau) · [all provenance](../Snippets/87/workspace--87ad01751b99ff321d87.provenance.json) — Workspace:JoinToOutsiders
- [Fence 4 — 6 lines](../Snippets/2c/workspace--2c30e87ca7c297f1b0eb.luau) · [all provenance](../Snippets/2c/workspace--2c30e87ca7c297f1b0eb.provenance.json) — Workspace:JoinToOutsiders

### reference/engine/datatypes/Collection.md

[Read the containing document](../../Documents/reference/engine/datatypes/Collection.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/96/collection--96e1418ca18701f95a16.luau) · [all provenance](../Snippets/96/collection--96e1418ca18701f95a16.provenance.json) — Callback Assignment Syntax
- [Fence 2 — 7 lines](../Snippets/94/collection--94cc65923b91931662e6.luau) · [all provenance](../Snippets/94/collection--94cc65923b91931662e6.provenance.json) — Callback Assignment Syntax
- [Fence 3 — 7 lines](../Snippets/72/collection--728d93e61dafd431b2cf.luau) · [all provenance](../Snippets/72/collection--728d93e61dafd431b2cf.provenance.json) — Core Members and Aliases
- [Fence 4 — 8 lines](../Snippets/2c/collection--2c8d6e373eec97eeceb8.luau) · [all provenance](../Snippets/2c/collection--2c8d6e373eec97eeceb8.provenance.json) — Event, Property, and Attribute Wrappers
- [Fence 5 — 8 lines](../Snippets/51/collection--5160c96e8bb366a288ae.luau) · [all provenance](../Snippets/51/collection--5160c96e8bb366a288ae.provenance.json) — Event, Property, and Attribute Wrappers
- [Fence 6 — 8 lines](../Snippets/6c/collection--6c3203e77aa38bb46e04.luau) · [all provenance](../Snippets/6c/collection--6c3203e77aa38bb46e04.provenance.json) — Event, Property, and Attribute Wrappers

### reference/engine/datatypes/Instance.md

[Read the containing document](../../Documents/reference/engine/datatypes/Instance.md) before combining or changing these fragments.

- [Fence 1 — 10 lines](../Snippets/cd/instance--cd02c6ffc649c18d0279.luau) · [all provenance](../Snippets/cd/instance--cd02c6ffc649c18d0279.provenance.json) — Instance.new

### reference/engine/datatypes/InstanceHandle.md

[Read the containing document](../../Documents/reference/engine/datatypes/InstanceHandle.md) before combining or changing these fragments.

- [Fence 1 — 15 lines](../Snippets/b6/instancehandle--b6344c192e22e0bf852b.luau) · [all provenance](../Snippets/b6/instancehandle--b6344c192e22e0bf852b.provenance.json) — InstanceHandle
- [Fence 2 — 7 lines](../Snippets/bb/instancehandle--bb87ed32e36540ac7de1.luau) · [all provenance](../Snippets/bb/instancehandle--bb87ed32e36540ac7de1.provenance.json) — Attributes
- [Fence 3 — 13 lines](../Snippets/e3/instancehandle--e38a9e1906a447e68bd3.luau) · [all provenance](../Snippets/e3/instancehandle--e38a9e1906a447e68bd3.provenance.json) — Attributes
- [Fence 4 — 4 lines](../Snippets/2c/instancehandle--2cb563f8992920814346.luau) · [all provenance](../Snippets/2c/instancehandle--2cb563f8992920814346.provenance.json) — Remote events
- [Fence 5 — 8 lines](../Snippets/c2/instancehandle--c2ecd04ac70c7dc275bb.luau) · [all provenance](../Snippets/c2/instancehandle--c2ecd04ac70c7dc275bb.provenance.json) — Remote events
- [Fence 6 — 9 lines](../Snippets/db/instancehandle--db9a3588f700c8cafd57.luau) · [all provenance](../Snippets/db/instancehandle--db9a3588f700c8cafd57.provenance.json) — Equality
- [Fence 7 — 8 lines](../Snippets/b7/instancehandle--b79ffad56cc72a50a0a4.luau) · [all provenance](../Snippets/b7/instancehandle--b79ffad56cc72a50a0a4.provenance.json) — InstanceHandle.new

### reference/engine/datatypes/RBXScriptConnection.md

[Read the containing document](../../Documents/reference/engine/datatypes/RBXScriptConnection.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/f5/rbxscriptconnection--f5940ad6d56ac39ca23b.luau) · [all provenance](../Snippets/f5/rbxscriptconnection--f5940ad6d56ac39ca23b.provenance.json) — RBXScriptConnection

### scripting/attributes.md

[Read the containing document](../../Documents/scripting/attributes.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/6f/attributes--6f993f91fb984db8130d.luau) · [all provenance](../Snippets/6f/attributes--6f993f91fb984db8130d.provenance.json) — Replication order
- [Fence 2 — 4 lines](../Snippets/4b/attributes--4b7c4d0f5391a010529b.luau) · [all provenance](../Snippets/4b/attributes--4b7c4d0f5391a010529b.provenance.json) — Replication order
- [Fence 3 — 1 lines](../Snippets/3a/attributes--3a323b85abebb5f3748f.luau) · [all provenance](../Snippets/3a/attributes--3a323b85abebb5f3748f.provenance.json) — Get objects
- [Fence 4 — 4 lines](../Snippets/1e/attributes--1e6a059292aa94cdfd8c.luau) · [all provenance](../Snippets/1e/attributes--1e6a059292aa94cdfd8c.provenance.json) — Get objects
- [Fence 5 — 4 lines](../Snippets/f8/attributes--f8bf9ef96a31aa78ab3f.luau) · [all provenance](../Snippets/f8/attributes--f8bf9ef96a31aa78ab3f.provenance.json) — Modify properties

### scripting/events/deferred.md

[Read the containing document](../../Documents/scripting/events/deferred.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/ba/deferred--bafcbb8197352a0d56ee.luau) · [all provenance](../Snippets/ba/deferred--bafcbb8197352a0d56ee.provenance.json) — Trigger and catch events mid-execution
- [Fence 2 — 4 lines](../Snippets/68/deferred--68a6bb407a0e299dacf9.luau) · [all provenance](../Snippets/68/deferred--68a6bb407a0e299dacf9.provenance.json) — Listen for the first occurrence of an event
- [Fence 3 — 8 lines](../Snippets/3c/deferred--3c8a8ced49b2900d9ac0.luau) · [all provenance](../Snippets/3c/deferred--3c8a8ced49b2900d9ac0.provenance.json) — Events that change ancestry or properties

### scripting/events/index.md

[Read the containing document](../../Documents/scripting/events/index.md) before combining or changing these fragments.

- [Fence 1 — 10 lines](../Snippets/db/index--db31751a834f8587e4b3.luau) · [all provenance](../Snippets/db/index--db31751a834f8587e4b3.provenance.json) — Connect functions to events
- [Fence 2 — 15 lines](../Snippets/78/index--78a004169c72931452f0.luau) · [all provenance](../Snippets/78/index--78a004169c72931452f0.provenance.json) — Connect functions to events
- [Fence 3 — 18 lines](../Snippets/5a/index--5ace8aeaf0e0ff746b4d.luau) · [all provenance](../Snippets/5a/index--5ace8aeaf0e0ff746b4d.provenance.json) — Disconnect functions from events
- [Fence 4 — 5 lines](../Snippets/8b/index--8ba085aff7623208f489.luau) · [all provenance](../Snippets/8b/index--8ba085aff7623208f489.provenance.json) — Wait for events to fire

### workspace/streaming/techniques.md

[Read the containing document](../../Documents/workspace/streaming/techniques.md) before combining or changing these fragments.

- [Fence 8 — 6 lines](../Snippets/bf/techniques--bf6b888a59f0c78bf9b0.luau) · [all provenance](../Snippets/bf/techniques--bf6b888a59f0c78bf9b0.provenance.json) — Instance property reads
- [Fence 11 — 11 lines](../Snippets/f8/techniques--f8c13236f2da48e5beb2.luau) · [all provenance](../Snippets/f8/techniques--f8c13236f2da48e5beb2.provenance.json) — Iteration over collections

## Related responsibilities

[All subjects](../README.md) · [Networking authority and security](09%20Networking%20authority%20and%20security.md) · [Profiling diagnostics scheduling and parallel work](14%20Profiling%20diagnostics%20scheduling%20and%20parallel%20work.md)

