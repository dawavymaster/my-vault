---
title: Showcase driven VFX brief
tags: [prompting, vfx, showcase, quality]
date: 2026-10-15
---

# Showcase driven VFX brief

Related: [Production master prompt](AAA%20production%20master%20prompt.md) · [Showcase studies](../Studies/TikTok%20showcases%20and%20layered%20effects.md)

Use this specialized brief with an explicitly authorized VFX research or implementation task. Select only the sections relevant to the requested effect. The ambition is cinematic AAA presentation with readable, polished and measured gameplay behavior; the process must remain adaptable to the hero and move.

## Define the effect before choosing a technique

Describe the ability as an action with a beginning and an ending. Identify its source, direction, travel behavior, contact event and residual effect. If it is a beam, state whether it persists or pulses. If it is an explosion, state whether its strongest shape expands outward, upward or along a surface. If it is an aura, state whether it communicates an idle identity, a temporary buff, a charge state or a dangerous active ability. These distinctions control the visual hierarchy and the cleanup requirements.

Write a one-sentence visual target that remains meaningful without adjectives such as epic or insane. For example: “A narrow violet core compresses between the hands, releases along a visible curved path, and breaks into a short-lived spiral at the target while leaving both characters readable.” Then enrich it with material, color, rhythm and scale. Keep the primary sentence as the review anchor. If later layers no longer support that action, simplify them.

## Choose references for appearance as well as instruction

Search finished showcases, cinematic sequences, ability previews, developer reels, animation tests and film effects. Tutorials are one source category, not the whole collection. Prefer examples in which the primary shape is clearly visible, the anticipation and release can be compared, and the effect is shown in an environment or against a character. Use promotional thumbnails as discovery signals only; open the actual clip before judging the effect.

For each selected reference, record one visible feature to study. A useful reference list says “strong separation between dark core and bright edge,” “clear upward surge before radial expansion,” or “small sparks follow the main body instead of competing with it.” A list that only says “cool VFX” is not ready for production. Also note whether the result is a rendered film shot, a composited preview, a tool viewport or actual gameplay. These presentation contexts imply different uncertainties.

Keep the artist's result separate from the reconstruction hypothesis. A luminous ribbon may suggest a trail, animated mesh, beam or composited element; appearance alone cannot prove which one it is. Write “proposed reconstruction” when choosing a technique from the image. Confirm the relevant Roblox feature through current primary documentation before presenting an engine-specific method as reliable.

## Build a hierarchy of forms

Layer one is the identifying form: the beam, arc, wave, shell, column, construct, claw, blade or moving mass that tells the viewer what the ability does. Layer two supports its volume and direction. Layer three marks contact, friction or secondary energy. Layer four provides restrained atmosphere and residual motion. These are design roles, not a requirement to use four render objects. One carefully authored object may serve multiple roles; several emitters may serve one role.

Give each layer a different job in time. A charge layer can contract before release. The main form can accelerate toward its destination. Contact accents can expand quickly and disappear sooner than a faint residual trail. Avoid assigning the same scale curve and fade to every layer unless synchronized movement is the intended visual idea. Correlated layers often read as one uniformly expanding blob.

Describe the edge treatment. A clean edge can imply control or a hard construct. A broken edge can imply turbulence or unstable energy. A heavy opaque interior can imply solid mass. A translucent interior can reveal internal motion but may also weaken the silhouette. Choose the material behavior that suits the character instead of making every effect glowing, transparent and noisy at once.

## Make timing inspectable

Create a short timing table with named beats: preparation, charge, release, travel, contact and decay. Use proposed durations only after establishing the gameplay window. Specify which beats are optional and which must remain synchronized with the authored motion. If an effect should respond to a confirmed hit, describe how a miss differs. If a cinematic effect is cosmetic, keep it separate from authoritative damage and target validation.

