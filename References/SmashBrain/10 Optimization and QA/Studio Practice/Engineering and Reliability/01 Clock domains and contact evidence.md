---
title: "Clock domains and contact evidence"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Clock domains and contact evidence

## Evidence and scope

Rick Hoskinson's **Determinism in League of Legends: Unified Clock** (Riot Games, 2017-10-10) documents failures caused by incompatible time systems and ambiguous clock APIs. The team also found that introducing pause and rewind affected dependent systems. Its historical implementation is evidence for making timing assumptions explicit, not a Roblox engine prescription. [Primary article](https://www.riotgames.com/en/news/determinism-league-legends-unified-clock).

Review mode: article text reviewed; embedded footage not watched; no SMASH runtime test. The following procedures are original SMASH production guidance.

## Original SMASH adaptation: identify every timeline

A twitchy punch can be an animation defect, a playback restart, a root correction, or two systems measuring different elapsed times. Before smoothing curves, make a small clock inventory. Record the clock used for input admission, cooldown expiry, animation playback, hit eligibility, camera cues, particle emission, and cleanup. Each row needs units, origin, pause behavior, speed scaling, and which machine owns its meaning. A variable called `time` does not answer those questions.

Use names that reveal the domain: `clipLocalSeconds`, `serverActionStart`, `renderDeltaSeconds`, and `requestSequence`. Do not subtract one machine's process-local timer from another's. A sequence number establishes ordering, not duration. A frame index is meaningful only alongside the authored frame rate and start convention. Blender frame 1 at a specified scene rate and an imported clip's time zero need an explicit mapping. Avoid silently treating a 30-frame clip as one second when its source scene was authored at another rate.

For a reference study, retain both the original source timestamp and the normalized shot-local time. Normalized time is convenient for comparison; original time is necessary to find the source again. Store the source frame rate when known, and label variable-rate or unknown-rate footage rather than inventing precision. A screenshot selected by a video player's approximate seek cannot establish a one-frame contact claim.

## Concrete diagnostic: the doubled contact

Suppose a local swing begins immediately, its confirmation arrives later, and confirmation starts the same animation again. The wrist seems to recoil before the real hit. A curve edit may make the symptom less obvious while leaving the duplicate start intact. Record input sequence, accepted action identity, animation instance identity, animation start and seek operations, phase changes, and the contact cue identity. Plot those events against one diagnostic timeline with conversion uncertainty stated.

The proposed pass requires one coherent swing presentation associated with the accepted action. Confirmation may reconcile the provisional presentation, but should not blindly replay its beginning. A rejected action needs an authored cancellation behavior. A late cosmetic cue may be skipped or reconstructed according to its own policy; it must not create a late second damage commitment.

For Blender-to-Eclipse work, create a short calibration action before the hero cutscene. Give it unmistakable poses at start, midpoint, contact, and recovery. Export, reopen or import through the actual supported path, and compare the same four moments. Log file identity and clip range. This isolates timing conversion from artistic quality without requiring a full cinematic rebuild.

## Failure signatures

- Every cue drifts progressively: inspect frame-rate conversion or speed multiplication.
- Only the first play is late: inspect loading and initialization before changing keyframes.
- A pose snaps backward on confirmation: inspect repeated starts or incompatible origins.
- Cleanup fires after a replay seek: inspect tasks tied to elapsed wall time rather than action lifetime.
- Contact agrees in a still but misses in motion: inspect the interval swept between samples, not only the chosen key.

## Acceptance checks and efficient prompting

Run the same isolated action at several render rates, with a delayed confirmation and an interrupted playback. Compare the ordered contact and cleanup events, not merely final poses. Record each observer's viewpoint. Do not claim the complete physics simulation is deterministic because the authored clip time matches.

Ask Claude: “Identify which clock owns this behavior, show the conversion into clip time, and produce a before/after trace for one affected action. Preserve the approved locomotion controller and current scoped control permissions. Do not edit animation curves until the trace distinguishes playback errors from authored motion defects.” The answer should include the smallest useful evidence packet, not the entire vault.

Related: [Diagnostic replay](02%20First%20divergence%20and%20causal%20journals.md) · [Prediction and contact](03%20Prediction%20without%20false%20contact.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
