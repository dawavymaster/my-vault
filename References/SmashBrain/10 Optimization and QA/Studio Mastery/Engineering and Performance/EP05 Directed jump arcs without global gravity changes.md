---
title: "Directed jump arcs without global gravity changes"
date: 2026-10-25
tags: [smashbrain, research, engineering, gravity, choreography]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Directed jump arcs without global gravity changes

## Production question and evidence

An anime-style aerial strike needs a readable rise, a held visual apex and a decisive descent. These are direction requirements, not automatic permission to change every object's gravity. Roblox defines `Workspace.Gravity` as acceleration in studs per second squared. `RunService.PreSimulation` provides a simulation-step delta that can differ from actual time between frames. Sources: [Workspace.Gravity](https://create.roblox.com/docs/reference/engine/classes/Workspace#Gravity) and [RunService.PreSimulation](https://create.roblox.com/docs/reference/engine/classes/RunService#PreSimulation), official YAML descriptions reviewed 2026-10-25. The design below is an original proposal, with no live physics test.

## Original SMASH adaptation

Separate physical travel, body animation and camera direction. A character can make a powerful aerial attack without requiring every element to follow an identical curve. The root trajectory establishes where the body travels; the pose establishes coil, extension and recoil; the camera establishes what the viewer can read. Faking all three by rapidly moving the camera can hide that the avatar never performed the required high jump.

The owner's Spider-Man X correction is a useful acceptance constraint: a high jump and spin into a super haymaker, with whole-body coil, unwind, overlap and elasticity. A low forward lunge is not an equivalent implementation. Preserve the specifically approved carry/pin timing exception separately from the travel arc, and preserve the approved locomotion outside the move. This study does not authorize changing that move or its current scripts.

For a simplified ballistic planning sketch with constant downward acceleration magnitude g and upward initial speed v, apex time is v/g and height gain is v²/(2g). These equations are a design sanity check, not a promise that an animated, constrained Roblox character follows the same motion. Contacts, constraints, ownership and control code can invalidate that model. Record which mode the move intends to use before comparing a capture to the sketch.

## Concrete direction-to-engineering contract

Define five observable events: leave support, reach rising silhouette, begin rotational commitment, contact, and recover to ordinary movement. Give the animation director control of the relative pose rhythm while the engineering contract defines collision, authority and cancellation. If a visual apex pause is needed, decide whether it belongs to body pose, camera timing or an explicit temporary motion mode. Do not quietly insert a global gravity change to create it.

A scoped motion mode must own its temporary constraints and restoration. Record entry velocity, relevant movement state and the authority that can end it. Interruption, death, target loss and normal completion each need a defined exit. “Restore the old value later” fails if another system legitimately changed that value in the meantime. Ownership tokens or a negotiated state controller are more defensible than unrelated callbacks overwriting shared properties.

For an isolated future experiment, compare an unmodified ballistic reference, the proposed root path, and the directed pose/camera composite. Keep the same start position and destination. Measure apex height, horizontal travel, contact timing and recovery position, then inspect silhouettes. If the move meets its coordinates but reads as floating, the pose spacing or camera may be wrong. If it looks exciting but penetrates scenery or releases at an impossible velocity, the engineering contract is incomplete.

## Failure signatures and acceptance

Watch for global objects changing fall speed during one hero's attack, apex height varying with frame rate, a post-cutscene velocity burst, an interruption leaving the avatar suspended, and spin direction changing when the camera crosses the action line. These failures should be classified before tuning numbers. A coordinate-frame error cannot reliably be solved by reducing speed.

Acceptance requires a named motion mode, consistent world/local coordinate conventions, an explicit clock, defined authority, and complete exits. Visual acceptance separately requires the actual high-jump/spin/haymaker structure to be visible from the intended camera and a bystander view. Do not claim physical correctness from a render or artistic quality from a trajectory plot.

The result should remain compatible with blocky R6 and approved flying behavior. A new move must return cleanly to the existing movement state rather than replacing it. Record any unsupported assumption about the current controller as a future inspection item.

## Claude task prompt

“Translate the directed aerial action into root travel, body poses and camera beats. State the coordinate frame, clock, authority and interruption policy for each. Use a simple ballistic sketch only as a sanity check. Preserve global gravity and approved locomotion unless a separately authorized design requires otherwise; verify the actual high jump and spin visually.”

Related: [EP02 Cosmetic assemblies changing combat contact](EP02%20Cosmetic%20assemblies%20changing%20combat%20contact.md), [EP06 Frame pacing across hitstop and effects](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [EP01 Authority epochs after a predicted impact](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [Batch index](INDEX.md)
