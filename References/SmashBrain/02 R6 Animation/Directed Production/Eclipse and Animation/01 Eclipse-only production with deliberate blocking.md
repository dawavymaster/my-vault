---
title: "Eclipse-only production with deliberate blocking"
tags: [research, eclipse, animation, r6, directed-production]
date: 2026-10-19
status: researched-guidance
---

# Eclipse-only production with deliberate blocking

Related: [Animation index](INDEX.md) · [Directed production](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Existing plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## What this route is for

Use Eclipse alone when the target R6 rig already exists in Studio and the work is primarily poses, timing, camera direction and authored cues. The owner selected Eclipse; a simple punch does not need a Blender detour merely to appear sophisticated. Keep the original approved locomotion separate from the new action. Work in an authorized scratch copy of the character and set during future production, with the final proportions, prop sizes and relevant target geometry. This research session does not create or change those live objects.

The creator tutorial establishes the editor's rig, camera, layer and armature workflows, but the local installed interface could not be captured in this pass. Treat exact menu labels as version-dependent. The creator's demonstrated Blender armature import is a distinct operation from transferring animation. [Official tutorial](https://www.youtube.com/watch?v=kBKwmw2hcSk).

## Prepare an action brief before placing keys

Write the character's objective as a verb and obstacle: intimidate a resisting opponent, catch a falling object, escape a closing gap, or redirect an incoming strike. “Epic animation” is not an objective. Name the audience's intended discovery at the end of the shot. Choose a camera that makes the support foot, target and hand path visible enough to evaluate. A camera can be temporarily plain during blocking; it should not conceal unresolved motion.

Record rig identity, duration in seconds, project FPS, intended root owner and whether the clip loops. Sketch the first, loaded, contact, overshoot and recovered poses. Mark the floor contacts beside those poses. Add a plan for where the opponent looks and moves; an unresponsive target makes the attack feel disconnected even if the attacker is polished.

## Block complete ideas

Create a saved version before editing. Establish the meaningful poses with discrete holds or the installed editor's equivalent blocking mode. Treat head, torso, arms, hips and root as one designed pose. This does not mean adding arbitrary motion to every control: explicitly held contacts must remain held. Check the pose at the final camera, an orthogonal diagnostic view and a small playback size.

Do not interpolate the entire shot immediately. Add the breakdown that explains each transition: how the load enters the support leg, where the torso turns, why the fist travels on that arc, where the airborne body intends to land. The pose preceding a large displacement should make that displacement plausible. If it does not, revise the pose or path before adding intermediate keys.

When the blocking communicates the action, refine one relationship at a time. Tune root and support first, then torso and shoulder drive, then arm or leg trajectory, then head intent, then secondary objects. Keep the body readable when effects are off. Compare the new candidate against the previous saved version at normal playback speed; a technically smoother curve may remove the useful accent.

## Export is another review stage

Keep the editable project as the authoring source. A published animation or exported runtime clip is a separate artifact with a different verification obligation. Compare a known contact, a held pose, the last frame and total duration after export. A successfully saved file is not evidence that in-game playback preserves the timing or camera.

At integration, check competing tracks and root/camera writers before blaming the authored keys. Roblox blends tracks per joint according to priority and weight; simply increasing everything to the highest priority can hide ownership mistakes and interfere with approved movement. [AnimationPriority reference](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority).

Finish with a short receipt: actual project path, exported artifact, viewed reference excerpts, visible defects corrected and unrun checks. Use [twitch diagnosis](07%20Twitch%20diagnosis%20by%20the%20first%20failing%20stage.md) if export introduces instability, and the [director prompt](10%20Director%20and%20animator%20production%20prompt.md) before building a sequence.
