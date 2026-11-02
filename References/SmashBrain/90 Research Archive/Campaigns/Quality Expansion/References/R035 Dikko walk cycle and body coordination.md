---
title: "R035 — Dikko walk cycle and body coordination"
tags: [research, animation, blender, locomotion, overlap]
date: 2026-10-14
---

Related: [Reference index](../Reference%20index.md)

Source: [Dikko — How to Fix BAD Walk Cycles](https://www.youtube.com/watch?v=bNNL0tW0oh8). Evidence: [recording](../Media/R035/reference.mp4), [contact sheet](../Media/R035/contact_sheet.jpg), [2950-second foot-path view](../Media/R035/2950.000s.jpg). The recording is 1280 × 720, 5528.16 seconds, reported 30 fps. Sixteen targeted samples spanning 125–5250 seconds were inspected, plus one enlarged interface frame. This is not a claim to have watched the entire long tutorial or heard its explanations. Chapter metadata guided sampling; the analysis below distinguishes visible evidence from proposed exercises.

### A walk is a coordinated body performance

The demonstration character has long legs, a narrow waist, broad upper-body shapes, and a conspicuous hanging hair or head-accessory form. The 125-second sample displays a labeled before-and-after comparison, but a still image cannot establish which version moves better. The useful visible fact is that the same stylized character is being examined as a complete performance. Later samples move between the pelvis, chest, feet, arms, and secondary shapes. That sequence of inspection areas is a helpful model for review: locomotion quality cannot be reduced to the feet alone.

For SMASH Universe, a walk needs to preserve character identity while maintaining credible support. A heavy armored hero, a nimble acrobat, and a composed martial artist can share the basic requirement of alternating support without sharing the same torso attitude or arm rhythm. The animator should define the character's intention before tuning every channel. Otherwise a technically regular cycle may feel anonymous, which is a different failure from foot sliding but still weakens the game's appeal.

### Pelvis and chest as linked masses

At 550 and 800 seconds, the viewport is closely framed around the hips and torso, with curve editors below. At 1400 seconds, the torso is viewed from an angle while a repeated curve shape is visible. At 1850 and 2100 seconds, the upper body and long hanging shape become more prominent. These samples show the animator examining different body regions, but they do not reveal the full timing relationship between them. It would be inaccurate to assign a precise phase offset from these stills.

A useful original exercise is to animate the pelvis and chest as separate but related masses. First establish the support transfer with the pelvis. Then add a restrained chest response that helps the body balance and express attitude. Compare a version in which both masses rotate identically with one in which the chest responds differently. The goal is not to add maximum twist. It is to make the upper body feel connected to the legs without moving like a single rigid plank. On an R6-style rig, even small torso changes can materially improve the sense of weight.

### The foot path is a separate problem

The enlarged 2950-second frame shows a leg in side view with a green path and a rectangular control near the lifted foot. The path rises away from the ground region and returns toward it. This is visible evidence of a trajectory inspection. It does not prove the exact contact interval or whether the foot remains stationary in world space. The path's value is that it makes clearance and approach direction visible. A lifted foot that barely clears the ground may appear to scrape; an excessively high arc can turn an ordinary walk into a march.

For a new cycle, establish the supporting interval first, then shape the airborne interval for the intended gait. Check the heel or front edge as appropriate for the rig's foot construction. A rigid block foot may require a different visual compromise from the modeled foot in the tutorial. Avoid copying the source's proportions or path height. Instead, ask whether the foot's route supports the character's speed, leg length, and personality. The answer should be reviewed in motion and at the game's usual camera distance.

### Why the full-body view stays important

Several samples show a detailed editor view on one side and a smaller full-body preview on the other. That arrangement is valuable because local corrections can change the overall performance. A pelvis adjustment may improve balance but make the head bob distractingly. A foot-path correction may increase clearance but create an exaggerated knee silhouette. A secondary hair motion may look attractive close up while distracting from the main walk at gameplay scale.

Maintain both a diagnostic view and a presentation view during an original refinement pass. The diagnostic view should reveal contacts, control relationships, and any geometry intersections. The presentation view should answer whether the character feels intentional and readable. Neither view is sufficient alone. A technically tidy graph does not guarantee an appealing walk, and an attractive small preview does not prove that the foot contacts or costume clearances are correct.

### Overlap without wobble

At 5250 seconds, the long hanging shape behind the character is prominently visible while the full-body preview shows the walk pose. This offers a useful secondary-action problem even though the samples do not establish the exact motion. A loose accessory can reinforce direction and rhythm, but it can also make the character feel unstable if it moves with unrelated energy. The body should supply the reason for the accessory's response. Its motion should not compete with the head or hands during an important action.

Try a walk with the secondary shape temporarily rigid. Approve the main body rhythm first. Then add a restrained response to direction changes and body acceleration. Compare it with a deliberately excessive version. The exercise teaches the difference between overlap that supports weight and motion that merely makes the screen busier. In a game, also consider the accessory's silhouette during turns and stops, because a loop that looks good in steady travel may intersect the body when movement changes abruptly.

### Improving a cycle without rebuilding everything

The title promises correction of an existing walk, and the sampled editor views are consistent with a refinement workflow. For the project, begin with the largest visible cause rather than replacing every animation. If the feet slide, examine root travel and support timing. If the body looks stiff, inspect the relationship between pelvis, chest, and head. If the walk feels floaty, examine support transfer and vertical motion. If it looks noisy, reduce unnecessary competing actions before adding more keyframes.

Batch related changes so their interactions can be judged together. A pelvis correction may require a foot adjustment, and a new foot path may change the chest balance. Review walk, start, stop, and turn behavior as a connected set. The exact runtime blending method depends on the existing game systems; this tutorial does not authorize a migration to a different animation architecture. Preserve the game's current rig and controls unless a separately scoped implementation task establishes a reason to change them.

### Modeling implications and evidence limits

The character's stylized proportions and smooth surface shading are visible, but its production topology cannot be evaluated from these samples. A narrow joint region can look clean in a neutral pose and pinch during a deep bend. Test the actual mesh at the intended animation extremes. Costume details and hanging shapes should be checked for intersections from both the gameplay camera and any cinematic close-ups. More subdivisions are not a substitute for a shape that deforms coherently.

The completion standard is a cycle whose support, body rhythm, and personality remain clear after import and during actual play. Test speed changes and transitions rather than approving only the looping editor preview. The study's value is its broad view of locomotion as coordinated body behavior. It does not establish that the sampled before-and-after comparison was measured, that every recommended tutorial operation applies to the current Blender version, or that a polished walk alone solves stopping, turning, jumping, and networked movement.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Support contacts and root motion](../../../../14%20Studio%20Production/Knowledge/Concepts/Support%20contacts%20and%20root%20motion.md)
- [Signature motion and power shape](../../../../14%20Studio%20Production/Knowledge/Concepts/Signature%20motion%20and%20power%20shape.md)

Compare the evidence with:

- [Foot contact versus whole body coordination](../../../../14%20Studio%20Production/Knowledge/Comparisons/Foot%20contact%20versus%20whole%20body%20coordination.md) — Compare local support-point stability with coordination across the whole body.
- [R032 Joey Carlino foot contact study](R032%20Joey%20Carlino%20foot%20contact%20study.md) — Compare local support-point stability with coordination across the whole body.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
