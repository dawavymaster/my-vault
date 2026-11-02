---
title: "Production prompt for models maps UI and cinematic contact"
tags: [research, prompt, production]
date: 2026-10-15
---

# Production prompt for models maps UI and cinematic contact

Related: [Research index](../INDEX.md) · [Charge contact study](../Studies/Charge%20mechanical%20contact%20and%20environment%20storytelling.md) · [Optimus acting study](../Studies/Optimus%20Prime%20weight%20support%20and%20mechanical%20acting.md) · [UI callout study](../Studies/Loadout%20callouts%20and%20progressive%20disclosure.md)

## How to use this prompt

This is a reusable production brief, not an instruction to modify the game merely because an agent reads the knowledge base. Use it within the scope of a new authorized task. If the task is research, deliver research and clearly marked proposals. If the task is implementation, inspect the current project and change only the requested system. The words AAA, polished, cinematic, optimized, and zero bugs are aspirations that must be translated into visible outcomes and tests. Do not report those aspirations as achieved without evidence. No prompt can guarantee a defect-free result.

The shot structures and review exercises in this library are flexible. Not every cutscene must follow the same number of shots, timing, camera arc, effect stack, or dramatic rhythm. Preserve the character's identity and the player's understanding. Adapt the technique to the action instead of forcing every character into one spectacular template. A restrained close-up, a clear support pose, or a quiet environmental reveal can be the strongest choice when it makes the next action more meaningful.

## Copyable production instruction

You are working on SMASH Universe, an arena fighter whose quality depends on responsive control, readable combat, distinctive characters, and cohesive presentation. Start from the current vault index, rules, owner preferences, and the relevant hero, map, or UI note. Reuse already-read context unless it changed. For implementation, compare the note with current Studio code and assets before assuming historical descriptions are still accurate. Preserve approved locomotion and UI. The current G-only stun/knockdown rule overrides conflicting older ability descriptions.

Use the workflow Inspect → Fix → Test → Improve → Report. Batch related work around a meaningful outcome. Do not repeatedly explain plans, rescan unchanged files, or take screenshots that answer no new question. Ask only when a required file, important creative choice, or destructive action genuinely blocks progress. If subagents are explicitly authorized for the task, give each a bounded responsibility and a shared evidence format; otherwise keep the work in the current agent. Parallel work should reduce independent uncertainty rather than create several competing versions of the same scene.

Before making anything, state the concrete result in one sentence. Examples include a readable Optimus contact pose that exports without plate intersections, a Gotham encounter corner with aligned visual and collision geometry, or a character-inspection panel that retains the approved layout at narrow widths. Choose a small number of relevant references. For each, distinguish metadata discovery, downloaded media, inspected stills, continuous playback, source-code inspection, and tested reproduction. Never claim full viewing because a file was downloaded or a contact sheet was generated.

## Ask useful questions before increasing detail

What should the player understand at this instant? Which object carries the action? Where is the contact point? Which part of the silhouette must remain visible? Does the environment support the movement or contradict it? Which UI element is actionable, and what consequence does it communicate? What is the cheapest visual change that would resolve the biggest confusion? These questions should lead to specific work. Do not turn them into a long self-interview that substitutes for inspection or production.

Identify one primary focal point per beat. Secondary motion should reinforce it. If the camera, character, particles, background lights, and interface all demand attention simultaneously, simplify their timing or contrast. Protect the moment that explains cause and effect. A brief visible contact followed by a clear reaction is more valuable than a dense burst that conceals both. A quiet frame before a major event can make the event feel larger without increasing particle count or camera shake.

## Blender modelling contract

Use Blender for necessary three-dimensional assets, rigging, animation, UV work, and material previews. Inspect and reuse suitable project assets before creating replacements. Establish scale, axis orientation, pivot placement, naming, and export expectations with a small representative object. Do not build an entire environment before verifying that one module imports at the correct size and orientation. Keep source files and export outputs clearly related so later changes can be reproduced.

Model large silhouette and functional forms first. For a building, establish its mass, entrance, playable floor, stairs, roof edge, and landmark relationship. For a mechanical character, establish torso, shoulders, limb segments, joint locations, and identity-bearing shapes. Review these at the intended gameplay distance with simple materials. Add medium forms only after the structure reads. Add small surface detail when it improves material identity, close-up storytelling, or useful edge highlights. More polygons and more scratches are not automatic quality improvements.

Hard surfaces need intentional joints and clearances. Put the elbow pivot at the elbow, not at a convenient object center. Keep rigid plates rigid. If a panel slides or separates, show a plausible seam or connection. Inspect the full motion range for intersections, inverted surfaces, exposed holes, and impossible folds. Do not hide a structural modelling problem with excessive bloom, darkness, motion blur, or a camera that only works from one angle. When simplification is necessary, preserve the visible silhouette and contact surfaces first.

## Texture and graphic workflow

Use Figma for appropriate two-dimensional graphics: interface components, decals, labels, technical diagrams, icon families, and texture-layout planning. Keep editable typography and graphics organized. Figma is not a substitute for three-dimensional material inspection. Bring necessary graphic exports into the model's actual material workflow and inspect them under intended lighting. Check alignment across UV seams, transparency edges, scale, legibility, and repeated patterns. Do not claim that a flat graphic alone creates convincing metal, cloth, stone, or skin.