Test the critical moment with the camera held still. Confirm that the viewer can identify the direction and contact point before adding shake, zoom or impact-frame treatment. Then add those presentation elements in isolation and compare the result. A stronger-looking effect must not make an opponent’s response less readable during ordinary play. The current project allows stun and knockdown only on G abilities; an ordinary hit flash is cosmetic feedback, not a control lock.

## Preserve depth and the owner's art direction

Use authored geometry for the effect body where the owner requires a physical, three-dimensional look. Research nonmesh techniques for suitable supporting layers, and propose hybrids when they improve the result. Do not quietly replace a modeled construct with a flat billboard. At the same time, do not assume every spark or faint accent requires its own complex mesh. The choice should follow the shape, viewing angles, lifecycle and measured cost.

For a blade-like wave, inspect the side view as well as the hero shot. For a sphere or shield, check whether surface detail gives enough depth without hiding the character inside. For a ground ring, test sloped surfaces and edges rather than assuming a flat plane. For a large vertical effect, review the camera from below and above. A form that collapses at the normal combat angle needs redesign before additional decoration.

Keep Figma work appropriate to flat graphics, masks, line motifs, symbols and interface presentation. Keep Blender responsible for the necessary geometry, animation and three-dimensional material preparation. Record which file owns each component so a later revision does not require rebuilding the entire effect. Do not claim a tool was used when the deliverable is only a written specification.

## Design for different visual contexts

Make separate review captures for bright and dark arenas. Check the same effect against a sky, masonry, foliage or other relevant backgrounds. The brightest highlight should not erase the primary color. The darkest region should not disappear so completely that the viewer sees only unrelated sparks. Keep recognizable visual landmarks around the combatants when a large cinematic effect occupies much of the screen.

Prepare a reduced-detail version that preserves gameplay information. Reduce optional wisps, sparks, secondary rings or fine patterns before removing the main direction cue. Ensure the lower-detail version communicates the same important timing. Do not assume that a reduced particle rate alone produces an acceptable fallback; it may accidentally remove the only visible attack tell.

Review multiple simultaneous instances. The single-effect beauty shot is only one condition. Several individually attractive effects can combine into a white fog, a wall of transparency or conflicting motion. Plan how the most important local attack remains distinguishable. Any priority or culling behavior is a proposed system change that requires authorization and testing, not an automatic consequence of this brief.

## Define cleanup and failure behavior

Every layer needs a finite lifetime or a clear owner that ends it. A persistent aura should stop when its state ends. A projectile presentation should stop when its tracked object is gone. A cinematic effect should restore any temporary camera, lighting and input changes even if canceled midway. Define the response to a missing texture, unavailable animation, removed target, destroyed attachment or map transition.

Test repeated activation rather than only the first successful play. Inspect whether lights, sounds, connections, clones, attachments or particles remain after the intended cleanup point. If objects are reused, verify that their prior color, transparency, scale, orientation and emission state are reset. A stale pooled effect is still a defect even when it reduces allocation.

## Evaluation and revision

Use five separate judgments: identity, readability, motion, integration and cost. Identity asks whether the effect belongs to this hero. Readability asks whether its direction and gameplay meaning remain visible. Motion asks whether the temporal structure feels intentional. Integration asks whether it fits the character, map, camera and actual action. Cost asks whether measurements under representative conditions support the chosen detail. Do not hide a failure in one category behind a high score in another.

After the first pass, identify the single most damaging visual flaw. Examples include a weak silhouette, no contrast between charge and release, a contact burst that arrives too early, a beam emerging from the wrong hand, or residual smoke obscuring the next move. Fix that cause and compare the same view again. Keep the review capture and the explanation of the improvement. Repeat for the next substantial flaw; avoid endless micro-adjustments without a stated purpose.

Deliver the editable effect specification or authorized implementation, reference links, evidence of what was actually reviewed, a concise layer and timing table, the cleanup contract, and the real validation result. State unresolved limitations precisely. The goal is extremely polished work that can survive inspection and play, not a claim of perfection based on a single attractive preview.
