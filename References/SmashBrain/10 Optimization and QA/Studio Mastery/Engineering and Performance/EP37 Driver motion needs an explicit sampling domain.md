---
title: "EP37 Driver motion needs an explicit sampling domain"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, optimization]
review_state: original-study-with-isolated-source-function-execution
---

# EP37 Driver motion needs an explicit sampling domain

## A moving source produced a one-frame take

The witness created a disposable camera whose X location is driven by a simple expression using Blender’s frame value. At frame 10, evaluated X was approximately 0.8414709568 units. The scene range was 11–71. There were no authored location keyframes. The inspected authored-frame function returned an empty list, and the producer generated only frame zero with no curve records for the camera.

This is an actual source-function result in Blender 4.4.3 using the pinned companion implementation. It is not a hypothetical claim that drivers might be difficult. It also is not a claim about every installed-plugin workflow: a different authoring route, explicit bake or destination behavior was not exercised.

The [authored-time implementation](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/authored.py) discovers times from action curves and dependencies. The [sampling helper](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/interpolation.py) returns a frame-zero sample when its position list is empty. Those narrow source anchors explain why an explicit temporal domain is needed for this witness.

## Original production reasoning

Visible motion and authored key times are different concepts. A procedural driver, simulation, parent or constraint can move an output without creating keys on it. A tool that starts from authored knots may need a separate sampling range for such motion. The scene’s playback range is not automatically that range unless the route explicitly uses it.

Before exporting a procedural shot, state where time comes from. Is the motion defined by a driver expression, a control object’s keys, a simulation cache, an NLA strip or a baked action? Identify the evaluated output and the time interval that must be delivered. A camera can look animated in Blender while the exporter sees no relevant authored positions. Repeatedly pressing export will not add the missing domain.

For SMASH, use a dedicated output object in a disposable copy when evaluating a procedural camera or prop. Keep authoring controls separate from the delivery object. If a bake is needed, document the interval, timebase, sampling policy and preserved world transform. This is a proposed route, not a bake performed on the user’s scene. Eclipse remains the selected primary animation editor.

## A bounded repair experiment

Start with the smallest feature that proves the requirement: a known camera movement over a declared interval, or one constrained prop that must follow a hand. Compare the evaluated source at several times before making any change. Then test an explicit bake or a route that accepts a temporal interval. Verify that it contains interior movement and the expected duration, rather than just the first and last poses.

Keep the procedural original. A bake can preserve sampled output while discarding useful editability. If the artist changes the procedural setup later, the bake must be regenerated and its identity updated. Otherwise a stale delivery copy can look valid because its keys still exist, even though they no longer represent the current source.

Do not add arbitrary dummy keys to production solely to influence an exporter without verifying their effect. Such keys may alter interpolation, ranges or active-action behavior. A diagnostic copy can investigate that approach, but the final method should be explicit and reviewable. The goal is a truthful sampling contract, not a hidden workaround that the next session cannot understand.

## Acceptance and failure signatures

Require evidence that the output actually moves and that the delivery covers the intended interval. A nonempty file or take is insufficient: this negative case has a valid frame-zero sample and still omits the requested motion domain. Conversely, zero discovered authored keys does not mean the scene is static.

Check source evaluation, selected interval, number and placement of output samples, and available curve metadata. If the interval or representation is missing, report an incomplete export before reviewing animation aesthetics. This prevents an agent from blaming the animator for a static destination that never received the motion.

The current witness does not cover arbitrary driver dependencies, simulation caches or live constraints. It shows one expression-driven camera and the exact producer-stage result. Production extension requires the actual source mechanism and the real destination, with current rigid R6 and movement rules preserved.

## Claude task prompt

Before exporting procedural motion, prove that it moves in evaluated source space and identify its authored-time source. Declare the intended interval independently of discovered keys. If the take contains only a fallback sample, stop claiming animation delivery and test an explicit bake on a duplicate. Retain the procedural source and state which editability is lost. Never change approved character locomotion or gameplay timing to compensate for an unverified export domain.

Evidence: [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [executed receipt](Tools/BridgeEvidence/session005-v2/results.json), [source ledger](Records/session005-sources.json).

Related: [EP30 Baked constraint motion is not an editable rig transfer](EP30%20Baked%20constraint%20motion%20is%20not%20an%20editable%20rig%20transfer.md), [EP36 Adaptive samples and surviving curve metadata](EP36%20Adaptive%20samples%20and%20surviving%20curve%20metadata.md), [EP39 Cache signatures need dependency-specific negative controls](EP39%20Cache%20signatures%20need%20dependency-specific%20negative%20controls.md), [Batch index](INDEX.md).
