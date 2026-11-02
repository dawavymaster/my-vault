---
title: "Luau architecture development research"
tags: [index, development, engineering]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Luau architecture

These notes answer distinct production questions for SMASH Universe. They are researched guidance, not installed changes. Follow current owner rules, inspect current scripts before any future implementation, and preserve only-G stun/knockdown, approved locomotion and the Theme089/Inked Steel UI. Proposed validation scenarios have not been run.

## Define the system boundary

Start here before splitting or adding services. These notes distinguish trust, data shape and startup ownership.

- [Module contracts that isolate combat policy](Module%20contracts%20that%20isolate%20combat%20policy.md)
- [Typed records for actors moves and outcomes](Typed%20records%20for%20actors%20moves%20and%20outcomes.md)
- [Boot order without require cycles](Boot%20order%20without%20require%20cycles.md)
- [Versioned schemas for shared payloads](Versioned%20schemas%20for%20shared%20payloads.md)

## Own state and lifetime

Use this route when interruption, respawn or overlapping actions leave incorrect state.

- [State machines for legal combat transitions](State%20machines%20for%20legal%20combat%20transitions.md)
- [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md)
- [Cancellation tokens across yielding operations](Cancellation%20tokens%20across%20yielding%20operations.md)
- [Movement ownership leases across combat systems](Movement%20ownership%20leases%20across%20combat%20systems.md)
- [Event subscriptions with explicit ownership](Event%20subscriptions%20with%20explicit%20ownership.md)
- [Result events after authoritative mutation](Result%20events%20after%20authoritative%20mutation.md)

## Keep policy inspectable

These notes make approved rules reproducible without building a second game in the tests.

- [Immutable move configuration and runtime state](Immutable%20move%20configuration%20and%20runtime%20state.md)
- [Pure policy functions for roster and reward rules](Pure%20policy%20functions%20for%20roster%20and%20reward%20rules.md)
- [Deterministic randomness for reproducible investigations](Deterministic%20randomness%20for%20reproducible%20investigations.md)
- [Test seams that exercise policy without cloning the game](Test%20seams%20that%20exercise%20policy%20without%20cloning%20the%20game.md)

## Control cost and failure

Measure the actual bottleneck and choose a bounded response before adding optimization complexity.

- [Error boundaries that preserve useful failure information](Error%20boundaries%20that%20preserve%20useful%20failure%20information.md)
- [Bounded work queues for expensive operations](Bounded%20work%20queues%20for%20expensive%20operations.md)
- [Tag-driven components with validated contracts](Tag-driven%20components%20with%20validated%20contracts.md)
- [Profiling by production decision rather than whole script](Profiling%20by%20production%20decision%20rather%20than%20whole%20script.md)
- [Allocation discipline in repeated combat loops](Allocation%20discipline%20in%20repeated%20combat%20loops.md)
- [When parallel Luau is worth the coordination cost](When%20parallel%20Luau%20is%20worth%20the%20coordination%20cost.md)

## Evidence boundary

Official source links in each note establish narrowly stated platform capabilities. The proposed architecture, failure analysis and validation scenarios are original SMASH applications. Existing game notes supply dated context and must be compared with current scripts before implementation. No new runtime passes, service transactions, downloads or game changes are claimed.

Primary references used in this discipline: [Humanoid reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MoveTo), [ModuleScript reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript), [Parallel Luau](https://create.roblox.com/docs/scripting/multithreading), [Luau performance](https://luau.org/performance), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [Luau type refinements](https://luau.org/types/type-refinements/), [Luau table types](https://luau.org/types/tables/), [CollectionService reference](https://create.roblox.com/docs/reference/engine/classes/CollectionService), [Task library](https://create.roblox.com/docs/reference/engine/libraries/task), [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes), [Luau type system](https://luau.org/types/), [Luau union and intersection types](https://luau.org/types/unions-and-intersections/).

Related: [Development research](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Production pipeline and constraints](../../../14%20Studio%20Production/Knowledge/Topics/Production%20pipeline%20and%20constraints.md)

<!-- development:specialist -->
## Specialist and cross-discipline work

[Luau Architecture Specialist](../../../14%20Studio%20Production/Agents/Luau%20Architecture%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->