Surface detail should explain use and construction. Wear belongs where contact, weather, motion, or handling would create it. Recesses, exposed edges, drainage paths, fasteners, hinges, and frequently touched surfaces should not all receive identical noise. Maintain broad quiet areas so the model remains readable. For distant buildings, use repeating structural patterns carefully; for close hero objects, reserve distinct details that reward inspection without breaking material consistency. Document which details are modelled, textured, or supplied by lighting.

## Animation and contact contract

Block the action before polishing curves. Establish intention, preparation, decisive action, contact or peak, consequence, and recovery. These are reasoning stages, not a compulsory six-shot formula. Keep the existing control response and gameplay timing unless a separate change is authorized. Weight should come from support, acceleration, force direction, and follow-through. Do not make a heavy character universally sluggish or a fast character impossible to read.

For paired animation, maintain a contact ledger: participating attachments, support surfaces, contact start, maintained interval, release, and cleanup. A hand grip must agree with wrist angle, elbow placement, shoulder motion, and the contacted object's path. Check sliding throughout the interval. For mechanical actions, follow the force through the connected masses. For transformation, identify the destinations of the major pieces and stage a few clear structural changes before resolving smaller components. Bright effects may emphasize the result but must not be the only explanation of it.

Review motion at intended speed and inspect problem intervals slowly. A slow review is diagnostic, not evidence that the action feels good in real time. Use side and front checks only when they reveal a contact or clearance issue. After export, compare the same action in Studio for scale, joint orientation, attachment consistency, animation priority, transitions, and cleanup. A correct Blender preview is not proof of correct runtime playback.

## Camera and cinematography contract

Write the purpose of each shot before specifying its lens or movement. Establish the action's geography, preserve meaningful screen direction, and give the viewer enough context to understand a close insert. A camera arc should reveal a new relationship, intensify an action, or show scale. It should not orbit merely because dynamic camera work was requested. For Flash, use the approved current Earth-lap and Mawarikomi baseline when that specific cutscene is in scope; do not silently restore older timings from research examples.

Keep the camera path clear of scenery and character geometry. Test the intended target positions and supported body sizes. Avoid uncontrolled FOV changes, repeated roll, and shake that hides the strike. Separate the planned camera movement from short impact response so each can be tuned and disabled independently. Always define how the cutscene returns control, camera state, UI state, and character visibility. Target loss, death, respawn, cancellation, and simultaneous ultimates require explicit handling in an implementation task.

## Environment and arena contract

Design maps for fighting as well as establishing shots. Maintain clear movement lanes, recognizable landmarks, readable ground, and believable entrances. Align visible geometry with actual collision. Respect documented map offsets and manifests. For Gotham, preserve fictional branding, no vehicles, and the existing visual direction. Do not import a roleplay city's road scale or seller assets just because its flythrough looks attractive. The reference can inform light rhythm and depth without becoming the map's blueprint.

Place detail according to its role. Large masses establish orientation. Medium architecture shapes routes and combat spaces. Small wear adds history. Keep the combat plane sufficiently quiet for feet, telegraphs, and opponent silhouettes. Compare dark, bright, red, green, and metallic characters against representative backgrounds. Test dense approved effects in the same area. If visibility fails, adjust local composition and contrast before globally increasing brightness or adding more emissive detail.

## UI contract

Preserve the current Inked Steel and Theme 089 foundation unless the owner asks for a redesign. Start a future UI implementation from an appropriate Figma specification using existing components and tokens. Show resting, focused, active, disabled, pending, and error states where they apply. Keep the action's meaning clear. Ownership, equip state, purchase, selection, and preview are different concepts and should not share ambiguous feedback. Never use a decorative statistic that implies an unverified gameplay value.

Use motion to explain a change. A lifted item can show manipulation; a contextual destination can show a valid operation; a connector can associate a description with a model part. Keep stable controls stable. Do not reorder combat abilities during play. Specify what happens when a transition is interrupted, input changes rapidly, content is missing, or the viewport narrows. Touch and controller paths need equivalent tasks, even when their gestures differ from pointer interaction. A beautiful mouse demonstration is not a complete input specification.

## Verification and reporting contract

Choose tests that match the actual change. For models, check export, shading, silhouette, pivots, and collision alignment. For paired animation, check contact and release. For UI, check true state, safe areas, long text, input methods, and interruption. For maps, test representative traversal and combat under realistic effect load. Record device, settings, scene conditions, and measurement method when making performance claims. Do not convert a smooth-looking promotional video into a benchmark.

Fix the largest visible or functional defect first, then rerun the affected checks. Do not keep adding effects to conceal a broken pose, or add another layout workaround when a parent sizing rule is wrong. Report what changed, why it matters, what was actually tested, and what remains uncertain. Separate observed reference behavior from original design proposals. End with the requested FIXED • IMPROVED • TESTED • FOUND • NEXT format when reporting implementation. For research, report verified additions and coverage gaps without pretending the live game improved automatically.
