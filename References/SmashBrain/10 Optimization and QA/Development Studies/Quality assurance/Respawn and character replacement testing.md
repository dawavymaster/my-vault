---
title: "Respawn and character replacement testing"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Respawn and character replacement testing

Related: [Discipline index](INDEX.md) · [Cancellation matrix for temporary features](Cancellation%20matrix%20for%20temporary%20features.md) · [Test data and repeatable fixtures](Test%20data%20and%20repeatable%20fixtures.md) · [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md)

Respawn creates a boundary between an old character and a new one while the player identity continues. Tests should verify which state survives that boundary and which must be rebuilt. UI preferences may persist; attachments, motion callbacks and target references generally need a deliberate new ownership decision.

Studio testing and debugging tools support inspecting both runtime behavior and the values retained across transitions. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) [Debugging](https://create.roblox.com/docs/studio/debugging) The proposed test begins an ability, opens a relevant panel and then replaces the character through an approved path. Observe whether the new character inherits an old camera, sound, animation or restriction.

Repeat with a target respawning while another player still holds a reference to them. A stale object should not become an implicit reference to the new character just because the player name matches. Check delayed network results and cleanup after the old model is gone. Record expected persistent data separately from temporary combat state so the test does not accidentally require wiping legitimate progress. Use the approved locomotion as a reference after every replacement. Acceptance includes a stable second and third cycle, not only the first respawn, because repeated event subscriptions can make the initial test appear correct while later cycles duplicate actions.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
