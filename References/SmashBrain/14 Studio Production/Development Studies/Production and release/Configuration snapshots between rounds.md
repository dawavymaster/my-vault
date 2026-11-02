---
title: "Configuration snapshots between rounds"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Configuration snapshots between rounds

Related: [Discipline index](INDEX.md) · [Configuration defaults and failed retrieval](Configuration%20defaults%20and%20failed%20retrieval.md) · [Rollback across code config and data](Rollback%20across%20code%20config%20and%20data.md) · [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md)

Live tuning can change the rules while a match is already in progress unless the application defines an adoption boundary. Decide which values may change immediately and which must remain stable for the current round. Combat timing, damage and reward interpretation need particularly clear version ownership so players in one exchange are judged consistently.

Roblox's config snapshots represent a point in time and require refresh to obtain updates. [Experience configs](https://create.roblox.com/docs/production/configs) A proposed SMASH implementation could adopt a validated snapshot at round start, associate it with the match and use the same approved values until the round ends. This is a design option, not a claim that ConfigService is already installed.

Test an update arriving before a round, during an active ability and during result calculation. Verify that the same match does not combine old costs with new rewards or old threat timing with new damage windows. Record the snapshot identifier or a suitable local version in diagnostics and analytics. Missing keys and malformed values need a deliberate fallback, not an implicit zero. Any rollout must preserve owner-approved combat rules, including G-only control effects. The acceptance condition is a coherent rule set per relevant state boundary, even when different servers adopt a change at different times.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Release annotations and observation windows](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Analytics%20and%20live%20operations/Release%20annotations%20and%20observation%20windows.md) — A metric needs the rule/configuration version actually used by its match.
<!-- /development:bridge -->
