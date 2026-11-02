---
title: "R034 — Pierrick motion paths and weapon arcs"
tags: [research, animation, blender, arcs, weapons]
date: 2026-10-14
---

Related: [Reference index](../Reference%20index.md)

Source: [Pierrick Picaut — Blender's animation tool you should always use](https://www.youtube.com/watch?v=5QAdQwCRbBM). Evidence: [recording](../Media/R034/reference.mp4), [contact sheet](../Media/R034/contact_sheet.jpg), [440-second path view](../Media/R034/0440.000s.jpg). Recording: 1280 × 720, 780.59 seconds, reported 60 fps. Sixteen samples from 30–740 seconds were inspected, plus an enlarged interface image. The enlarged interface identifies a historical Blender 3.6.1 Alpha build. No scene file, audio, or continuous demonstration was reviewed; current Blender interface locations must be checked separately.

### The visible path makes an invisible problem discussable

At 440 seconds, a sword-bearing character stands in a Blender viewport while red and green traces surround the upper body. The selected control is associated with a palm, and the right panel displays motion-path settings. The traces are not the rendered sword trail of a final effect. They are a diagnostic representation laid over the animation scene. This distinction matters: an attractive VFX trail can hide an irregular hand trajectory, whereas a motion-path view makes that trajectory easier to inspect.

The trace contains changes of direction around the character's torso and arm region. A still of the trace alone does not tell whether every corner is a defect; some may correspond to deliberate changes in action. The useful habit is to relate each path feature to an intended event. A reversal might be a preparation, a recoil, or an accidental interpolation kink. The animator should name the event before deciding whether to smooth the path. Otherwise, a cleanup pass can erase the very contrast that makes the action decisive.

### Sword motion is more than wrist motion

The character's long blade extends well away from the body. In the 320-second sample, a path is visible above and beside the character while the blade points downward and left. At 380 seconds, the weapon and body occupy a different arrangement. Those images demonstrate why a weapon's reach amplifies small changes near the hand. A modest wrist or shoulder rotation can produce a large movement at the tip. Monitoring only the hand may therefore miss the part of the action that the audience notices most.

For a new sword animation, inspect the hand, blade base, and blade tip as related but distinct trajectories. The hand should preserve its grip, the blade base should follow the intended control, and the tip should sweep through a coherent region. Do not assume that a clean hand path guarantees a clean weapon path. If the blade changes orientation unexpectedly between key poses, the tip can draw a loop or cross the body even while the wrist appears smooth. That is a geometric consequence to test on the actual rig.

### Poses establish the action's meaning

The 30-second sample presents a stylized muscular swordsman in a turned upper-body pose. The 180-second sample shows a broad stance with the sword raised overhead. At 620 seconds, the character appears in a wide, low arrangement with the blade angled across the frame. These are useful contrasts in silhouette: compressed preparation, large extension, and a grounded finishing attitude. The samples do not establish their exact order within one continuous action, so they should not be treated as a recovered shot list.

The original exercise is to choose three meaningful sword poses before drawing or inspecting paths. Specify where the attack begins, what direction the blade crosses, and how the body recovers. Then use the path to check whether the interpolation preserves that intention. If the key poses themselves do not communicate the action, motion-path refinement will only produce a smoother version of an unclear performance. This is especially important for block rigs, where fewer articulated joints make the arrangement of large masses more decisive.

### Spacing versus curve appearance

The 60-second image displays several rows of colored dots and lines, while the 80-second image combines graph curves with the character. These are visible teaching devices about motion, but this study does not reproduce the presenter's spoken explanation. A useful independent application is to distinguish a path's shape from the spacing of samples along it. A smooth arc can still have uneven speed, and evenly spaced positions can travel along an inappropriate shape. Both affect how a strike feels.

When reviewing an original action, ask two separate questions. Does the body or weapon follow the intended route? Does it travel along that route with the intended change of speed? A circular-looking trace is not automatically good, and a straight segment is not automatically bad. A thrust may need a direct line. A recovery may curve around the body. The purpose of the tool is to make those choices visible, not to force every movement into a decorative arc.

### Camera-relative evaluation

The diagnostic viewport provides a broad view of the character, while the opening rendered sample emphasizes the upper body. A motion path can look orderly in one projection and collapse into a tangled shape from the shot camera. For a cinematic, review the action from the final camera as well as from a neutral side or top view. The final camera determines whether the sword crosses the face, whether the torso blocks the hand, and whether the anticipation is visible.

This is a useful place to separate cinematography from animation correction. If the action is spatially coherent but hidden by the chosen angle, adjust the camera or pose staging. If the blade actually intersects the body, a new camera merely hides the defect. A camera orbit can reveal the strike's depth, but it also changes screen direction. Plan that relationship deliberately, particularly when the viewer must understand an attacker and an opponent within a short ultimate sequence.

### A practical path-review session

Create a single original slash with a neutral opponent proxy. First block the attack and reaction without effects. Mark the intended contact region and verify that the blade reaches it. Next inspect a suitable path for the controlling hand and, where the rig permits, a diagnostic point near the weapon tip. Identify unexpected reversals, excessive reach changes, and places where the tip crosses the character. Correct the underlying pose or interpolation, then update the diagnostic display according to the Blender version being used.

Render two versions after the correction: one with the path overlay for review and one without it for performance evaluation. Add a simple trail only after the unadorned action reads. The trail should describe the weapon's travel, not introduce an unrelated curve that contradicts it. If the desired effect needs a different arc, decide whether the animation or the effect concept should change. Keeping those decisions aligned prevents attractive VFX from becoming evidence of impossible weapon placement.

### Limits and completion criteria

The visible character has detailed clothing, hair, and a long weapon, but the footage does not provide a topology inspection. Smooth rendered forms and a clean viewport silhouette do not establish deformation quality at every pose. Check the actual model at shoulder extremes and around the weapon grip. For Roblox, verify the imported result rather than assuming that Blender controls or motion-path displays are runtime data. This reference is valuable because it turns trajectory into a reviewable object; it does not replace gameplay testing, contact validation, or an animator's judgment about which irregularities are expressive and which are accidental.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Weapon arcs and motion spacing](../../../../14%20Studio%20Production/Knowledge/Concepts/Weapon%20arcs%20and%20motion%20spacing.md)
- [Hand and weapon ownership](../../../../14%20Studio%20Production/Knowledge/Concepts/Hand%20and%20weapon%20ownership.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
