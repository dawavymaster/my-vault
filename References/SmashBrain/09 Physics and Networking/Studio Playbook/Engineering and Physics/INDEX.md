---
title: Engineering and Physics Studio Playbook
tags: [studio-playbook, engineering, physics, claude, research]
date: 2026-10-17
status: researched-decision-guidance
implementation: false
---

# Engineering and Physics Studio Playbook

Use this route when a feature must feel responsive while remaining legal, recoverable and measurable. These five guides turn existing vault knowledge into engineering decisions and competency checks. They are original research proposals, not an audit of the running game. No place settings, scripts, persistent records or applications were changed for this work. Current official documentation was checked on 2026-10-18 UTC, which was still October 17 in the owner's local time.

## Pick the decision before loading more context

| Current question | First guide | Evidence expected before claiming success |
| --- | --- | --- |
| Who is allowed to commit this move or cancel it? | [Combat contracts](01%20Combat%20contracts%20and%20legal%20state%20transitions.md) | Transition traces, consequence counts and cancellation fixtures |
| Which side simulates this object, and what may a client claim? | [Networking and trust](02%20Network%20authority%20prediction%20and%20trust.md) | Actual authority mode, owner observations and both clients' outcomes |
| Should this motion use impulse, continuous force or a constraint? | [Physics decisions](03%20Gravity%20impulses%20constraints%20and%20responsive%20motion.md) | Unit calculation, assembly inspection and measured trajectory |
| Can retry, failure or rejoin duplicate or lose progress? | [Reliable data](04%20Reliable%20data%20and%20secure%20service%20boundaries.md) | Durable final records, revisions and controlled failure results |
| What caused the stutter, twitch, leak or disagreement? | [Debugging and performance](05%20Debugging%20performance%20and%20efficient%20evidence.md) | Reproduction, captures, one causal change and regression evidence |

Read the selected guide, its most relevant linked specialist note, and the current implementation. Expand retrieval only when a specific unanswered question demands it. The point is less repeated context and fewer blind changes, while preserving the same evidence standard. A giant prompt that loads unrelated archives is not the recommended workflow.

## Nonnegotiable project boundaries

The [owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) take precedence over historical move descriptions. Forced opponent relocation, rotation, drag, anchoring, stun, knockdown, input suppression and comparable control denial are G-only. Preserve the specifically approved punch slowdown with its very short tail; that narrow exception does not authorize broader or sustained denial. Preserve approved locomotion and Theme089/Inked Steel. R6 has rigid limbs; there are no invented knee or ankle joints. These engineering proposals do not authorize changing the live roster, move balance, gravity, network architecture or saved place.

Keep gameplay authority, physics simulation ownership and visual presentation ownership separate. A force that visibly moves an opponent can violate the control rule even if a developer labels it cosmetic. A client-owned assembly does not acquire permission to award damage. A beautiful recording does not establish multiplayer correctness.

## Compact Claude work order

For each requested change, return a short contract containing the player-visible behavior, authority owner, legal states, cancellation path and measurable acceptance conditions. Cite the focused vault sections used. Inspect current code before proposing a patch. Reuse existing services where their contracts fit. Make the smallest coherent change, then run the narrowest tests that could disprove its correctness. Expand testing when evidence exposes another risk. Report what was read, what was changed, what actually ran and what remains unverified.

Do not claim that this vault trains model weights or guarantees expert results. It provides retrieval, decision and verification scaffolding. The existing [engineering recipes](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/INDEX.md) include small offline-tested helpers; their evidence does not establish Roblox service, rendering or network behavior.

## Evidence and maintenance

[Source receipts](Records/sources.json) record current primary documentation and exact review scope. [Manifest](Records/manifest.json) records output hashes and counts. [Validation](Records/validation.json) checks local links and metadata only. All competency scenarios in this folder remain proposed until their own execution records exist. Subject specialists remain available through the existing [agent index](../../../14%20Studio%20Production/Agents/INDEX.md).

The networking guide adds a mode gate absent from an older classic-ownership note: inspect whether the actual project uses classic distributed physics or Roblox's documented server-authority architecture. This is a scope update, not a recommendation to migrate. Recheck current API availability and live settings before implementation.

Related: [Specialist agents](../../../14%20Studio%20Production/Agents/INDEX.md) · [Engineering recipes](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
