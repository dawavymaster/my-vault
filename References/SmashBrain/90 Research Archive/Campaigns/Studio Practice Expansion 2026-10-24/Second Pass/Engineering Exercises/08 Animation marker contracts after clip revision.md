---
title: "Animation marker contracts after clip revision"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "animation-integration"]
status: research-study
implementation_tested: false
---

# Animation marker contracts after clip revision

## Production failure

An animator improves a punch by adding a longer anticipation and a cleaner recovery. The code still expects the old `Hit` marker at an old time. A replacement clip emits two markers with that name, producing duplicate flashes and sound. Another clip has none, so an ability never cleans up. The animation can look better in isolation while making the move less reliable in play.

The exercise establishes a small interface between an accepted animation revision and the systems that consume its events. Its purpose is to let animation improve freely while making affected dependencies visible. It must not force every character into identical timing or turn a local animation marker into unquestioned combat authority.

## Source evidence

[Roblox's animation event documentation](https://create.roblox.com/docs/animation/events) describes named markers, optional string parameters, and GetMarkerReachedSignal. It also permits intentionally repeated names, such as footsteps. Therefore uniqueness is a consumer-specific requirement, not a universal rule that every repeated marker is invalid. The revision contract below is original SMASH guidance.

## Original SMASH adaptation

For each clip role, declare required event semantics, allowed count, parameter format, ordering constraints, and what happens if playback is interrupted. For example, `WindupVisible` may be optional, `ReleaseCue` may be exactly once in a non-looping attack, and `Footstep` may repeat with a left/right parameter. Do not infer meaning from a marker named `Event1` without an explicit mapping.

Bind the contract to the accepted clip revision and rig. The check should know whether it inspected the old asset, the exported animation, or the actual imported asset used by the move. If engine tools cannot expose all relevant marker data offline, report that gap and require the corresponding isolated playback evidence. Never substitute a handwritten marker list and label it as extracted verification.

Separate presentation events from mechanical transitions. A local `ReleaseCue` can start a muzzle flash at the correct pose, while the server's admitted action state governs whether an attack exists. If a sound marker fails, cleanup must still terminate. If a marker arrives after an action was cancelled, a generation check prevents it from resurrecting the effect.

## Concrete revision exercise

Start with a known short attack and author a second revision that extends anticipation, moves release later, and smooths recovery. List every dependent item: hit timing definition, camera cue, sound, trails, particle burst, weapon attachment, and exit transition. Compare the two contracts rather than merely checking that both animation files load.

Create four deliberately broken variants: missing release, duplicate release, invalid footstep parameter, and cleanup marker placed beyond the intended interrupted segment. Each should produce a precise outcome. Missing required release blocks admission or invokes an explicitly approved fallback. Duplicate cosmetic footsteps may be valid. Duplicate release must not spend resources or emit the same one-shot effect twice.

Illustrative, untested consumer guard:

```lua
if event.actionId ~= active.actionId then return end
if active.phase == "Cancelled" then return end
if event.kind == "ReleaseCue" and active.releasePresented then return end
-- Admission and server authority are checked elsewhere.
```

The guard is not an event extractor or a complete event system. It illustrates why a callback needs action identity and phase context, not just a matching marker string. An attacker or stale callback must not manufacture trusted action membership.

## Animation quality and failure signatures

Review the new R6 clip at normal speed and a slower diagnostic rate from fixed cameras. Look for foot translation during supposed support, instant torso reversals, weapon alignment errors, and abrupt return to locomotion. Marker correctness cannot repair weak posing. Conversely, smoother interpolation cannot repair an event that belongs to the wrong action.

Preserve the BZ1-based default walk/run and unchanged flying characters. Test the approved exit blend instead of replacing locomotion to hide a bad final pose. A cutscene may use an authored extended recovery, but it still needs a directed handoff when control returns. If the clip is retimed, recheck camera cuts and effects; “all assets individually passed” is not the same as a coherent sequence.

## Acceptance and Claude task prompt

A pass includes a revision-specific event report, expected counts and order, interruption cases, and visible playback of affected poses. It distinguishes static contract checks from actual playback review and from multiplayer gameplay tests. The fixture should include a valid repeated footstep event so an overstrict validator cannot pass by rejecting everything.

“Compare the current and proposed clip as production dependencies. Extract what you can, label anything manually asserted, and list every consumer affected by retiming. Demonstrate missing, duplicated, late, and cancelled markers. Then review the R6 support and recovery poses before calling the animation finished.”

Related: [Move compilation](04%20Compiling%20move%20definitions%20before%20play.md) · [Charge lifetime](03%20Charge%20release%20across%20round%20boundaries.md) · [Index](INDEX.md).


<!-- studio-second-pass-20261024-peer -->
Applied connection: [Measured transfer-clock experiment](../Animation%20and%20Reference%20Lab/04%20Frame%20origins%20and%20motion%20sampling%20across%20tools.md).
<!-- /studio-second-pass-20261024-peer -->
