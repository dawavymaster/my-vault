---
title: "R029 — Batman super and mechanical choreography"
tags: [research, animation, batman, cutscenes, contact]
date: 2026-10-14
---

Related: [Reference index](../Reference%20index.md)

Evidence: [owner-provided Injustice recording](../Media/R029/reference.mp4), [contact sheet](../Media/R029/contact_sheet.jpg), [vehicle staging frame](../Media/R029/0012.324s.jpg). Original uploader URL is unverified; a recording watermark is visible. Metadata: 1280 × 720, 18.78 seconds, reported 29.97 fps. Sixteen evenly distributed samples were inspected, with the 12.324-second frame enlarged. FFmpeg emitted an H.264 reference-frame warning during extraction; the inspected samples remained interpretable, but this is not a guarantee of perfect decoding. No continuous playback, audio audition, rig inspection, or frame-accurate contact measurement was performed.

### A chain of actions with a mechanical payoff

The recording shows Batman and Wonder Woman in a neon-lit urban fighting arena. The sampled sequence moves from normal side-on gameplay to Batman's close activation pose, then to close combat views, and finally to a wide vehicle event. Its value as a reference is the relationship between intimate bodily action and a larger mechanical intervention. The Batmobile is more effective because the viewer has already seen the opponent's position and Batman's control of the exchange. A vehicle appearing without that setup could feel like an unrelated effect passing through the scene.

At 12.324 seconds, the vehicle enters from the left while Wonder Woman stands on the right. Batman is elevated above the car's path. The wide frame contains all three important participants, so their spatial relationship is immediately legible. That picture explains the action more clearly than a sequence of isolated close-ups would. For an original Batman ultimate, this is the essential staging problem: preserve a readable route for the car, a readable target position, and a believable reason that Batman is clear of the route.

### Contact and reaction as paired performances

The 6.456-second sample places Batman farther left while the opponent is bent forward in the foreground. At 7.629 seconds, her torso is more upright and her head is tilted back, with Batman's cape and body occupying the near left. At 8.803 seconds, a bright contact-like highlight appears near the upper torso while Batman is elevated behind or beside her. The samples show distinct reaction shapes, but not the exact cause or contact frame of each. A production recreation should never fill those gaps by assuming that any nearby fist position is physically correct.

Animate the two characters as one interaction. Decide where force enters the opponent's body, which mass moves first, and which support is lost. A chest reaction should not look identical to a shoulder pull or a leg sweep. The opponent's head, chest, pelvis, and feet should produce a coherent chain rather than rotating simultaneously by unrelated amounts. In Blender, view the action both from the final shot camera and from a neutral side view. The dramatic camera can exaggerate the impact, but the side view should still reveal a plausible relationship between the bodies.

### Batman's attitude and silhouette

The activation close-up at 2.934 seconds emphasizes Batman's chest, shoulders, cowl, and raised arm. His broad cape creates a surrounding dark shape, while the chest mark and bright backlight separate the figure from the arena. At 5.282 seconds, another close view gives the cowl and shoulder armor prominence. These are controlled authority poses, not merely pauses between attacks. Their appeal comes from a firm body arrangement and a deliberate camera relationship. An original rooftop opening could use that same principle without reproducing the exact shot.

For the requested Gotham presence, let the environment establish height and danger while Batman remains composed. A small head turn or shift of gaze can carry intention if the silhouette is already strong. Avoid filling every quiet moment with idle arm motion. Stillness is useful when the cape, distant city, or rain supplies secondary movement. The key is that the pose must feel supported: a foot on a ledge should have a credible contact, and the torso's weight should relate to that support instead of floating above it.

### The car is an animated character too

The vehicle frame reveals a long low body, visible wheels, a bright front shape, and a dust or smoke trail near the road. Those forms establish weight and direction. A new Batmobile should not behave like a rigid prop sliding on a straight tween with its wheels ignored. The animator must coordinate travel, wheel rotation, body attitude, and the moment at which Batman clears its path. These are proposed production requirements, not verified details of the source's rig.

Build a simple vehicle proxy first. Check the ground clearance, the wheel contact line, and the silhouette from the intended low camera. If the vehicle crosses a sloped or uneven road, determine whether the body follows that surface or whether the scene uses a deliberately simplified lane. A visible mismatch between wheels and ground can undermine an otherwise polished character animation. The final model's topology should support clean wheel silhouettes and purposeful panel edges, but the recording provides no wireframe evidence from which to infer how those surfaces were constructed.

### Environment and camera continuity

Neon signage, wet-looking pavement, a dumpster, overhead structures, and warm pools of light create a layered urban setting. Those elements are not all equally important. The brightly lit opponent and the vehicle route remain the main event, while the background gives depth and local color. The repeated side-on arena view also provides a stable spatial reference after the closer views. A new cutscene can change camera height and angle aggressively if it periodically restores a clear relationship between the participants.

For a Gotham version, choose a small number of strong landmarks: a roofline, a bridge or elevated structure, and the car's approach corridor. Reuse those landmarks across shots so the viewer can understand where Batman moved. A dramatic rooftop introduction followed by a street-level vehicle event needs an explicit spatial transition, such as a descent or a cut that preserves a recognizable landmark. Otherwise the scene may look impressive in isolated images but feel disconnected when assembled.

### Two practical animation exercises

First, create a neutral two-character interaction ending in a knockback. Use no cape simulation, no vehicle, and no camera shake. Test whether the opponent's reaction follows the attack's direction and whether the attacker's recovery maintains balance. Then add a cape pass whose broad motion reinforces the body rather than obscuring the contact. This isolates the primary performance from secondary motion.

Second, stage a vehicle pass with three proxies: Batman, opponent, and car. Begin with a wide camera similar in informational purpose to the 12.324-second image. Establish the car's route and Batman's clearance before adding any close inserts. Render a version with simple colored boxes to verify spatial clarity. Only after that works should the sequence receive detailed wheel motion, surface materials, smoke, sparks, and dramatic lighting. The wide shot is a diagnostic tool as much as a cinematic choice.

### Review boundaries

The clip supports analysis of staging, pose contrast, and the integration of a vehicle into combat. It does not establish the source's animation system, exact frame timings, or physical realism. The eventual Roblox implementation needs separate checks for avatar scale, cape clipping, contact alignment, camera reset, and cancellation. Keep damage logic independent of the visual recording's hit counter. A polished reference can inspire the choreography while the game's own systems determine safe, responsive, and consistent runtime behavior.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Shot purpose and spatial continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Shot%20purpose%20and%20spatial%20continuity.md)
- [Hand and weapon ownership](../../../../14%20Studio%20Production/Knowledge/Concepts/Hand%20and%20weapon%20ownership.md)

Compare the evidence with:

- [Small prop contact and large mechanical action](../../../../14%20Studio%20Production/Knowledge/Comparisons/Small%20prop%20contact%20and%20large%20mechanical%20action.md) — Compare object ownership at hand scale with clear routes at vehicle scale.
- [R043 Charge mechanical contact and restrained acting](R043%20Charge%20mechanical%20contact%20and%20restrained%20acting.md) — Compare object ownership at hand scale with clear routes at vehicle scale.
- [R050 Snow acting workflow and hand contact](R050%20Snow%20acting%20workflow%20and%20hand%20contact.md) — Compare object ownership at hand scale with clear routes at vehicle scale.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
