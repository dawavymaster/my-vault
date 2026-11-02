---
title: "Compiling move definitions before play"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "authoring"]
status: research-study
implementation_tested: false
---

# Compiling move definitions before play

## Production failure

A designer changes a move from a projectile to a held beam. The definition retains projectile speed, loses its end condition, and still refers to a release marker that the new animation never emits. Every individual field looks plausible. The first playtest creates a beam that cannot terminate. Adding more runtime defaults conceals the authoring mistake and makes two clients produce different presentations.

This exercise concerns the boundary between an editable move description and an admitted runtime definition. Its goal is to reject impossible combinations before a character enters a match, while reporting errors in language an animator or VFX author can use. It is not a replacement for validating hostile player input.

## Source evidence

[Luau's union documentation](https://luau.org/types/unions-and-intersections/) explains how a literal tag can distinguish table variants and permit type refinement. That supports representing different move families explicitly. The compiler, diagnostics, and dependency contracts below are original SMASH production guidance; the language documentation does not supply a game-specific ability compiler.

## Original SMASH adaptation

Separate an authoring document from a compiled definition. Authoring can include readable seconds, names, comments, and editor references. Compilation resolves names, checks all dependencies, normalizes permitted units, and produces a stable revision. Runtime code consumes only an accepted compiled result. A failed compile leaves the last accepted revision identifiable; it must not silently combine old timing with new art.

Define move families with exclusive requirements. A projectile needs a travel policy and termination policy. A held beam needs a maximum lifetime, a cancellation path, and a sampling policy. A melee strike needs an active contact window and target eligibility rule. Shared fields such as cost and recovery remain shared, but a meaningless projectile speed on a melee definition is reported as an unexpected field rather than ignored.

Illustrative, untested Luau shape:

```lua
type Move =
    {kind: "Projectile", speed: number, lifetime: number}
    | {kind: "HeldBeam", maxHold: number, cancelPolicy: string}
    | {kind: "Strike", activeStart: number, activeEnd: number}
```

Types catch structural mistakes in trusted source. A runtime validator still handles imported JSON, editor attributes, stale modules, and non-finite numbers. Cross-field checks must reject an active end before its start, a zero-length required contact window, unsupported control effects, and a release marker absent from the accepted clip. Bounds should have units and rationale; a mystery maximum of one thousand is not an authoring contract.

## Concrete authoring exercise

Prepare three definitions that are individually valid, then introduce one defect into each: a renamed clip marker, an invalid variant field, and a cancellation that leaves a required effect alive. The compiler should produce a diagnostic path such as `IronBeam.release.marker`, expected condition, actual value, affected dependency revision, and proposed next inspection. Do not automatically invent a new animation marker or alter the move's identity to make the error disappear.

Give diagnostics stable codes so an automated report can group errors without parsing prose. Keep the explanation friendly: “Release marker is missing from clip revision 12” is better than “invalid value.” Display warnings separately from hard admission failures. A missing optional secondary spark may permit a declared fallback; a missing mechanical termination path must not.

Compile the same input twice and compare its canonical result. Sort unordered authoring collections before hashing and exclude volatile timestamps from identity. Record the compiler version separately. If a tool upgrade changes normalization, the report should distinguish a semantic move change from an output format change. Preserve the original editable document for correction.

## Adversarial checks and expected behavior

Try missing keys, unknown keys, duplicated identifiers, empty collections, negative times, infinity, and a dependency that exists under the wrong owner or rig. Test a valid R6 clip whose duration is shorter than the authored recovery. Also test a legitimate long anticipation: the compiler should not punish artistic pacing just because a sample move is faster.

A pass requires valid inputs to remain usable, invalid inputs to identify their exact cause, and no partial runtime registration after a failed compile. The fixture should demonstrate that a previous accepted revision stays intact without being mislabeled as the new one. Current combat controls, BZ1 locomotion, and flying characters remain outside this compiler exercise.

## Claude task prompt

“Inspect three current move definitions and derive their actual variants. Propose a small compiler with explicit units, dependency revisions, cross-field invariants, and actionable diagnostics. Show failing examples before implementation. Do not paper over missing art or change control permissions. Deliver an isolated fixture and report every untested engine assumption.”

Related: [Marker revision contract](08%20Animation%20marker%20contracts%20after%20clip%20revision.md) · [Resource reservations](01%20Two%20abilities%20spending%20the%20same%20resource.md) · [Index](INDEX.md).
