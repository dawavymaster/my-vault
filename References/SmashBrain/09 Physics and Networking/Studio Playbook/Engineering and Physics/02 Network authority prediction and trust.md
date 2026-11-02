---
title: Network authority prediction and trust
tags: [studio-playbook, networking, authority, prediction, engineering]
date: 2026-10-17
status: researched-decision-guidance
implementation: false
---

# Network authority prediction and trust

## Establish the running architecture first

Three questions must have separate answers: who simulates an assembly, who authorizes gameplay consequences and who presents the local image. A smooth local character does not establish that its position is trustworthy. Conversely, keeping consequential decisions on the server does not require delaying every local sound until a round trip completes. Define the boundaries before tuning responsiveness.

Inspect the actual place's authority settings, current character controller, input path and simulation callbacks when implementation is authorized. This research did not inspect them. The existing [physics ownership note](../../Development%20Studies/Networking/Physics%20ownership%20and%20gameplay%20authority.md) remains useful for classic distributed ownership, but it should not be treated as a complete description of every current Roblox mode. Never switch a live project into a different authority architecture as an incidental fix for one move.

The current server-authority documentation describes `Workspace.AuthorityMode = Server`, with dependent replication, input, deferred-signal, fixed-simulation and streaming settings. Its model combines server truth with client prediction, rollback and resimulation. Shared simulation uses `BindToSimulation`; simulation-affecting inputs use InputActions. The documented `time()` behavior rewinds with fixed simulation in that mode, unlike local wall/elapsed clocks. Simulation state and presentation have separate execution requirements. This is a distinct architecture requiring a deliberate compatibility review. [Roblox server authority](https://create.roblox.com/docs/projects/server-authority).

## Classic ownership still needs a gameplay trust boundary

In classic distributed physics, Roblox can automatically assign nearby unanchored assemblies to clients. Anchored assemblies remain server-owned. Manual ownership changes are server operations, and anchoring or assembly changes can alter ownership behavior. Roblox warns that client-owned physics cannot be verified by the engine in the same way as server simulation, including client-originated touch reports. Making critical assemblies server-owned can introduce visible jitter, so it needs measurement. [Network ownership](https://create.roblox.com/docs/physics/network-ownership).

The production implication is to treat collision observations as evidence requiring context, not as damage authorization. A proposed hit should be evaluated against the server's action state, target eligibility, authored range and relevant obstruction policy. The security guide's weapon example permits bounded latency-aware reasoning rather than blindly equating a remote client's render position with server truth. Adopt tolerances through measured fairness tests, not a large radius that hides disagreements. [Security boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).

## Prediction should be reversible and recognizable

For a proposed responsive move, the client may immediately display a limited startup while awaiting acceptance. Give that presentation a correlation identity, a timeout and a rejection path. Accepted presentation should promote or reconcile the existing effect instead of cloning a second copy. Rejection should recover without awarding health changes or persistent rewards. Avoid predicting effects whose reversal is especially misleading, such as a definitive victory banner before the authoritative outcome.

In a replayed simulation architecture, evaluate whether a side effect can be emitted repeatedly when the same frame is simulated again. Audio playback, analytics submission, datastore writes and newly cloned particles require an explicit presentation or external-effect boundary. Merely moving code into a shared module does not make it deterministic or replay-safe. Use the official mode's restrictions and current API contracts, then design a small representative fixture before broader migration.

Keep action identity distinct from transport ordering. An older result can arrive after a newer snapshot. A single sequence counter is insufficient when respawn starts a new actor generation, and a timestamp alone cannot prove which input created an outcome. Design messages so a receiver can recognize obsolete generations, already-applied results and missing prerequisites. A bounded pending queue is preferable to retaining every unresolved message forever.

## Define the visual disagreement budget

A useful future test records input-to-local-start time, input-to-authoritative-acceptance time, correction magnitude and duplicate-effect count. These measurements answer different questions. For example, an instant local startup can coexist with a large correction a moment later. A single average ping value will not reveal whether players perceive that correction as unfair.

Choose tolerances from move scale and player readability. A narrow melee opening should not inherit the same historical-position allowance as a long-range spectacle without analysis. Decide which history is retained, its maximum age, its memory bound and which world geometry is eligible for any rewind reasoning. Do not claim a universal lag-compensation recipe from one successful test. When uncertainty cannot be resolved fairly, define the failure result instead of silently trusting whichever client speaks first.

Streaming creates another disagreement: an actor can be valid on the server but absent locally. Presentation must have a bounded fallback or graceful omission. An absent client-side target is not evidence that the authoritative hit never happened. Avoid indefinite `WaitForChild` chains inside a combat effect; cancellation and actor replacement still matter while waiting.

## Competency scenario: two clients disagree about contact

In an authorized multi-client fixture, arrange an attacker near the edge of the move's valid range while the target moves away. Introduce documented delay conditions and record both viewpoints plus the server action ledger. Repeat a valid hit, a clear miss, a blocked line and a target-generation replacement. Pass requires one permitted consequence per eligible action, no result on the replacement actor, no unsupported G-only control and an explainable decision in each case.

If only the attacker sees contact, separate rendering delay from hit-validation geometry. If both clients show different health after convergence, inspect authoritative result application and snapshot ordering. If the hit is always rejected under delay, the server may be safe but the tolerance or input design may still be unplayable. If one player teleports a client-owned prop and earns damage, the consequence boundary is trusting physical ownership too much.

## Competency scenario: an ownership boundary changes mid-move

Observe ownership before a movement ability, during any assembly modification and after cleanup. Include a welded prop, an anchored test object and actor removal. Pass requires that the selected simulation owner matches the intended policy at each relevant phase, no stale constraint remains, and an unsupported mutation fails safely. Capture results from the mover and an observer because local smoothness can hide remote jitter.

Do not repeat `SetNetworkOwner` every frame to suppress symptoms without identifying the transition that changed the assembly. Do not equate server ownership with permission to apply opponent forces on non-G moves. Use the [physics guide](03%20Gravity%20impulses%20constraints%20and%20responsive%20motion.md) for API execution constraints and units; it cannot replace runtime ownership evidence.

## Compact Claude decision record

Require Claude to name the observed authority mode, simulation owner, consequence owner, clock domain, prediction policy, correction policy and cancellation behavior. Any unknown should remain explicitly unknown until inspected. Link a focused existing note for each unresolved boundary instead of loading every networking page. Finish with evidence from both clients and the server, or state precisely why that evidence is unavailable. No networking or engine fixtures were executed for this guide.

Related: [Index](INDEX.md) · [Combat contracts](01%20Combat%20contracts%20and%20legal%20state%20transitions.md) · [Prediction reconciliation](../../Development%20Studies/Networking/Prediction%20that%20can%20be%20corrected%20without%20duplicate%20effects.md) · [Actor generations](../../Development%20Studies/Networking/Actor%20generations%20prevent%20stale%20network%20actions.md) · [Clock domains](../../Development%20Studies/Networking/Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md) · [Networking specialist](../../../14%20Studio%20Production/Agents/Multiplayer%20Networking%20Specialist.md).
