---
title: "Parkour trajectories and changing support for rigid avatars"
date: 2026-10-17
tags: [animation, r6, real-motion, parkour, sampled-reference]
status: researched-proposed
implementation: false
continuous_viewing: false
audio_reviewed: false
---

# Parkour trajectories and changing support for rigid avatars

## Evidence and question

What makes an acrobatic route look like a connected performance instead of disconnected flips? [World Gymnastics' Elis Torhall qualification run](https://www.youtube.com/watch?v=z1w7HyrEL40) is titled for the 2024 Parkour Worlds in Kitakyushu; the upload date is 2025-06-17. Its metadata identifies the FIG event as 2024-11-15–17. Keep event date and upload date separate. The channel description links the federation's website. A [federation announcement](https://www.gymnastics.sport/site/news/displaynews.php?urlNews=3800280) identifies youtube.com/gymnasticschannel as its channel; that matches this uploader. The announcement's indexed text was available, although the live news template sometimes returned an unpopulated shell.

Observed samples: the athlete prepares on the upper platform at 13.000–14.000 seconds, changes body orientation at 14.280–15.280, and is partly obscured at 15.520. In the later sequence, hands meet the platform edge around 27.160–27.280; the body moves onto the platform by 27.520–27.640. At 28.000–28.160 both hands are on the next raised surface while the torso and legs project across it. Rotation and descent follow at 28.400–29.000, with occlusion. These samples do not establish a named trick, calibrated trajectory, or exact contact forces.

Evidence sheets: [Opening sequence](Media/z1w7HyrEL40/Frames/opening-drop-13-17.jpg) · [Changing hand and foot support](Media/z1w7HyrEL40/Frames/hand-support-27-29.jpg). No playback or audio was reviewed.

## Original production guidance: write the support story first

A route can be described as a sequence of support opportunities. The character starts on a surface, releases it, uses or passes an obstacle, and acquires another support. That description is more useful for a rigid avatar than a list of spectacular trick names. Draw the route with surfaces, heights, and intended contact regions. Then label which body part explains each transition. The animation should make the support story understandable even when the character's limbs are block-shaped.

Separate root travel from body rotation. A flip can rotate rapidly while its overall travel follows a simpler path. If root translation is derived from every limb key, the route can wobble whenever the pose changes. Conversely, a perfectly smooth root curve does not guarantee limb clearance. Keep the travel path, facing/rotation plan, and contact constraints visible as separate authoring decisions. Review their combination only after each has a clear purpose.

Do not reconstruct the source's world-space trajectory from the contact sheet alone. The camera pans, changes framing, and observes a three-dimensional course through perspective. The athlete's apparent size and screen position therefore mix body travel with camera motion. Use the source to identify ordering and visible support changes. If exact spatial reconstruction is needed, obtain calibrated views or deliberately stage a new scene with known dimensions; label that as a new experiment.

## Adapting hand support to R6

The reference uses articulated shoulders, elbows, wrists, fingers, hips, knees, and ankles. R6 does not contain those distal joints. A rigid arm can present an end surface near a ledge, but it cannot independently flatten a palm while bending an elbow. Choose a reachable approximation and evaluate the silhouette. A hand-support illusion should not force the arm through the ledge or make the whole body jump when a constraint activates.

Design a contact-entry pose, a maintained-contact pose, and a release pose for each support. Identify the intended world or surface-local witness. If two arms contact different points, check whether the torso and shoulder transforms can satisfy both without stretching. If not, alter body spacing, use one clearer contact, or change the staged route. An animator should explain the compromise rather than pretend the reference's anatomy exists on the target rig.

For crouched preparation or landing, follow the owner's tucked-leg standard. Lower the authored body and use forward/back leg pitch with intentional upper-leg overlap. Do not create a wide sideways split as a substitute for knees. A compact pose can help the silhouette clear an obstacle, but the actual block geometry still needs a clearance check. Intentional overlap inside the character does not mean the feet may pass through the course.

## Make the course serve the animation question

In a proposed offline test scene, begin with a single low obstacle and a visible landing area. Avoid designing an enormous traversal system to answer whether a hand contact reads correctly. Use the actual avatar dimensions and one planned route. Show a side view for clearance, a top view for lateral placement, and a gameplay view for readability. This scene is an animation diagnostic, not permission to replace the game's map or movement controller.

Build the sequence in stages: approach, anticipation, departure, support transfer if needed, airborne orientation change, arrival, and recovery. Not every move needs every stage. A simple jump may have no hand support, while a vault-like staging may contain a brief one. Explicitly omit irrelevant stages rather than forcing a generic template onto all actions. The goal is a coherent event chain, not maximum phase count.

For a cinematic, decide whether the camera reveals the next destination early or follows the performer into discovery. Revealing it early can make the route easier to understand; hiding it can create surprise but risks making the landing arbitrary. Test both as staging proposals. The source footage is a competition presentation and does not dictate the best camera for a player-controlled arena. Do not confuse a broadcast view with a gameplay-camera specification.

## Timing, stylization, and cancellation

A proposed anime adaptation may enlarge a preparation, accelerate the visible rotation, or hold an appealing airborne silhouette. Record those deviations separately from observed source time. If a hold changes the apparent travel, decide whether it is a cinematic exaggeration or a physical gameplay action. Do not secretly use time manipulation that changes hit registration or player control merely to make the pose attractive.

Plan cancellation destinations for the system that will eventually own the move. A visual study can name the intended destinations without implementing them: before departure, return to an ordinary stance; during an authorized cinematic, use its approved exit; after arrival, blend into the existing movement state. These are design questions to resolve with the actual controller. This note makes no live changes and does not claim its proposed state transitions are already supported.

Keep non-mesh accents subordinate to the route. A streak can reinforce the travel direction, while a particle burst can mark arrival, but neither should conceal the contact region throughout the decisive moment. Physical obstacles and props are geometry, not automatically prohibited VFX meshes. Green Lantern constructs remain the documented effect exception. Do not turn the non-mesh preference into an invented ban on physical map structures.

## Claude prompt and acceptance

Ask Claude: “Use the Torhall samples to identify visible support changes and occlusions. Design one original rigid-R6 traversal study with a clear destination, feasible arm contact, planned foot placement, and the owner's crouch treatment. Show what comes from the source and what is stylized. Do not name an acrobatic technique without evidence, reconstruct world distance from a moving camera, or invent wrist and knee joints.”

Reject body teleportation at contact, unexplained changes of travel direction, a supporting hand that floats above the surface, a held pose that clips the course, or an invisible landing destination. Require fixed-camera playback and the intended presentation view. No ordinary traversal or strike may acquire opponent control denial; G retains that exclusive authority.

The current evidence is sampled imagery with exact decoded timestamps. It is sufficient to formulate production questions and pose proposals, not to certify smooth movement, safety of real acrobatics, native Roblox behavior, or collision correctness. Those require the eventual animation and its own tests.

## Related production notes

- [Owner requirements for crouches and kicks](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Translate human and mocap reference into deliberate R6 staging](06%20Translate%20human%20and%20mocap%20reference%20into%20deliberate%20R6%20staging.md)
- [Boxing guard and weight transfer as a readable R6 performance](01%20Boxing%20guard%20and%20weight%20transfer%20as%20a%20readable%20R6%20performance.md)
- [Landing and deceleration as contact then settling](04%20Landing%20and%20deceleration%20as%20contact%20then%20settling.md)
- [Comparing world arcs with camera-space arcs](../../Development%20Studies/Animation%20and%20rigging/Comparing%20world%20arcs%20with%20camera-space%20arcs.md)
- [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Two-actor contact as a shared spatial solve](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
