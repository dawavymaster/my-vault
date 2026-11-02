---
title: 95 R6 anticipation - responsive input and all twelve principles
date: 2026-10-26
tags: [R6, animation, principles, footwork, responsiveness]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 95 R6 anticipation - responsive input and all twelve principles

## Bounded source lesson

In [Dave Bleja's first-person animation article](https://www.gamedeveloper.com/design/5-tips-to-make-your-game-animations-better), the creator discusses adapting animation principles to a responsive game. One example begins a jump promptly while internal body movement supplies a contrasting preparation. The article also discusses smears and layered polish. This is the author's production account and advice; its illustrations were not visually studied here, and it is not an R6 specification. The transferable question is how to communicate preparation without unintentionally delaying the player's accepted input.

For SMASH, this question does not authorize replacing the approved movement pack. Apply it to a newly requested move or cinematic exercise. Separate input acceptance, gameplay startup, visual anticipation, hit evaluation and recovery. A cinematic can deliberately dwell before commitment; a responsive combat action must respect the approved gameplay timing. Neither mode is improved by blindly applying the same easing curve everywhere.

## Original twelve-principle R6 worksheet

1. **Squash and stretch:** preserve the six rigid body parts. Suggest compression through stance, root height, limb opposition and silhouette; do not stretch limbs or add knees to imitate a flexible reference.
2. **Anticipation:** identify the preparation that makes the direction readable. Use torso opposition, support loading or an attention shift. State its duration and whether it overlaps input response.
3. **Staging:** make the intended action readable from the gameplay camera and the directed shot. Background contrast, spacing and camera angle matter as much as joint angles.
4. **Straight ahead and pose to pose:** block the essential poses first, then explore connective motion within their constraints. Preserve the ability to revise the contact without rebuilding random motion.
5. **Follow through and overlapping action:** allow head, torso and whole limbs to settle with deliberate offsets. Do not make every channel stop together or add endless oscillation after the action is finished.
6. **Slow in and slow out:** choose where acceleration helps the action. A strike can need rapid commitment; a quiet head turn can ease. Smoothness is not identical speed on every segment.
7. **Arcs:** inspect hand-end, foot-end and root paths in world space. A rigid limb still traces an arc, and root translation changes that arc's relationship to the opponent.
8. **Secondary action:** add only behaviour that supports the main intent, such as a gaze shift before a counter. Do not fill a strong hold with unrelated hand twitching.
9. **Timing:** declare frames per second and the intended contact frame. Count setup, strike, contact and recovery separately. A sixty-frame-per-second source cannot be copied numerically into another frame rate without conversion.
10. **Exaggeration:** amplify the important contrast: wide versus narrow stance, withdrawn versus committed torso, stillness versus burst. Protect support contacts while changing amplitude.
11. **Solid drawing:** translate this into three-dimensional volume, balance and coherent perspective. Validate the pose from side and witness cameras, not only the flattering shot.
12. **Appeal:** favour a clear, character-specific attitude and a memorable silhouette. More keys or more glow do not automatically make a pose appealing.

## Contact and footwork gate

For a grounded kick, record the support foot, its pivot, the intended root/torso preparation and recovery. Current owner guidance specifies anticipation around0.15–0.3seconds, a3–6frame strike, two contact frames and0.2–0.4second recovery at a declared frame rate; these are project constraints, not universal animation laws. Check the current rules before implementation because future owner changes take precedence. Measure both per-sample support drift and total drift, together with sampling rate. A tiny error per frame can accumulate into visible skating.

Use a body-only diagnostic with fixed camera and floor marks. Identify accidental direction reversals, unsupported crouches, clipped rigid legs and a torso that stays inert while limbs flail. For deep crouches, preserve the owner's limited hip roll and legs-under-torso requirement. Refine the root and torso before increasing effect intensity. In cutscenes, a long pause needs acting intent; in combat, a long pause needs gameplay justification.

## Compact prompt

“Retrieve current R6 and movement rules, study95 and [88 AI animation enhancers - exaggeration needs a contact contract](88%20AI%20animation%20enhancers%20-%20exaggeration%20needs%20a%20contact%20contract.md). Make one new attack as an exercise with twelve explicit principle decisions. Preserve approved locomotion. Return key poses, world-space support/contact evidence, declared FPS and input/startup/contact/recovery timing. Exaggerate silhouette and opposition without bending or stretching rigid parts. Show body-only playback and list failures before adding VFX. Do not call an untested proposal a solved animation.” Pair [91 Snow arena - hold the contact and explain the distance](91%20Snow%20arena%20-%20hold%20the%20contact%20and%20explain%20the%20distance.md) for held contact and [92 Multi-opponent duel - give each counter a readable owner](92%20Multi-opponent%20duel%20-%20give%20each%20counter%20a%20readable%20owner.md) for readable counters.
