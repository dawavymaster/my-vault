---
title: Claude combat animation execution brief
tags: [prompt, claude, r6, animation, combat]
date: 2026-10-17
status: proposed-authoring-workflow
---

# Claude combat animation execution brief

Use this brief when an actual animation task is authorized. This note is saved guidance; it was not sent to another service and does not change model weights. Its purpose is to make reference use and visual verification part of the work rather than a claim made at the end.

## Prompt

Work from `C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain`. Read the vault index, rules index and owner preferences, then the relevant hero and current animation notes. Inspect the actual destination rig and current scripts before replacing anything. Notes are guidance; live implementation may differ. Keep approved locomotion, Theme089/Inked Steel and G-only stun/knockdown/control denial intact unless the owner explicitly changes those constraints.

For this combat animation, use `02 R6 Animation/Development Encyclopedia/Combat Animation Studies/INDEX.md`, its Production Lab and the linked Animation Research. Select references by the problem: a punch's body commitment, a kick's support and recovery, a two-actor exchange's causal structure, or a burst's readability. Open the actual reference media or saved evidence. Record exactly what you inspected. Do not claim to have watched the vault's footage merely because you listed files or read a summary.

Begin by writing a short action contract: intended emotion, attack direction, contact region, grounded or airborne state, support leg, root-motion owner, approximate authorized duration, transition back to control and rig constraints. For standard R6, do not invent elbows, knees, wrists, ankles or an articulated spine. A Blender control rig may be more complex, but the exported skeleton must remain valid.

Create a small isolated study before the full sequence. Block the preparation, strongest action pose, follow-through and recovery. Give the nonattacking limbs deliberate supporting jobs. For a kick, specify takeoff or support transfer and landing. For a punch, make the torso contribution visible without detaching the arm. For paired action, author the target relationship rather than snapping two unrelated animations into contact.

Preview without VFX, sound, shake or dramatic lighting. Inspect front, side, three-quarter and intended gameplay views at normal speed and in slow review. Check foot drift in the appropriate space, arm/leg trajectories, torso balance, head direction, floor intersection, root corrections and the recovery pose. Diagnose competing track/joint ownership separately from poor keyframes. A long blend is not a universal cure for a bad transition.

Produce a hit preview, a miss preview and the required interruption/cancel previews. Keep gameplay damage and control rules unchanged. The reference may contain knockback or a long victim lock; that is not authorization to import those mechanics into ordinary attacks. Capture local and remote observer behavior when implementation reaches multiplayer testing.

Add non-mesh effects only after the body motion passes review. Choose an actual construction: Beam, Trail, ParticleEmitter, light or a documented combination. Specify attachment/world-space behavior, release timing, lifetime, cleanup and effect ownership. Do not infer that a beautiful source effect used a particular Roblox class. Keep contact accents clear of the critical support and silhouette. Compare the effect-free and full versions.

Use the quality matrix to log pass/revise/unknown with timestamps and concrete reasons. Fix visible failures, capture again and compare under identical conditions. Do not call the result perfect, AAA or production-ready solely from successful code execution, file export, a single flattering screenshot or a numerical self-score. If playback, engine testing or source access is unavailable, say which check remains unknown and preserve the artifact for review.

Deliver the editable source, export manifest, preview clips, reference/timestamp list, changes made and remaining limitations. Record completed work in the relevant vault/history notes. Do not publish or replace unrelated live systems as part of the animation exercise.

## Retrieval shortcuts

- [Punch construction](Production%20Lab/01%20Build%20an%20R6%20punch%20from%20support%20through%20recovery.md)
- [Kick construction](Production%20Lab/02%20Design%20rigid-leg%20R6%20kicks%20without%20imaginary%20knees.md)
- [Anime rhythm](Production%20Lab/03%20Compose%20anime%20fight%20rhythm%20without%20jitter.md)
- [Reproducible audit](Production%20Lab/04%20Audit%20R6%20combat%20animation%20with%20reproducible%20evidence.md)
- [Quality matrix](Comparison%20and%20quality%20matrix.md)
- [Combat index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Read the owner crouch/kick standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
<!-- /current-owner-precedence -->
