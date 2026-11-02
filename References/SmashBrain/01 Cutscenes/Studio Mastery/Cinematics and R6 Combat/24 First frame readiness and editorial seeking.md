---
title: "First frame readiness and editorial seeking"
date: 2026-10-25
type: production-study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
  - session002
---

# First frame readiness and editorial seeking

## Starting a shot is not always starting its world

A cut can begin in the middle of a smoke plume, a flying trail, or a settled aftermath. If previewing that shot from its local start recreates the effect as newborn, the first frame will differ from playing the sequence from the beginning. This makes review unreliable: one person sees a mature effect and another sees nothing. The issue is temporal state, distinct from the runtime interruption and restoration outcomes covered earlier.

Source anchor: Epic's pre-roll documentation distinguishes advancing only a Niagara system from advancing the surrounding engine and, when needed, rendering warm-up frames. This is comparative engine evidence. Niagara and Movie Render Queue settings are not Roblox APIs, and the study does not claim Forge provides equivalent behavior.

## Define the shot's initial-state contract

List everything the first visible frame depends on. Include particle age, attachment movement history, trail history, actor pose, prop position, camera state, audio continuation, and the settled result of earlier destruction. Mark each dependency as directly settable, safely reproducible from a known earlier time, or currently unsupported. A single “start time” field cannot describe all of these dependencies.

Separate sequence time from shot-local time. An effect created at sequence time eight seconds may need to be two seconds old at the start of a shot whose local time is zero. Restarting the effect at local zero changes the event. Conversely, a burst that genuinely begins on the cut should not be warmed until it looks mature. The desired first-frame state comes from the story, not from a blanket rule to add pre-roll everywhere.

For Forge, inspect the actual project's export and runtime contract before proposing a seek operation. Existing creator docs or a locally present plugin do not prove the active runtime supports deterministic scrubbing. Do not duplicate or replace the live runtime during research. If arbitrary seeking is unsupported, document a bounded preview method that starts earlier and plays forward, then compare its cost with the benefit of a more elaborate authoring tool.

## Proposed three-way comparison

Use an isolated future test with one moving attachment, one Trail, and one short-lived particle burst. Capture the same target frame after full sequence playback, after starting at the shot boundary, and after starting a specified amount earlier. Keep camera settings and quality conditions identical. Compare attachment location, trail extent, particle spread and opacity, not just whether something is visible.

For a moving emitter, test both stationary and moving pre-roll cases. Advancing an effect at its final position may produce the wrong spatial history. This is the transferable lesson from distinguishing effect-only preparation from world preparation; it is not a claim that a particular Roblox object has a built-in warm-up method. Record the actual API or authoring mechanism used when implementation is eventually authorized.

Include a backward seek followed by forward playback. Some tools retain stale particles or duplicate emitters after repeated previews. Check object counts and visible overlap after several repetitions. A scene that looks correct on the first preview may become brighter on the fifth because old instances were never cleaned up. Such a defect should be reported as lifecycle behavior rather than corrected by reducing artistic intensity.

## Acceptance and handoff

Decide which comparisons need exact equality and which need a visual tolerance. Randomized particles may not occupy identical pixels; the required equivalence could be the plume's envelope, age, density and relation to the actor. Do not claim deterministic equality without a measured test and a controlled random setup. A trail attached to a contact gesture may need stricter positional consistency than ambient haze.

Accept the authoring workflow when reviewers can reproduce the intended first frame from documented starting conditions, repeated previews do not accumulate effects, and unsupported seek behavior is clearly labeled. Exported captures must be checked independently of the timeline preview. All comparisons in this note are proposed; no Forge, Eclipse or Roblox runtime behavior was executed in this research pass.

## Sources

- [Epic Games — Setting Up Pre-Roll](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-pre-roll) — primary engine documentation body read; demonstration not played.

Related:

- [Existing Forge plugin and runtime contract dossier](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/23%20VFX%20Forge%20existing%20plugin%20and%20runtime%20export%20contract.md)
- [Cinematics and R6 Combat index](INDEX.md)
- [08 Direct nonmesh VFX around the body performance](08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md)
- [10 One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [12 Cutscene and trailer delivery review by actual export](12%20Cutscene%20and%20trailer%20delivery%20review%20by%20actual%20export.md)
- [15 Shot exits and interruption need explicit state outcomes](15%20Shot%20exits%20and%20interruption%20need%20explicit%20state%20outcomes.md)
- [21 Destruction continuity as an actor support map](21%20Destruction%20continuity%20as%20an%20actor%20support%20map.md)
- [Session 002 source and visual evidence limits](Session%20002%20evidence.md)
