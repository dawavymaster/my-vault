---
title: Animation quality workflow
tags: [animation, workflow, owner-preferences]
date: 2026-10-11
---
# Animation quality workflow

## Scope and owner clarification

The owner supplied the following as **Obsidian notes for future animation work**, not as authorization to change the current game. Reading this note does not initiate implementation. Apply it when an actual animation implementation task is requested. Preserve the existing animation style unless that task explicitly changes it.

On 2026-10-11, an implementation pass mistakenly started from this text. Both changed scripts, CityDirectionalAnimation and LocomotionMotion178, were restored exactly from their preAnimation199 backups and verified. Playtesting stopped; nothing was saved or published. The local outputs/animation-polish199 proposals are reverted experiments, not approved changes or a current baseline. Do not automatically reapply them.

## Owner's complete instructions

> Improve the game's animations to a polished AAA-style standard while using AI usage efficiently. WORKFLOW: Inspect → Fix → Test → Improve → Report. Do NOT waste usage repeatedly explaining plans, rescanning unchanged files, taking unnecessary screenshots, or asking if you should continue. Focus on the biggest animation problems first:
>
> - foot sliding
> - stiff movement
> - animation snapping
> - bad transitions
> - broken IK
> - incorrect hand/weapon placement
> - awkward jumping/landing
> - bad turning/stopping
> - unnatural melee
> - poor hit reactions
> - clipping
>
> Test animations during actual gameplay, not only in the animation editor. Make movement feel: Responsive • Smooth • Weighted • Natural • Satisfying Preserve momentum between animations and keep player controls responsive. Before creating new animations, check whether existing animations can be improved through blending, retargeting, IK, Motion Matching, Motion Warping, or Control Rig. Batch related work together. Example: Fix walk + run + sprint + stops + turns together, then test them once. Do NOT report after every tiny change. If something is broken, fix the root cause, not another temporary workaround. Only interrupt me if you truly need a missing file, important creative decision, or permission for a destructive change. Make the animations look and feel so good that even simply moving around the game feels impressive. Spend AI usage improving the game, not explaining what you are about to do. Final report only: FIXED • IMPROVED • TESTED • FOUND • NEXT

## Applying the instructions accurately

Evaluate the techniques named above against the actual rig and runtime. Do not claim Roblox has an Unreal-style Control Rig or Motion Matching pipeline merely because these terms appear here. Classic R6 has rigid limbs; it cannot produce articulated knee/elbow IK without a different rig. Prefer correcting playback, attachment transforms, contact timing and transitions before replacing approved source animations. A gait/style change is a creative change, not automatically a bug fix.

Related: [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md), [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Movement and speed tiers](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md)

<!-- r6-reference-first-20261017 -->
## R6 and reference requirement update

The [reference-first workflow](../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) is now required. Use the [focused R6 curriculum and Claude production prompts](../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) for twitching, support/footwork, anime spacing and non-mesh effects. Do not interpret smoothness as uniform easing, rigid R6 as an articulated rig, or an automated runtime smoke test as visual approval.
<!-- /r6-reference-first-20261017 -->
