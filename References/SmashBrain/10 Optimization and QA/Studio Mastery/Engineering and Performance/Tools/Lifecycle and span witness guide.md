---
title: "Lifecycle and span witness guide"
date: 2026-10-25
tags: [smashbrain, engineering, executable-evidence, session008]
review_state: executed-offline-synthetic
---

# Lifecycle and span witness guide

The original Python witness has **25 passing test methods** across four groups. It uses invented resources, queued callbacks and time intervals. It does not connect to Roblox, operate Studio or Blender, play audio, measure a device or parse a real MicroProfiler dump.

## What ran

- Seven camera-ownership methods cover out-of-order release, return to a still-live owner, external replacement, stale sample rejection, duplicate release and copied state. One of these methods checks 90 valid three-owner begin/release schedules at seven external-replacement positions: 630 bounded synthetic runs inside one test method.
- Seven cleanup methods check invalidation before disposal, reverse order, continuation after one failure, duplicate close, late adoption, generation-safe pool release and re-entrant adoption. A negative control explicitly retains a resource after its disposer fails; closed intent is not reported as successful reclamation.
- Four deferred-lifetime methods distinguish explicit disconnection from source destruction for already queued callbacks, test a closed-activation guard, and preserve an unrelated listener.
- Seven span-accounting methods check nested exclusive attribution, parallel overlap, missing coverage, invalid hierarchy, invalid times and input preservation.

The independent camera oracle scans unmatched begin events since the most recent external replacement. This broadens bounded ordering coverage; it does not prove every possible engine schedule or live controller interaction.

## Execute the isolated diagnostic

Use an existing Python 3.12 interpreter from this directory:

```text
python -B -m unittest -v test_lifecycle_span_witness
python -B lifecycle_span_witness.py
```

The capture script writes the actual test output, witness and source hashes. Rerun only after a relevant code change or unresolved concern; do not increase apparent evidence by repeatedly executing unchanged tests.

## Deliberately broken variants

Five controlled copies were altered to introduce a stale camera restore, interrupted cleanup, dropped late resources, incorrect pending-event semantics or double-counted timing. The existing suite detected all five after reaching its full twenty-five methods. This is a separate five-check falsification audit, not 125 new unique tests or a guarantee that every possible defect is detected.

The [mutation audit](../Records/session008-mutation-audit.json) identifies each exact altered model, unchanged test copy and failing output. Everything under Records/session008-mutations is an intentionally broken negative control and must not be reused as production code.

## Deliberate limits

CameraOwner is a synchronous abstract registry of copied values. It does not contain Camera objects, Humanoid pointers, render bindings, camera blending or phase evaluation for resumed layers. A real controller needs a supported handoff with current gameplay ownership and valid subjects.

Scope owns synchronous cleanup callbacks only. It records disposal errors and continues other attempts. An asynchronous disposer needs a separate completion contract. The helper is not an untrusted-input API, an existing production library or a promise implementation.

DeferredSignal models the selected documented pending-callback disconnect-versus-destroy distinction. It does not emulate all engine event phases, script destruction, task scheduling or resumption behavior. Its source survives as a Python object solely to illustrate the chosen contract.

span_report accepts complete invented same-clock intervals with explicit ancestry. Inclusive totals, exclusive attribution, aggregate thread work and wall-time union have different meanings. The union is observed span coverage, not an end-to-end frame time or a measured performance improvement. A genuine trace importer must establish its own schema and clock semantics.

## Evidence and next step

The machine record identifies the actual interpreter, execution interval and SHA256 values for model, tests, output and witness. Existing saved evidence should remain associated with those exact code bytes.

A useful later implementation pilot would choose one real camera/lifecycle defect, inspect its existing owner, reproduce it in a disposable supported environment and capture intended-speed playback. No such platform pilot occurred here.

Related: [EP57 Temporary camera ownership must survive interrupted handoffs](../EP57%20Temporary%20camera%20ownership%20must%20survive%20interrupted%20handoffs.md), [EP59 Deferred callbacks can survive visual destruction](../EP59%20Deferred%20callbacks%20can%20survive%20visual%20destruction.md), [EP60 Cleanup must continue after one disposer fails](../EP60%20Cleanup%20must%20continue%20after%20one%20disposer%20fails.md), [EP61 Nested profiler spans are not additive frame costs](../EP61%20Nested%20profiler%20spans%20are%20not%20additive%20frame%20costs.md), [Diagnostic](../Records/session008-diagnostic.json), [Test output](../Records/session008-test-output.txt), [Witness](../Records/session008-witness.json), [INDEX](../INDEX.md)

