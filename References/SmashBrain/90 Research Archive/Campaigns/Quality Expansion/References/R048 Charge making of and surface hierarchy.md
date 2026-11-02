---
title: "R048 — Charge making of and surface hierarchy"
tags: [research, blender-studio, modeling, facial-animation, production]
date: 2026-10-14
---

Related: [Reference index](../Reference%20index.md)

Source and attribution: [Making of CHARGE — Blender Studio](https://video.blender.org/videos/watch/d06afb85-ecea-4df6-be75-005a7954a93c), [saved metadata](../Media/R048/source.json). Evidence: [video](../Media/R048/reference.mp4), [contact sheet](../Media/R048/contact_sheet.jpg), [190.783-second sculpt view](../Media/R048/0190.783s.jpg). Representation: 1280 × 720, 678.34 seconds, 24 fps. Sixteen samples and one enlarged image were inspected. Interview speech, continuous demonstrations, and production files were not reviewed. This study does not attribute untranscribed statements to interviewees. API license metadata is unspecified.

### The face has several levels of information

At 190.783 seconds, a gray sculpted head fills the Blender viewport. The mouth is open, the brows are strongly shaped, and the cheeks, nose, forehead, and eye sockets have clear larger forms beneath fine wrinkles. At 233.179 seconds, a rendered close-up adds skin color, eyes, eyebrows, and facial hair. At 360.368 seconds, another close view emphasizes the cheek, nose, and beard. These images show different representations of the same general character design. They are useful for separating large form, expression, surface detail, and final shading.

The practical lesson is that wrinkles are not the foundation of a convincing face. The brow mass, cheek volume, mouth opening, and head silhouette must already support the expression. Fine detail can make an established form richer, but it can also distract from a weak structure. For the game's stylized characters, the correct target may be much simpler than this realistic face. The transferable principle is the order of attention: major shapes and expression first, smaller surface information second.

### A sculpt view is not a topology audit

The enlarged image shows sculpting tools and a brush circle over the forehead. It does not show a clean retopology wireframe or a complete deformation test. Therefore, it would be incorrect to infer edge-loop quality or game-ready polygon density from the visible wrinkles. A high-detail sculpt and an animation-ready model are related production stages, but they are not interchangeable. The final asset must support the required movement as well as the desired surface appearance.

For a new character, define the expressions and joint extremes the model must survive. Test those shapes before investing heavily in microdetail. A mouth that opens convincingly in one sculpted expression may still require careful construction to transition through intermediate states. A shoulder that looks anatomically plausible in a neutral pose may pinch under a raised arm. Use the actual deformation requirements to guide topology rather than assuming that a dense mesh is inherently superior.

### Comparing representations exposes different problems

The 21.198-second sample places a face texture-like image beside a shaded head in Blender. The 275.576-second sample shows a workstation with a stylized viewport head and body. The 402.764-second sample shows a brightly colored technical view with nodes or data panels. These samples demonstrate that production work uses representations that look very different from the final film. Each can expose a different class of problem: surface coverage, expression shape, scene organization, or rendering behavior.

An original quality review should preserve that separation. Inspect a neutral material version for form, a texture view for alignment and seams, a deformation view for joint behavior, and a final-lighting view for presentation. Do not ask one beauty render to answer every question. A dramatic light can hide an unwanted surface transition, while a neutral view can make an intentional stylized shading choice look unremarkable. The reviewer needs to know what each image is intended to validate.

### Mechanical environments need large-scale coherence

At 105.991 seconds, a pale industrial interior is shown with repeated ceiling or wall forms and a central mechanical structure. The image has a coherent architectural rhythm before detailed material color is considered. At 63.594 seconds, a broader environment uses rock forms and a luminous vertical feature. These are useful examples of staging through large shapes. A detailed environment should first establish direction, scale, and usable space for the performance.

For a cinematic set, block the camera route and interaction surfaces before adding small greebles or clutter. Mechanical repetition can guide the eye toward the action, but too much identical repetition may flatten the image. Introduce purposeful breaks near the focal region. If a character must reach a console or collide with a machine, model that contact area to the required quality and clearance. Distant machinery can be simpler as long as its silhouette and lighting remain coherent.

### Facial detail and the intended display size

The rendered face close-ups contain subtle skin variation and many fine lines. Those details matter in a close film image, but a normal Roblox combat camera may not resolve them. A production decision should consider how often the asset is seen at close range and what visual style the game uses. Spending time on invisible pores while the hand floats above a weapon is a poor allocation of effort. The highest-value improvement is the one the player can actually perceive during the intended action.

A practical exercise is to render the same character at three sizes: cinematic close-up, normal gameplay distance, and a small roster thumbnail. Identify which features survive each reduction. Use that result to prioritize modeling and texturing work. The close-up may justify better eyelid shapes or mouth corners; the gameplay view may benefit more from a cleaner head silhouette and stronger costume color groups. The reference demonstrates a high-detail target, but it does not make that target appropriate for every character or shot.

### Production roles and review evidence

Later samples show people at workstations, a sound-design setting, and multiple review screens. Without listening to the interviews, this study cannot claim what each participant recommends. The visible context does show that the finished result involves more than a single modeling pass. Character, environment, animation, rendering, and sound are distinct concerns that meet in the final scene. A research package should keep their evidence separate so an attractive image is not mistaken for proof that every subsystem has been tested.

For the project's subagents, assign concrete review responsibilities. One can inspect pose and contact, another camera and composition, and another asset consistency or runtime behavior. Require each to report observed defects with a frame, image, or reproducible test. Avoid parallel agents independently changing the same asset without coordination. The useful result is complementary evidence that supports a coherent revision, not a large volume of overlapping opinions.

### An original model-quality exercise

Choose one existing hero head or prop and define a small improvement target visible in the intended shot. For a head, it might be a cleaner brow silhouette or a mouth shape that retains volume. For a prop, it might be a rounded edge that shades smoothly without losing a hard mechanical boundary. Produce neutral and final-lighting comparisons, then test the relevant animation extremes. Record what improved and what remains unverified.

This making-of study encourages disciplined separation of form, detail, deformation, and presentation. It does not supply a verified topology recipe, exact brush settings, or current Blender commands. The source scene was not opened, and no claims are made about the complete production process beyond the inspected images and saved official metadata. The useful standard is a model whose visible quality remains coherent when it moves, changes lighting, and appears at the player's actual viewing distance.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Texel density and material responsibilities](../../../../14%20Studio%20Production/Knowledge/Concepts/Texel%20density%20and%20material%20responsibilities.md)
- [Export contracts and round trip checks](../../../../14%20Studio%20Production/Knowledge/Concepts/Export%20contracts%20and%20round%20trip%20checks.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
