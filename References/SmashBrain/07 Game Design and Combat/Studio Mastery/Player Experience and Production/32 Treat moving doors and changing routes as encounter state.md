---
title: "Treat moving doors and changing routes as encounter state"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment
implementation_tested: false
---
# Treat moving doors and changing routes as encounter state

## Primary anchor and inspected concept

Riot's Lotus account links its rotating and breakable doors to movement decisions and describes iterative greybox testing. The full article was read. The [official door concept](Records/References/Lotus-Door-Concept.jpg) was viewed at 1555×875: a vertical central slab sits within a circular floor assembly, surrounded by architectural framing, with a small greybox comparison inset. This is concept evidence, not observed runtime motion. [Primary account](https://playvalorant.com/en-gb/news/dev/lotus-unearthing-valorant-s-lost-city/).

## Original production problem

A door that changes a route is also changing the encounter. Treating it as an animated prop leaves important questions unanswered: who can start the transition, who can understand it, what happens to someone already crossing, and what information the transition gives another player. A compelling mechanical silhouette does not answer these questions by itself.

Define the route as a sequence of states: available, requested, moving, temporarily passable, settling and unavailable, using only states appropriate to the design. For each state, record traversal, line of sight, collision, interaction availability and presentation. These are proposed design fields, not assertions about Lotus or a Roblox API. If two fields change at different moments, explain the intended interval rather than assuming one animation marker resolves everything.

## A two-sided scenario table

Build a hypothetical moving gate between a courtyard and a flank route. Review an approaching player, a player already inside the opening, an opponent on the far side and a third observer outside the route. Each needs a meaningful prediction. A distant sound might indicate that something changed without revealing the exact actor; a nearby visual cue might communicate imminent closure. Decide the intended information explicitly.

Include simultaneous requests, a request during movement, a departing player, an interruption and a crowded crossing. The goal is to expose missing policy before implementation. Do not invent actual network behavior from a design sketch. Engineering must later confirm the delivered authority, timing, collision and cleanup contract in the current environment.

Compare a stable open route with the same route changing. Keep the rest of the encounter fixed so reviewers can identify what the transition contributes. Does it create a readable commitment, a useful alternative or an arbitrary delay? If the only interesting property is that it occasionally traps someone without warning, the mechanism may be producing frustration rather than tactical depth.

## Match the visual mechanism to the spatial change

The inspected concept suggests a useful authoring question: what volume does the visible mechanism imply it occupies? A rotating slab demands consideration of its swept space. A retracting barrier makes a different promise. The artwork cannot establish the final collision, but it can reveal where players may expect an obstruction or opening.

For an original SMASH proposal, show the gate from ordinary ground and approved flying viewpoints. Fliers may bypass a horizontal restriction or see a hidden transition earlier. That is a matchup design issue to study, not permission to remove existing flight. Likewise, a wide ability effect crossing the gate needs a clear visual and behavioral boundary; more particles cannot resolve contradictory obstruction rules.

Use separate acceptance records for the action, the mechanism and the information. A door can animate beautifully while closing too ambiguously to understand. It can behave correctly while its sound comes from the wrong side. It can communicate well in an empty scene but vanish beneath several simultaneous effects. Those are different repair paths.

## Failure signatures and review gates

- **Animation defines gameplay accidentally:** the route becomes available wherever the mesh happens to be. Specify intended state boundaries.
- **One-sided clarity:** the activator understands the change but another entrant cannot. Review both approaches.
- **Unspecified occupancy:** a player occupies the transition space and no policy exists. Resolve the design before claiming safety or fairness.
- **Informational overreach:** a cue reveals more location information than intended. Review observer knowledge, not just volume or brightness.
- **Stale-state evidence:** a still of the open gate is offered as proof of all transitions. Request the relevant delivered sequence.

A design packet passes when each selected scenario has an expected outcome and a visible evidence gap. Actual acceptance requires recorded transitions and current-game checks. No moving gate was created, animated or tested here.

**Claude prompt:** “Describe changing connectivity as encounter states. Include traversal, visibility, occupancy, simultaneous requests and each observer's knowledge. Match the visible mechanism to its spatial promise, preserve approved movement profiles and leave runtime claims untested until inspected.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Evaluate arena routes as opportunities with costs](13%20Evaluate%20arena%20routes%20as%20opportunities%20with%20costs.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Define what social presence is allowed to change](24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md), [Protect combat space while replacing blockout with finished art](31%20Protect%20combat%20space%20while%20replacing%20blockout%20with%20finished%20art.md), [Couple powerful positions to contestable encounter objectives](36%20Couple%20powerful%20positions%20to%20contestable%20encounter%20objectives.md)
