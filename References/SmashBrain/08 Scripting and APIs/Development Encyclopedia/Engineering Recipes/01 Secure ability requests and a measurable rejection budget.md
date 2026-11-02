---
title: "01 Secure ability requests and a measurable rejection budget"
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# 01 Secure ability requests and a measurable rejection budget

## The boundary being designed

A combat request is a proposal from a player, not a command to mutate the shared game. For SMASH, the proposed contract is a small action identifier, a sequence identifier and only the aim information required by that action. The server resolves hero ownership, equipped move, cooldown and target eligibility from its own current records. Do not accept an arbitrary damage value, an arbitrary effect asset, or a path to an instance that the server should alter. This is research guidance; the current game's handlers were not inspected or replaced during this pass.

The most useful question is not whether a remote has a debounce. Ask what maximum work a malformed packet can cause before rejection. An oversized list that triggers a character search, several raycasts and a formatted log is already costly even when the attack is ultimately rejected. Design the cheap rejection path first. Check the outer type, count permitted fields without recursively traversing unknown content, enforce string and collection bounds, and reject unsupported operation versions. Only then resolve server objects and evaluate spatial plausibility.

## Evidence and transport distinction

The official security guide requires server validation of client data and describes permission, structure, value and rate checks. The UnreliableRemoteEvents announcement by LittleWing1122 explicitly distinguishes unreliable, unordered cosmetic messages from reliable events. Its March 2025 update raises the documented payload limit to 1000 bytes; the original lower-limit paragraph remains visible below it. This is a concrete example of why the latest dated update must be read rather than copying the first old snippet. Neither transport choice proves that a request is authorized.

## Original integration proposal

Use three separate budgets: a low-cost intake budget, the authored ability cooldown and an effect fan-out budget. The first controls how much validation work a player can request. The second protects game rules. The third limits accepted actions that would ask many clients to create expensive presentation. These budgets have different units and should not be collapsed into one boolean named debounce. A legitimate player can legitimately exhaust a visual budget during a crowded fight while retaining valid input; the fallback might reduce decorative effects without cancelling the attack.

The accompanying TokenBucket module is deliberately smaller than a complete security layer. Construct one bucket per trusted identity, inject a server monotonic timestamp, and charge a positive authored cost. Remove the containing player entry when that player leaves. Never use the payload's user identifier or client clock to select or refill the bucket. The module rejects backwards time, nonfinite inputs, and a timestamp difference that overflows despite finite endpoints. A rejected difference changes neither the saved clock nor tokens. A finite positive refill that exceeds capacity saturates safely. Its returned permission means only that this budget allows the operation. Authorization, target validation and cooldown ownership remain external.

For example, create a three-token bucket refilling two tokens per second for a diagnostic command in an isolated fixture. Spend three at time zero, deny a fourth immediately, and allow one after half a second. Those numbers demonstrate arithmetic; they are not proposed production combat limits. Choose live capacities from accepted input rates, device variation and measured rejection cost. A malicious client should not be able to increase the capacity by reconnecting a UI or rebuilding its local controller.

## Abuse-resistant consequence design

Do not forward the original request directly to every client after a superficial type check. Construct a fresh accepted presentation record using approved effect identifiers, a server action ID, a bounded location and necessary timing. This prevents unknown payload fields from becoming unintended capabilities in a downstream effect helper. The receiving client should still reject unknown versions and tolerate absent streamed targets. Cosmetic transport failure must not determine health, rewards or persistent ownership.

An important SMASH-specific rule is that G owns the approved stun, knockdown and other control denial. A generic remote wrapper must not grant every accepted ability permission to anchor an opponent. Represent control permissions in the server action definition, and include a regression fixture where an X, C or V request carries a field named stun. The field should be rejected or ignored under an explicit schema, and the target should retain its authorized control behavior.

## Acceptance and failure investigation

Build a fixture matrix containing missing fields, wrong primitives, nonfinite numbers, stale sequence IDs, unknown heroes, dead actors, teammates where prohibited, implausible range, blocked paths and rapid repeated requests. For each row, record rejection category and whether expensive operations were reached. Avoid recording the full hostile payload. Use bounded reason codes and counters instead. Test plausible requests under simulated latency so security does not become a machine for rejecting normal players.

The offline bucket tests establish only arithmetic and contract handling. They do not establish remote delivery behavior, actual server load, exploit resistance of the existing game, or the fairness of a chosen tolerance. The engine acceptance step is a multi-client test with a server-owned action ledger and an observed count of authorized consequences. A pass requires no unintended health changes, no unauthorized control denial, bounded handler work and useful diagnostic reasons. A gate that silently drops every request is not correct merely because no unauthorized hit occurred.

## Sources evaluated

- [Security boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary)
- [UnreliableRemoteEvents announcement](https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155/)

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Pinned local API retrieval: [RemoteEvent](../Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteEvent.md) · [UnreliableRemoteEvent](../Official%20Roblox%20Reference/Documents/reference/engine/classes/UnreliableRemoteEvent.md). Imported source status does not imply runtime verification.

Related: [Engineering index](INDEX.md) · [Persistence retries that preserve intent and dirty revisions](02%20Persistence%20retries%20that%20preserve%20intent%20and%20dirty%20revisions.md) · [Effect pooling with generation-safe lifetimes](07%20Effect%20pooling%20with%20generation-safe%20lifetimes.md) · [Bounded observability that explains a bad cinematic](09%20Bounded%20observability%20that%20explains%20a%20bad%20cinematic.md) · [Six reusable Luau helpers with explicit adoption limits](12%20Six%20reusable%20Luau%20helpers%20with%20explicit%20adoption%20limits.md) · [Structural validation before expensive work](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Structural%20validation%20before%20expensive%20work.md) · [Rate limits that reflect operation cost](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Rate%20limits%20that%20reflect%20operation%20cost.md)
