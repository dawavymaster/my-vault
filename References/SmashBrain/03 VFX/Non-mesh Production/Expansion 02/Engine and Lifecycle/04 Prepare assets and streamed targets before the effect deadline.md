---
title: "Prepare assets and streamed targets before the effect deadline"
date: 2026-10-16
tags: [vfx, non-mesh, streaming, preload, fallback, readiness]
status: researched-production-guidance
implementation: false
---

# Prepare assets and streamed targets before the effect deadline

## Evidence and distinct readiness states

A correctly timed effect can still appear late because its image is unavailable, its target is absent on one client, or its template has not been initialized. These are different problems with different remedies. This study proposes a readiness contract based on Roblox documentation. It contains no measured network conditions, engine preload test, permission test, or installed-game result. Its fallback policies are production recommendations to validate against the existing game's architecture.

The official [ContentProvider documentation source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ContentProvider.yaml) says content assets are fetched as needed regardless of instance streaming. It recommends preloading essential assets rather than the entire Workspace. PreloadAsync reports each asset's final status through its callback; individual failures do not make the method itself error. RequestQueueSize can rise and fall, so it is unsuitable as a straightforward loading percentage. The same source notes that preloaded invisible textures may later leave memory. A completed preload is therefore useful preparation, not a permanent promise of resident GPU resources.

Keep four states separate: definition ready, content ready, target ready, and event still relevant. A verified template with missing textures is not content-ready. A downloaded texture does not make an absent enemy attachment appear. A target returning after the attack ended does not make its old impact relevant again. A single boolean named Loaded hides these distinctions and encourages an agent to restart everything when only one requirement changes.

## Prepare the smallest useful working set

Build a dependency list from the chosen character and likely nearby opponents, not every reference collected in the vault. Include the visual definitions and content that the next playable interaction needs. Documentation and videos train the production process; they are not runtime game dependencies. Loading gigabytes of reference media into a game would misunderstand the purpose of the knowledge base. Preload decisions should derive from actual approved content and its presentation importance.

Classify dependencies into essential semantic cues and optional detail. A directional attack cue may need a modest, reliable fallback while a decorative smoke variation can be omitted. The fallback should itself be part of the prepared set. Depending on an untested default texture or another equally unavailable remote asset is not a genuine fallback. Write down what the player can still understand when each optional dependency is missing, then test that reduced representation independently.

Avoid delaying gameplay inside a visual event handler while waiting for assets. A request can be queued for preparation before the move becomes possible, but the actual presentation needs a deadline. If a nonessential texture finishes after the impact window, suppress the obsolete burst instead of emitting it at the current character location. A later persistent phase may still be eligible, provided the effect contract explicitly supports joining that phase. Preparation completion must check effect identity and current phase before it triggers anything visible.

## Observe content outcomes, not just function outcomes

Treat callback status as data. A protected call around PreloadAsync can catch scripting errors, but the absence of an exception does not establish that every image succeeded. Record requested content identifiers, final fetch statuses, and the selected fallback. Keep logs bounded and useful: a repeated missing asset should produce an actionable summary rather than thousands of duplicate warnings. Separate transient acquisition problems from invalid, inaccessible, or incorrectly referenced assets through subsequent investigation.

Do not bypass asset permissions or assume a local Studio preview grants another published experience access. A production receipt needs the actual experience context and asset ownership/permission verification when relevant. If an upload or permission action is outside the authorized task, report the concrete missing dependency and continue the work that does not require it. Research cannot silently convert a source image into a valid game asset, and a fabricated asset identifier is worse than a clearly labeled missing dependency.

An untested readiness sketch is: receive an approved effect event; compute its current semantic phase; resolve required target data; choose a ready presentation variant; commit only if the event remains relevant; otherwise record suppression. This order is deliberately different from waiting for every asset, then playing the event from its beginning. The latter creates convincing but false timing during lag. Keep an authoritative event time separate from the local time at which a texture finally becomes visible.

## Handle streaming as changing local knowledge

Roblox's [instance streaming documentation](https://create.roblox.com/docs/workspace/streaming) explains that a streamed-out instance is parented to nil rather than destroyed in the same sense as Destroy, and local-only property changes can be lost when it returns. Client-created instances also have streaming qualifications based on their ancestry. These details matter when an effect attaches beneath a server-created target or stores a long-lived reference. Do not assume either that every local effect is immune to streaming or that every removal signal means permanent destruction.

Define a target binding with a stable gameplay identity, current resolved instance, and presentation-specific timeout or expiry policy. If a short spark loses its target, cancel it. If a persistent approved aura loses visibility and returns while still active, rebuild only the appropriate current phase. Do not replay its opening explosion every time the target returns. Rebinding must distinguish the same gameplay actor from a new character spawned under a similar name; use the game's existing identity scheme rather than inventing one from display names.

For a beam, endpoint absence requires an explicit visual decision. Hiding the beam may be better than attaching it to the origin or the last arbitrary part found. A world-position fallback can be appropriate for a short approved projectile segment, but it should not imply that a moving target stayed still indefinitely. Surface-detail layers should follow the contact study's missing-hit policy. Make these decisions per effect family, because a persistent warning and a decorative residual have different obligations.

## Test the first use and the return path

Warm-cache previews often conceal readiness failures. Request tests for first use after joining, rapid character selection, target streaming out during a persistent effect, target return, camera teleport, respawn, and cancellation while preparation is pending. Artificially delaying the readiness provider in a controlled test can exercise the policy, but label such a test as a simulated condition. It is not a measured production network distribution. Do not claim cold-cache behavior from replaying an already visible texture in the same session.

Compare timestamps for request, readiness outcome, intended phase, actual birth, and suppression. The goal is not to force every request to render; it is to ensure rendered cues remain truthful and missing decoration degrades gracefully. A false delayed hit flash can confuse the player's understanding more than an omitted spark. For essential gameplay readability, escalate an inadequate fallback as a design issue rather than accepting invisibility as an optimization.

## Claude instructions and acceptance

Require a dependency table and a failure table before implementation. For each dependency, Claude must name the content owner, readiness observation, fallback, deadline, and consequence of absence. For each streamed target, it must name identity, rebind behavior, and expiry. Reject solutions that preload all Workspace, infer percentage from queue length, block an attack waiting for decoration, or replay expired bursts after a target returns. The final report should separate source-backed behavior, simulated readiness tests, and actual Studio observations. This note supplies the first category and proposed tests only.

## Related

- [Texture production contract](01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) establishes which exported image is expected.
- [Surface contact and missing hits](02%20Surface%20effects%20need%20contact%20frames%20and%20missing-hit%20policies.md) handles absent query geometry.
- [Approved intent replication](05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md) provides event identity and relevance.
- [Animation synchronization](06%20Synchronize%20R6%20attachment%20effects%20across%20animation%20and%20preview%20clocks.md) keeps readiness delays separate from animation time.
- [Earlier cancellation contract](../../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) rejects stale callbacks.
- [Forge editor and runtime contract](../../Engine%20and%20Lifecycle/07%20Verify%20Forge%20editor%20runtime%20and%20export%20as%20separate%20contracts.md) prevents editor availability from implying runtime readiness.
- [Directed beam recipe](../../Design%20Recipes/03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md) supplies an endpoint-loss case.
