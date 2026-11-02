---
title: "Cross discipline definition of done"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cross discipline definition of done

Related: [Discipline index](INDEX.md) · [Dependency ordering and readiness gates](Dependency%20ordering%20and%20readiness%20gates.md) · [Acceptance gates and owner handoff](Acceptance%20gates%20and%20owner%20handoff.md) · [Project constraints and evidence freshness](../../Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md)

A feature is not complete when only its most visible discipline is finished. For a hero ability, art, animation, VFX, sound, networking, UI feedback, cleanup, performance and documentation all contribute to the player result. Define completion around the interaction rather than a list of departments that each independently reported success.

Roblox's project overview includes assets, places, collaboration and testing as connected parts of development. [Projects](https://create.roblox.com/docs/projects) The proposed SMASH definition of done ties them to one scenario: the player initiates an approved action, the server resolves it, all relevant viewers understand the result, interruption is safe and resources return to their expected state.

Use a handoff table that identifies each discipline's input, output and acceptance evidence. A VFX artist needs the active danger interval; an animator needs the contact and cancellation rules; audio needs confirmation ownership; QA needs the expected outcome. Review conflicts before polishing details. If one dependency is still unavailable, state the partial status clearly. Preserve the owner's approved movement, UI and G-only control restrictions across all lanes. This definition prevents a high-quality isolated showcase from being mistaken for a finished game feature and gives the team a shared target that can be verified in the actual play loop.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
