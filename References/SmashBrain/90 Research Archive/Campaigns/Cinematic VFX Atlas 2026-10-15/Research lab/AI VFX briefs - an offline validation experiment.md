---
title: "AI VFX briefs - an offline validation experiment"
tags: [research, ai, vfx, experiment]
date: 2026-10-16
implementation_tested: false
---

# AI VFX briefs - an offline validation experiment

This experiment demonstrates one useful job AI can perform during VFX creation: turn a design intention into an explicit, machine-checkable brief, then expose contradictions before building an engine effect. It does not generate a finished visual, upload an asset, run Blender, or execute Roblox code. The supplied Python program and JSON example are reproducible offline research artifacts.

## The authored effect brief

The example describes a cosmetic palm effect with three layers: a commitment mark, a release accent and secondary motes. Each has a stable name, attachment name, coordinate space, emission time, lifetime, particle count and opacity samples. The whole effect has explicit seconds/studs units, a seed, a cleanup deadline and a declared particle budget. These choices are original exercise values, not recommended universal settings or Roblox engine limits.

The distinction between opacity and Roblox Transparency is deliberate. This brief uses opacity zero for invisible and one for opaque. A future adapter must convert it to the engine's transparency convention. Without an explicit convention, an AI can produce a technically plausible curve that fades in the wrong direction. The current validator checks only the brief; it does not implement that conversion or confirm any actual rendered state.

The particle count check sums declared bursts. It is a conservative bound for this simple finite-burst exercise, not an estimate of GPU cost. A few large overlapping particles can still be expensive, and a large count of tiny particles may present a different bottleneck. The official Roblox documentation describes screen coverage and overdraw as relevant costs. An eventual runtime experiment needs actual device measurements, concurrency and quality-level checks.

## What was actually tested

The repaired run passed twenty-two built-in cases: two accepted briefs and twenty deliberate invalid variants. An independent reviewer also reran sixty-one probes successfully. Invalid examples include an undeclared attachment, particles that outlive cleanup, out-of-order curve samples, a non-finite time, boolean and negative counts, excess declared particles, wrong units, gameplay mutation requests, an unbounded duration, missing final fade, duplicate layer names, an unsupported geometry type and an omitted coordinate space.

Each rejected variant records the relevant error message in the result JSON. This is more useful than a single success screenshot because it establishes that the checker recognizes specific failure classes. It still does not constitute an exhaustive schema, a security boundary or a proof that all malformed inputs are handled. Independent review caught an overflow on extremely large JSON integers and a floating-point boundary rejection. Both reproduced defects were repaired and retested. The comparison permits a documented one-billionth-of-a-second tolerance; a meaningful overrun still rejects. The original and post-fix reviews are retained.

The attachment declaration is only a name check. A future engine adapter must resolve that name against an actual rig, verify orientation and reject stale or missing instances. Similarly, a seed declaration does not establish deterministic engine particles. It merely makes the author's intended repeatability explicit. The eventual implementation must define which random choices are controlled and which remain engine-dependent.

## How to use this in AI authoring

Give the assistant a visual target, one effect responsibility per layer, explicit units and a constrained schema. Ask for the smallest editable brief that captures the intended phases. Validate it, inspect errors, and revise only the failing declarations. Do not let the assistant respond to a missing attachment by silently inventing an engine object or by moving the effect to the world origin.

After the brief is valid, build a separate adapter against verified installed APIs. Save its generated objects into an isolated test scene and keep a manifest of what it created. Render or capture fixed views against light and dark backgrounds. Compare normal-speed playback, not only a peak still. Ask the critique assistant to identify visible failures with timestamps and propose one controlled revision at a time.

The design review remains distinct from the structural checker. The code cannot determine whether the palm is readable, whether the effect feels energetic, whether the palette suits a hero or whether the gesture has weight. Those judgments require visual evidence and an explicit artistic objective. Passing the checker means only that the represented declarations satisfy this small contract.

## Project boundaries and next experiments

The brief permits no gameplay mutations, even if an effect is intended for G. Gameplay authority is outside this cosmetic experiment. Preserve the G-only stun/knockdown rule, approved locomotion and approved UI. Never interpret a generated instruction to anchor a target as a harmless visual implementation detail.

The next useful experiments are an engine adapter for one burst, an attachment-orientation witness scene, a reset-and-replay check, and a comparison of three shape/timing variants with the same camera and seed. Each should receive its own evidence status. Until those exist, describe this artifact accurately as an executed offline declaration validator, not as an AI-created production VFX system.


## Reproduce and inspect

- [ai_vfx_lab.py](Code/ai_vfx_lab.py)
- [ai-vfx-example-brief.json](Code/ai-vfx-example-brief.json)
- [ai-vfx-lab-results.json](Code/ai-vfx-lab-results.json)

Run the Python file with Python 3. It writes the example and results beside itself and exits nonzero if a case fails. No network or engine connection is used.

## Sources and connected studies

- [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) — current property conventions and performance cautions; the exercise budget is original.
- [Effect manifests with stable identifiers and explicit units](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md)
- [Offline lints for effect artifact readiness](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Offline%20lints%20for%20effect%20artifact%20readiness.md)
- [Parameter search with fixed cameras and controlled variants](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Parameter%20search%20with%20fixed%20cameras%20and%20controlled%20variants.md)
- [AI critique packets that separate observation from edits](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/AI%20critique%20packets%20that%20separate%20observation%20from%20edits.md)
- [Gesture reference and original reconstruction exercise](../../../../01%20Cutscenes/Cinematic%20Atlas/Visual%20studies/The%20Hex%20-%20graphic%20magic%20that%20follows%20a%20readable%20gesture.md)
- [Campaign home](../INDEX.md)

## Independent review records

[Original defects](../Records/ai-vfx-independent-review.json) · [Post-fix results](../Records/ai-vfx-independent-postfix-review.json) · [Reproducible probes](../Records/ai-vfx-independent-probes.py)
