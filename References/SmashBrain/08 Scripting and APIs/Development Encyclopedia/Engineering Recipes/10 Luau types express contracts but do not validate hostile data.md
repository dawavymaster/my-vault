---
title: "10 Luau types express contracts but do not validate hostile data"
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# 10 Luau types express contracts but do not validate hostile data

## The distinction that prevents a common failure

A Luau type annotation helps the author and editor reason about code. It does not transform an untrusted remote payload into a safe runtime value. A parameter annotated as number may still need explicit runtime checks at a boundary, including finite-value and range checks. A cast asserting that an instance is a particular class is not evidence that the server should grant permission to use it.

For SMASH, types should express meaningful action states, not just reduce red underlines. Distinguish a requested move from an accepted server action, an authored cue from an executed cosmetic event, and a profile snapshot from a confirmed durable revision. These distinctions make it harder for a helper to accidentally pass unvalidated information into a privileged operation. The type system supports the design; it does not replace the validation and ownership rules.

## Current source finding

The Luau team’s general-release announcement describes a new type solver, project settings and a staged path for strict-mode users. It explicitly says the type system runs at edit time and records known migration issues. The official Luau type introduction describes a gradual structural type system and the available checking modes. A successful Lune execution in this pack is therefore not a claim that Studio's current strict analyzer accepted every module under the project's selected solver.

## Original contract patterns

Use a discriminated result for operations that can fail for expected reasons. A result such as ok with a validated value or rejected with a bounded reason lets callers handle both paths deliberately. Do not return nil sometimes, false elsewhere and a string error on another path unless the union is clear and every consumer handles it. For a stage preparation call, distinguish timeout, cancelled, missing asset and ready. These outcomes imply different player-facing recovery and diagnostic behavior.

Separate units in names and interfaces. A duration in seconds, an authored frame index and a normalized progress value are all numbers, but they are not interchangeable. Prefer fields such as durationSeconds and authoredFrame over a generic t. Document the reference frame rate and endpoint policy when converting authored data. Many twitchy or rushed sequences arise from a unit mismatch that ordinary numeric annotations cannot catch.

Keep immutable template configuration separate from mutable session state. An effect template describes color sequences, layer names and default timing. An activation stores owner, generation, source and expiry. If a runtime helper modifies the shared template to scale one effect, the next activation may inherit that change. A read-only convention, freeze where appropriate and explicit cloning policy can prevent this class of cross-session contamination, but they require tests and careful treatment of nested data.

## Narrow the unknown boundary

At a remote or serialized-file boundary, begin from unknown data and validate into a specific contract. Do not cast the entire incoming table through any merely to silence errors. Validate only the allowed fields, reject or explicitly ignore unknown fields, and create a fresh validated record. This also prevents retaining attacker-controlled nested structures in authoritative state. The implementation should have bounded work even for malformed input.

At an engine-instance boundary, check actual class, expected ancestry and current lifetime where those conditions matter. A Camera reference from an earlier character session may still have a valid type while belonging to the wrong owner. Types express shape and availability, while generation and session checks express time and authority. Use both rather than expecting one mechanism to solve every category of correctness.

## Migration without a broad rewrite

When a solver change reveals errors, classify them: genuine bug, missing annotation, ambiguous API usage, changed inference or possible tool defect. Preserve a small reproduction for the last case. Do not globally disable checking or add broad casts before understanding the category. Likewise, do not rewrite approved locomotion because a new solver prefers a different helper signature. A migration should preserve runtime behavior unless a separately justified defect is being repaired.

Start with small pure modules and public interfaces, then work inward. Add explicit exported types where they clarify ownership and expected results. Avoid excessively clever generic abstractions that obscure a simple effect lifecycle. The user needs reliable production behavior and understandable handoffs; a type-level puzzle is not automatically an improvement.

## Acceptance evidence

The six original modules in this pack execute under an existing Lune runtime, but no standalone static analyzer was run. Their strict directives and annotations are authoring intent, not an analyzer certificate. Before adopting in Studio, run Script Analysis under the project's actual solver and review diagnostics without hiding them. Then execute the engine adapters and their failure fixtures.

For a meaningful review, ask whether a future author can tell which data is trusted, which object owns mutation, whether a function yields and what cancellation means. Add examples of valid and invalid calls. Test boundary values and stale ownership separately from ordinary successful examples. The resulting contract should reduce accidental misuse while retaining explicit runtime checks wherever external input, engine state or asynchronous lifetime can invalidate assumptions.

## Sources evaluated

- [New type solver release](https://devforum.roblox.com/t/general-release-luau%E2%80%99s-new-type-solver/4084991)
- [Luau type introduction](https://luau.org/types/)
- [Runtime boundary validation](https://create.roblox.com/docs/scripting/security/client-server-boundary)

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Related: [Engineering index](INDEX.md) · [Secure ability requests and a measurable rejection budget](01%20Secure%20ability%20requests%20and%20a%20measurable%20rejection%20budget.md) · [Persistence retries that preserve intent and dirty revisions](02%20Persistence%20retries%20that%20preserve%20intent%20and%20dirty%20revisions.md) · [Effect pooling with generation-safe lifetimes](07%20Effect%20pooling%20with%20generation-safe%20lifetimes.md) · [Six reusable Luau helpers with explicit adoption limits](12%20Six%20reusable%20Luau%20helpers%20with%20explicit%20adoption%20limits.md) · [Versioned schemas for shared payloads](../../Development%20Studies/Luau%20architecture/Versioned%20schemas%20for%20shared%20payloads.md) · [INDEX](../../Development%20Studies/Luau%20architecture/INDEX.md)
