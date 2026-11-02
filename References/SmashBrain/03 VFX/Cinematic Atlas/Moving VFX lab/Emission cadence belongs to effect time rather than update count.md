---
title: "Emission cadence belongs to effect time rather than update count"
date: 2026-10-16
tags: [vfx, motion, trail, offline-experiment]
status: offline-tested-runtime-untested
---

# Emission cadence belongs to effect time rather than update count

The moving streak deposits a segment every 0.025 seconds, equivalent to forty scheduled births per second while emission is active. This is separate from the sixteen-cell export, whose samples are 0.075 seconds apart. It is also separate from the frequency at which a hypothetical controller receives updates. Confusing those clocks makes the density of an effect change when the update rate changes, even when the intended source motion and duration remain the same.

The independent audit constructs three synthetic update schedules: twenty-four hertz, sixty hertz and an irregular sequence with long gaps. A catch-up loop consumes every scheduled birth whose source timestamp has become due. All three schedules produce the exact same twenty-four identities and birth times. A deliberately naive alternative emits one record per update while the source interval is active. It produces fourteen, thirty-six and five births respectively. These numbers come from the stated synthetic schedules; they are not measurements of Roblox's rendering loop or ParticleEmitter internals.

Preserving the ledger does not remove delivery latency. The maximum recorded dispatch lateness is about 33.33 milliseconds for the twenty-four-hertz schedule, 8.33 milliseconds for sixty hertz and 195 milliseconds for the irregular schedule. The correct loop knows when a birth should have happened, but learns about overdue births only at the next update. Treating a matching total count as zero-latency execution would conceal the most important limitation of the test.

The analytic renderer can reconstruct an overdue segment at its correct age because it owns the complete formula and birth history. A production controller cannot assume that every engine API offers the same ability. Blindly emitting all overdue particles as newborns would preserve count while changing their ages, positions and cleanup times. In this experiment, records already older than their lifetime do not contribute pixels when the state is evaluated. An overdue short-lived segment can therefore appear in the ledger yet already be expired when the next image is evaluated. The test does not establish that a native Roblox emission call can backdate a particle's age or reproduce this reconstruction policy.

The practical design decision is to specify what happens when time advances by more than one emission interval. A future implementation might reconstruct only still-relevant marks, limit catch-up work, or intentionally reduce detail after a stall. Each policy trades temporal fidelity, cost and readability differently. The chosen behavior should preserve the move's important phase and should never replay an old impact as though it just occurred. Those policies need their own runtime tests; none was installed or benchmarked here.

For an AI-generated controller, request the source event clock, next birth identifier, dispatch clock and evaluated particle age as separate values. Include an irregular-update test and report both count agreement and lateness. Inspect whether expired records are skipped and whether repeated updates can duplicate an identifier. The present deterministic ledger makes these questions concrete without hiding them inside an impressive image. It also provides a clear boundary for later implementation: a stable offline schedule is useful evidence about authoring intent, while engine performance, network authority and actual playback remain untested.

Evidence: [Synthetic clocks and negative control](Artifacts/independent-audit.json) · [Audit source](Artifacts/cadence_audit.py)

Related: [Stopping travel does not erase every remaining segment](Stopping%20travel%20does%20not%20erase%20every%20remaining%20segment.md) · [Capture timestamps and playback clocks are different contracts](../Phase-preserving%20VFX%20lab/Capture%20timestamps%20and%20playback%20clocks%20are%20different%20contracts.md)
