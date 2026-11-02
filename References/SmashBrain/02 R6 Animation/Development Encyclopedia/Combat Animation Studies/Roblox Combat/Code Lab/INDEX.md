---
title: "Offline phase and support trace checks"
date: 2026-10-17
tags: [r6, animation, offline-code, support, evidence]
status: synthetic-numeric-tests-passed
implementation: false
native_tested: false
---

# Offline phase and support trace checks

These two Python helpers inspect supplied numbers. They do not animate a rig, estimate motion from video, modify a game, or award visual acceptance. Their test fixtures are deliberately synthetic. No reported distance is a measurement of Janxt, Tze, Heroes Battlegrounds, or SMASH Universe.

## Why these helpers are new

The earlier [support and contact experiment](../../../../Cinematic%20Atlas/Support%20and%20contact%20lab/Artifacts/session05_support_lab.py) creates a fixed-length articulated Blender IK specimen and compares world-fixed targets against root-following targets. It is not a classic R6 rig and is not a validator for arbitrary supplied traces. Do not run that scene-authoring script inside an unsaved working scene.

The earlier [phase-preserving VFX experiment](../../../../../03%20VFX/Cinematic%20Atlas/Phase-preserving%20VFX%20lab/Artifacts/phase_lab.py) compares sampling schedules and effect envelopes. It does not validate a combat source-time phase ledger. The additions here close those narrower data-validation gaps without duplicating either scene or renderer.

## Helper 1: source-time phase ledger

[phase_ledger.py](phase_ledger.py) accepts one source identity, its duration in seconds, a reviewed window, ordered phases, a declared maximum sample gap, and supplied sample timestamps. Phases must cover the window without overlaps or unlabelled gaps. Samples must be finite, strictly increasing, and inside that window. The validator never sorts bad data into an apparently valid order.

Phase intervals are start-inclusive and end-exclusive. Only the final phase also includes its final endpoint. Thus a shared boundary sample belongs to the later phase and is never counted twice. The report flags gaps larger than the declared allowance, including unobserved window edges, and phases with fewer than two samples. Two samples are a modest bookkeeping requirement, not enough evidence to certify an action.

Use actual decoded source timestamps when analyzing a saved video. Do not substitute a contact-sheet column index, a changed playback rate, or an assumed frame rate for those times. If a scene contains an editorial cut, make separate continuous-shot ledgers; the helper cannot detect cuts. For an authored scene, label the source as that scene revision and state its frame origin and frame rate in the accompanying receipt. A ledger's semantic labels remain the animator's claims, not machine-verified facts.

Run from this folder with the existing Python executable:

    python phase_ledger.py Examples/phase-example.json

The [positive fixture](Examples/phase-example.json) has three phases and eleven samples. The [sparse negative fixture](Examples/sparse-ledger-negative.json) has the same declared phases but only the window endpoints. It must not be reported as sufficient coverage. The [missing-time fixture](Examples/missing-time-negative.json) must be rejected as invalid input.

## Helper 2: support-witness displacement

[support_witness.py](support_witness.py) expects a witness point in world coordinates, plus the support origin and three positive local basis axes expressed in that same world coordinate system. At each supported sample, it subtracts the support origin and takes dot products with those axes. This converts the witness into the support's rigid local frame.

The basis must be orthonormal and right-handed. Scale, shear, and reflection are rejected. Supply a rigid support frame in the same units as the point; do not mix a camera-space point with a world-space platform. A translating and rotating platform can carry a perfectly stable local witness while that witness travels a long world-space distance.

Each consecutive supported interval has a contact epoch ID. Replanting after airborne, transfer, sliding, or released intervals requires a new epoch, even if the foot returns to the same platform. Changing the support object also requires a new epoch. This prevents a later plant from being compared to the wrong anchor. The first supported sample is the local anchor for that epoch, so the tool measures drift relative to that initial point; it does not prove that the anchor was correctly placed on the surface.

Non-support states are excluded from the drift calculation. A witness position may be omitted for those states, but their timestamps remain mandatory and finite. If a position is supplied, it must still be valid. Deliberate sliding is not awarded a planting score. Missing or reversed times are errors; a large positive time gap makes the overall result inconclusive. One supported sample or no supported intervals is also inconclusive.

Run the contrasting synthetic cases:

    python support_witness.py Examples/moving-platform-example.json
    python support_witness.py Examples/local-slip-negative.json

The [moving-platform fixture](Examples/moving-platform-example.json) changes both position and orientation, then includes airborne/released samples and a new plant. Both plants have zero sampled local displacement. The [negative fixture](Examples/local-slip-negative.json) holds the witness fixed in world space while its support moves: its local displacement is 0.2 synthetic units, exceeding the fixture's proposed 0.02 allowance. Those values are test data, not recommended Roblox tolerances.

## Supplying data without live-game edits

An animator can sample an already saved offline authoring scene, or use an existing numeric export. Choose a fixed witness point on the actual rigid leg geometry, record its world position at each evaluated source time, and record the support frame at the same time. A Blender read-only export can evaluate those transforms without changing keys or publishing anything. This package does not perform that export; the animator supplies the JSON.

Record the scene revision, witness definition, unit scale, support identity, coordinate convention, and sampling method beside the trace. A screenshot alone cannot provide calibrated three-dimensional positions. Never invent numeric coordinates from a perspective image and present them as measured foot motion. If only video is available, keep the qualitative visual study and source-time ledger; leave three-dimensional drift unmeasured.

Select the contact states and proposed tolerance before examining the result. A legitimate rigid-leg pivot needs a deliberate witness near its actual pivot region; a whole sole cannot remain fixed while every corner rotates. Keep the support story consistent with the pose and the real R6 hierarchy.

## Results and interpretation

Thirty synthetic unit tests passed; see [test-results.json](test-results.json). The [tests](test_numeric_helpers.py) cover translation and rotation, wrong world-fixed contact, release/replant, support changes, scale/reflection rejection, missing/NaN timestamps, repeated/reversed timestamps, time gaps, and finite inputs that overflow arithmetic. CLI examples have separate [receipts](cli-results.json).

Exit code 0 means the declared numeric checks passed, 1 means insufficient coverage, an inconclusive trace, or measured drift above the proposed allowance, and 2 means invalid input. Every successful report still sets visual acceptance to false. A quiet point can coexist with a twisted torso, penetrating leg, impossible reach, bad foot orientation, or poor rhythm. Effects-off viewing, normal-speed playback, and authorized destination tests remain necessary.

## Related

- [Roblox Combat visual studies](../INDEX.md)
- [Production Lab punch exercise](../../Production%20Lab/01%20Build%20an%20R6%20punch%20from%20support%20through%20recovery.md)
- [Production Lab kick exercise](../../Production%20Lab/02%20Design%20rigid-leg%20R6%20kicks%20without%20imaginary%20knees.md)
- [Production Lab evidence audit](../../Production%20Lab/04%20Audit%20R6%20combat%20animation%20with%20reproducible%20evidence.md)
- [R6 contact reachability](../../../Animation%20Research/09%20Evaluate%20R6%20contact%20reachability%20before%20adding%20IK.md)

