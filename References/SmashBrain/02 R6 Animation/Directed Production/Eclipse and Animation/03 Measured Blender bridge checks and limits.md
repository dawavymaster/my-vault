---
title: "Measured Blender bridge checks and limits"
tags: [research, eclipse, animation, r6, directed-production]
date: 2026-10-19
status: researched-guidance
---

# Measured Blender bridge checks and limits

Related: [Animation index](INDEX.md) · [Directed production](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Existing plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Actual execution

An isolated Blender 4.4.3 background process loaded only the reviewed transforms module from creator commit 7a55be9f5cd29d6279c1fd65e05ae5777ee18c41. It did not install the add-on, register its UI, start its transport, access a connection token or modify the user's open scene. The result is **22 passing checks out of 24**, with two exact-boundary camera cases failing. This is a narrow executable experiment, not plugin mastery or a Studio round trip.

The full machine-readable observations are in [bridge-witness-results.json](Evidence/bridge-witness-results.json); the reproducible harness is [bridge_witness.py](Evidence/bridge_witness.py). The preserved module and manifest make the tested revision explicit. [Upstream transforms](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/transforms.py).

## Results that affect production

Axis/unit round trips at scale factors 0.1, 1 and 3.5 retained the test matrix within a maximum error of 2.39e-7. Rigid pack/unpack error was below 4.85e-7. The tested translation mapping was Blender X to X, Y to negative Z and Z to Y. The pack function reconstructs a rigid rotation; scale is a separate channel in the source's sampling logic. Therefore a test that checks only packed matrices cannot establish scale-animation parity.

Explicit bone mapping and stored track IDs resolved a deliberately ambiguous normalized name. Invalid short and nonfinite matrices were rejected. Orthographic cameras, shifted lenses and an out-of-range FOV request were rejected. These rejections are useful constraints for planning compatible scenes, not defects to bypass.

The rigid-fit test used a source triangle and a target triangle twice its size. It reported scale 2 while retaining unit scale in the alignment matrix; residual error remained about 0.6667 in the test units. A reported scale estimate is not an automatic retargeting solution. Check rig dimensions and the chosen units before trusting an attractive initial pose.

## The two failures

Setting a vertical FOV of exactly 1 degree produced an evaluated angle of 0.9999999700 degrees. Setting exactly 120 produced 120.0000008906. Both were rejected by the strict inclusive-range check after floating-point evaluation. Interior values 1.01, 35, 70 and 119.99 passed. The source was not patched.

For production tests, stay slightly inside those extremes unless a later verified version addresses the tolerance. Most ordinary cinematic framing does not need either endpoint. If an extreme lens is artistically required, preserve the failing case and compare the target editor rather than silently clamping it and claiming parity. The result is specific to this Blender version, scene settings and source revision; other versions may evaluate differently.

## What remains untested

The first test did not exercise action creation. A later receiver experiment below covers a narrow synthetic case; neither experiment proves full constraint serialization, IK behavior after import, arbitrary multi-turn motion, animated nonuniform scale, camera path export, event delivery or network transport. The native Studio screenshot capture repeatedly timed out, so the installed Eclipse build and its current controls remain unverified.

The next authorized production witness should include a real R6 rig, a held foot, a prop handoff, a 179-to-181-degree torso crossing, a full spin sampled densely enough to preserve intent, and a camera with measured framing. Record matched times on both sides and inspect normal-speed exported motion. Keep the result separate from this function-level report so that a later successful transfer does not erase the scope of the current evidence.

## Follow-up: actual Blender action creation

A second isolated Blender 4.4.3 process loaded the creator's `TakeWriter` and transforms modules without executing the add-on registration module. It created a two-bone rigid rig, a camera under a static parent, four input samples and new Blender actions. Input transforms were generated using the same reviewed companion source, so the experiment is a consistency witness, not an independent Studio export or a real character test. [Results](Evidence/receiver-witness-results.json) · [Reproducible harness](Evidence/receiver_witness.py) · [Pinned creator receiver](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/receiver.py).

The final suite passed **25 of 26 checks**. Source frames 0, 20, 40 and 60 at 60 fps created keys at Blender frames 0, 8, 16 and 24 at 24 fps. The previous action was retained with a fake user. Evaluated camera and bone matrices matched the expected sampled poses within 6.56e-7 maximum matrix-element error. A constant 70-degree vertical FOV remained within 0.000004 degrees. These tolerances describe this small fixture; they are not universal production guarantees.

The arm's explicitly sampled 0, 120, 240 and 360-degree spin retained unwrapped Euler winding, and its middle interval evaluated to 60 degrees. The torso's quaternion sequence across 179 to 182 degrees maintained positive consecutive dot products. These successful cases need intermediate samples: endpoints with identical orientations do not encode how many turns were intended. The synthetic rig has no live constraints, drivers, attachments, character controller or Studio animation blending, so success does not establish the behavior of those systems.

For a fractional frame rate, the receiver generated 23.9760228567 as the final frame for one source second. Blender stored the requested fps base 1.001 as 1.0010000467300415. An initial overly strict comparison against the exact decimal rather than the stored setting produced a false failure; the final check compares the receiver against Blender's actual effective frame rate. The roughly 4.67e-8-second discrepancy from the requested decimal is recorded, not presented as a transport bug.

## Reproduced limitation: independently animated camera parent

The additional fixture gave the camera's parent X positions 0, 2 and 4 at Blender frames 0, 12 and 24. The input camera packets requested world X positions 0, 1 and 2 at corresponding times. Writing the action while the scene was at frame 24 resulted in evaluated camera world X positions **-4, -1 and 2**. The first two samples missed their requested positions by four and two Blender units; the last matched.

The reviewed writer derives object-local transforms from the parent's current world matrix without evaluating that independently animated parent at each input sample. That explains this fixture's drift. It is a limitation candidate in this pinned source path, not proof that every installed-plugin workflow supports or fails animated parenting. No upstream code or user scene was changed.

For the first production interchange witness, use an unparented output camera or a verified static parent. If a moving camera rig is essential, bake evaluated world motion to a dedicated output camera in a disposable copy, compare matched times and only then choose an import route. Do not simply detach a production camera without preserving its evaluated transforms. Include moving-parent parity as a required check before trusting a complex camera rig. This experiment makes that risk concrete; it does not mark the full Eclipse-to-Blender integration benchmark complete.
