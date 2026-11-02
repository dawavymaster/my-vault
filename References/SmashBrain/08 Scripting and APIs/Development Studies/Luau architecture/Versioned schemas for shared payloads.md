---
title: "Versioned schemas for shared payloads"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Versioned schemas for shared payloads

## SMASH production guidance

A payload can remain syntactically valid while changing meaning. Renaming a hero identifier, interpreting a duration in different units, or adding a field that an old reader treats as authoritative can break mixed versions. Define schemas at service boundaries and make version handling deliberate. A schema should identify required fields, permitted optional fields, units and maximum work implied by the message.

For combat, keep wire intent smaller than internal action state. A client chooses an allowed command and aim information; it does not supply damage, rewards or a trusted target transform. Convert the validated wire form into an internal record once, then let downstream modules rely on that contract. Configuration schemas and persistent-profile schemas need separate version numbers because their migration lifetimes differ.

A likely failure appears when a client joins while a server is running an older deployment. An unsupported command should receive a bounded rejection or compatibility path, not crash a generic dispatcher. Optional fields must have safe meanings when absent; an absent permission field must never mean unrestricted access.

Validation should keep explicit fixtures for the currently supported and rejected schema versions. Add malformed nested tables, unknown enum strings, conflicting fields and partial data. Review the schema whenever a new move adapter requires an exception. If exceptions multiply, split the protocol into meaningful command variants rather than accepting arbitrary tables.

Basis: Luau supports unions and explicit record shapes. [Luau union and intersection types](https://luau.org/types/unions-and-intersections/). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Typed records for actors moves and outcomes](Typed%20records%20for%20actors%20moves%20and%20outcomes.md), [Immutable move configuration and runtime state](Immutable%20move%20configuration%20and%20runtime%20state.md), [Error boundaries that preserve useful failure information](Error%20boundaries%20that%20preserve%20useful%20failure%20information.md), [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)
