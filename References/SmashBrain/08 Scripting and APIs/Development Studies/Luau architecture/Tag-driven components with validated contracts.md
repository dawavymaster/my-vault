---
title: "Tag-driven components with validated contracts"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Tag-driven components with validated contracts

## SMASH production guidance

Tags are convenient discovery labels, but a tag alone does not prove an object is ready to participate in a system. A combat prop might require an attachment, collision configuration and a destruction adapter; an AI spawn point might require a valid ground region and arena identifier. Define the contract beside the component binder and reject incomplete candidates with a focused diagnostic.

Use tags to identify a role, not to encode every transient state. A permanent navigation anchor can be tagged; a current attack target belongs in runtime state. If several systems bind the same object, each owns its connections and teardown. Avoid a central component manager that silently modifies unrelated art properties when merely discovering a tag.

A failure appears when cloned map content inherits a tag but lacks a referenced child. The binder attaches partially, then errors later during combat. Another occurs when a client-side tag is mistaken for server authorization. The authoritative service should discover and validate its own world state.

Validate the binder against a complete object, a missing attachment, an unexpected class, a duplicate bind, and removal during initialization. For streaming-aware client presentation, treat disappearance and reappearance as lifecycle changes. This does not authorize changing SMASH's all-loaded-map preference; it prepares robust component behavior if an approved future design needs it.

Basis: CollectionService supplies tag discovery and lifecycle signals. [CollectionService reference](https://create.roblox.com/docs/reference/engine/classes/CollectionService). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Event subscriptions with explicit ownership](Event%20subscriptions%20with%20explicit%20ownership.md), [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [Module contracts that isolate combat policy](Module%20contracts%20that%20isolate%20combat%20policy.md), [Modular kits and playable clearances](../../../14%20Studio%20Production/Knowledge/Concepts/Modular%20kits%20and%20playable%20clearances.md)
