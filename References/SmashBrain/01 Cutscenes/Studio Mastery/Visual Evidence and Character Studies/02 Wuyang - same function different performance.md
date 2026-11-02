---
title: Wuyang - same function different performance
tags: [research, animation, cinematics, character, combat]
date: 2026-10-25
---
# Wuyang - same function different performance

## Narrow primary-source anchor

Blizzard's animation team describes starting from a hero's identity, using rough borrowed animations for iteration, and refining common actions before ultimates. For Wuyang, the team discusses martial-arts references, a staff silhouette problem, and revising a heavy borrowed slam toward a lighter staff action and repositioning. This is a documented development example, not a universal duration or staffing rule. [Blizzard, Animation Station](https://news.blizzard.com/en-us/article/24239492/weekly-recall-animation-station).

## Actual footage sampled

The article links the [original Guardian Wave](https://www.youtube.com/watch?v=_Wla3BiGMg4) and [final Guardian Wave](https://www.youtube.com/watch?v=iT3dkrGpjV0). Both were downloaded from those linked sources. Each received eight overview samples plus twelve samples over0.0–2.2s. In the original, the1.0–1.2s samples show an airborne actor with a strongly raised staff, followed by a forward wave. In the revised sequence, the0.8–1.0s samples show an asymmetric raised pose; after the wave, the2.0–2.2s samples show the actor moving away from the prior stance. Camera direction differs, so this is not a numerical speed comparison. No audio or continuous-playback review was performed.

![Original sample sequence](Media/_Wla3BiGMg4-dense.jpg)
![Revised sample sequence](Media/iT3dkrGpjV0-dense.jpg)

## Original adaptation: review the verb and the performer separately

A move description such as “raise weapon, strike ground, send wave” is a functional specification. It cannot determine how the performer should distribute weight, carry the weapon or recover. The same verb can belong to a massive hammer fighter, a nimble staff user, a frightened novice or a confident commander. A capable authoring agent must receive both the action contract and the performance contract.

For a future SMASH move, create a two-column brief. The first column contains fixed gameplay facts: activation condition, reach, allowed target response, interruption behavior, and when control returns. The second contains performance choices: torso lead, broad or compact preparation, hand path, weapon inertia cue, gaze, finishing balance and emotional attitude. Mark which choices are flexible. This stops an animator from silently changing balance in order to imitate a film, while still giving them room to produce character-specific movement.

Prototype two silhouettes under the same functional contract. VersionA may plant both feet and finish square; versionB may shift to one side and end angled. Keep effects, camera and playback speed identical. Ask a reviewer what kind of person performed each action before revealing the character name. If every hero reads as the same generic brawler, the identity layer is weak even if collision timing is correct. If the identity is strong but the hit origin is unreadable, the functional layer is weak. Both require repair.

A weapon is a useful discriminator. A light staff can change direction with a different visual cost than an enormous hammer. That is not a reason to simulate true mass for every prop; it is a direction note about anticipation, overshoot and recovery. A rigid-R6 arm still has to imply the force through shoulder placement and torso reaction. Do not transplant an elbow-driven flourish onto R6 and then blame the rig when its silhouette collapses.

## Transition and recovery exercise

Build the transition into and out of the move as reviewable material. Begin from the approved idle or current locomotion state. A hero should not teleport the weapon to a new grip at frame zero. At the end, show where the center of mass and weapon settle before normal control resumes. Evaluate interruptions separately: a canceled move must not leave a weapon frozen in the effect's old direction, and recovery must not be a second unapproved control lock.

Use a continuity ledger with grip, weapon orientation, foot support and gaze at each action landmark. The ledger is small enough to read before authoring. It is also a better prompt than “make the animation AAA.” Require the agent to explain the largest mismatch between the two prototype silhouettes and the character brief. Do not accept a self-awarded numeric grade without comparable captures.

Related: [Index](INDEX.md), [Compact punch study](03%20Compact%20punch%20-%20whole-body%20motion%20without%20windmill%20arms.md), [Character method](05%20Character%20research%20-%20Illaoi%20method%20and%20Larfleeze%20guardrails.md), [Cinematics track](../Cinematics%20and%20R6%20Combat/INDEX.md)
