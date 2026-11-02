---
title: "Eclipse and Forge synchronization"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Eclipse and Forge synchronization

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## One authored cue sheet

Eclipse owns the planned character/camera performance; Forge owns the selected effect's internal phases. The game owns accepted gameplay state and the lifecycle of the overall sequence. Define a common cue sheet before connecting them. Store the authored frame number, authoring FPS, derived seconds, semantic cue ID, actor binding, effect origin, effect revision and cancellation behavior. Labels such as contact-left-fist are more maintainable than an unexplained wait chain.

Choose a zero/one-based frame convention and document it. For zero-based frames at 60 FPS, frame 30 is 0.5 seconds. Do not silently reinterpret that same frame at 30 FPS. If a sequence is retimed, map all related cues together: character contact, camera accent, sound and Forge emission. For a complex change, compare landmarks rather than assuming a global scale preserves every artistic hold.

## Explicit integration boundary

The Eclipse tutorial demonstrates an event window with VFX-related controls, but **direct VFX Forge compatibility has not been established**. The video does not prove which attributes, runtime module or export API that event uses. Do not state that selecting a VFX event automatically plays a Forge preset. First inspect one small actual export from the installed editor and trace the emitted event to the current runtime adapter. No such export was created in this pass.

A proposed adapter should accept a bounded cue identifier and known actor/effect bindings. Resolve those into an approved local template and verified local Forge method. Keep arbitrary instance paths, module names and free-form executable code out of network requests. Preview callbacks are not authority for damage or player state. The ordinary move preserves control; an approved G cinematic uses the established control contract and exit rules.

## Avoid double motion and double shake

Assign one owner to root travel, one to each character's skeletal pose and one to the final camera. A baked root trajectory plus scripted root translation can double displacement. An exported camera plus an existing director plus a Forge camera shake can produce jitter even when each individual curve is smooth. Choose how offsets compose and in which coordinate space. A shake should remain subordinate to the shot's readability and accessibility settings.

For effect origins, explicitly choose actor-local, prop-local, target-local or world-fixed space. At release, a projectile-like effect usually stops following the hand. At a ground impact, the residual dust belongs to the hit site. For a two-actor sequence, preserve relative contact while allowing the approved director to move the pair. Do not copy a world transform from the authoring origin and expect it to work anywhere on the map.

## Playback evidence

Retain an effect-off clip, an animation-only clip, a standalone Forge preview and the integrated candidate. Compare at normal speed and at the contact/cancellation intervals. This isolates whether a failure belongs to motion, effect design, timing, export or runtime ownership. Capture the actual player view; a diagnostic orbit alone cannot establish what players see.

Acceptance requires correct cue timing, readable spatial force, no duplicate triggering, no leftover delayed callbacks, clean camera return and unchanged approved movement/UI. Test replay and interruption before adding more effect layers. The [practice ladder](Practice%20ladder%20and%20production%20prompt.md) makes these concrete and records them as pending until executed.
