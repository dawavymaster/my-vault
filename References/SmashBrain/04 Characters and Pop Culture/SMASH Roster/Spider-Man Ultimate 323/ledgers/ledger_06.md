---
title: "Spider-Man Ultimate 323 — Ledger 06 (Blender API and manual)"
tags: [spider-man, ultimate, cutscene, phase-b, ledger, update-323, blender]
date: 2026-10-22
status: phase-b-ledger
implementation: false
---

# Ledger 06 — Blender API and manual (batch B06)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [batch list](../ledger_batches/batch_06.txt)

One entry per path in `ledger_batches/batch_06.txt` (472 paths: Blender Production Reference 39, Blender Python API Reference 43, Blender Members 299, Blender Operators 91), in batch order, grouped by folder. Ids, verdicts and fields follow the ledger plan §3; shot, beat, contact, web, module, chapter and QA ids are the master brief's.

How this batch was read: every note was opened. Member and operator stubs were judged on their title, source description, type, default, enum items and parameters; the manual pages and API type pages behind every REFERENCE entry were read in full. No media was viewed (none of these notes depends on frames), and no Studio or Blender call was made.

Default verdict: `NOT-APPLICABLE` / `NA-BLENDER` — 323 is composed at runtime in Luau (brief §9) and nothing is authored, baked or exported in Blender; the 319 Blender bake is the source of the Euler pops in the teardown. `REFERENCE` is used where a Blender concept maps onto a composer concept the chapters use (eases, rotation representation, layers and blend windows, constraints, motion paths, retiming and the τ map, markers and cuts, lens and safe areas, drivers). Members of one type with near-identical descriptions are grouped: one full entry, then `NA-DUPLICATE` entries citing it. "Proposal for Cn" marks a change the brief has not made; the chapter decides in reconciliation (brief §11.5). Totals and open questions for the lead are at the end.

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\advanced

### L06-0001 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\advanced\blender_directory_layout.md`
- **Gist:** Where Blender keeps preferences, startup files, extensions, caches and temporary files on each operating system, and the variables that move them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender installation and folder layout; 323 has no Blender stage (brief §9).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation

### L06-0002 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\animation_editors.md`
- **Gist:** Controls shared by Blender's animation editors: playhead snapping, playback sync modes, keying and auto-keying, transport buttons and the preview range.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323, SpiderDirector323, SpiderFX323U (clock model); SpiderUltPreview323; C7; QA-VFX-03, QA-LIF-01
- **How:** The clock model maps to Blender's sync modes: 323 behaves like "Frame Dropping / Sync to Audio", never "Play Every Frame" — every body, camera and effect is a function of t or τ, so a slow client skips frames instead of drifting from the audio (teardown defect 10). Sub-frames correspond to the 240 Hz contact and clearance probes, the preview range to the harness `run t0 t1`.
- **Check:** QA-VFX-03, QA-LIF-01

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\bones\editing

### L06-0003 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\bones\editing\switch_direction.md`
- **Gist:** Edit-mode tool that reverses selected bones so heads become tails, breaking or reversing the chains they belong to.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — armature editing; the R6 doubles use fixed Motor6D joints and are never re-rigged.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\posing\editing

### L06-0004 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\posing\editing\pose_library.md`
- **Gist:** Poses stored as one-frame actions, applied whole or to selected bones, blended by a factor, flipped left-right, or exaggerated past full strength.
- **Verdict:** REFERENCE
- **Applies to:** SpiderData323 `poses`; body `keys` layers (pose name, mask, weight); C2 §3; QA-ANI-01
- **How:** The spec's named pose table (PERCH_CROUCH … HERO_EASE plus C2's 40–70 intermediates) is the runtime pose library: a key layer names the pose, its `mask` plays the "selected bones" role and `weight` the blend factor. Proposal for C2/C7: keep weights within 0–1 — Blender's blend-past-100 % is not used, so no joint overshoots its authored extreme.
- **Check:** QA-ANI-01

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\constraints\motion_tracking

### L06-0005 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\constraints\motion_tracking\camera_solver.md`
- **Gist:** A constraint that makes a Blender camera follow a camera move reconstructed from tracked live-action footage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — match-moving real footage; 323 cameras are authored rigs (keys, follow, orbit) evaluated at runtime.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation

### L06-0006 · S03–S12b
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\motion_paths.md`
- **Gist:** Motion paths draw a point's position as per-frame dots over a range (bone heads or tails), around the current frame or across a set range.
- **Verdict:** REFERENCE
- **Applies to:** §7.2 arcs; SpiderUltPreview323 probes; C2, C8; QA-ANI-14, QA-ANI-06, QA-VIS-03
- **How:** Proposal for C8: a harness probe that samples each §7.2 arc's witness (the limb's far end, Blender's "tail"; the root for ballistic segments) at 60 Hz in its own space and reports lateral deviation (QA-ANI-14) and frame-to-frame spacing, so slow-in/slow-out and the single rotations of the flips read as numbers and as a dotted still beside the filmstrips.
- **Check:** QA-ANI-14, QA-ANI-06

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\filter\blur

### L06-0007 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\filter\blur\directional_blur.md`
- **Gist:** A compositor node that smears an image along a direction, rotation or scale, often used to fake motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — image post-processing; 323's speed streaks are 3D particles (owner non-mesh rule) and Roblox has no directional-blur effect.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene

### L06-0008 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene\active_camera.md`
- **Gist:** Compositor version of the Active Camera node; the page only includes the geometry-nodes description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node-graph input for the scene camera; 323 writes the camera itself through the director's lease (§9.7).
- **Check:** —

### L06-0009 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene\camera_info.md`
- **Gist:** Compositor version of the Camera Info node; the page only includes the geometry-nodes description of camera outputs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node-graph camera data; the composer computes its own camera values (`C.Camera`).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\transform

### L06-0010 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\transform\lens_distortion.md`
- **Gist:** A compositor node that simulates barrel or pincushion lens distortion and colour dispersion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — lens-distortion post effect; Roblox has none and the grade is ColorCorrection, Bloom and DepthOfField only (brief §4.5).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix

### L06-0011 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix\transform_direction.md`
- **Gist:** Compositor page that includes the geometry-nodes Transform Direction node: a matrix applied to a direction vector.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node maths; the composer does the same with CFrame:VectorToWorldSpace (follow-camera offsets).
- **Check:** —

### L06-0012 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix\transpose_matrix.md`
- **Gist:** Compositor page that includes the geometry-nodes Transpose Matrix node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node-graph matrix utility with no role in the runtime composer.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\animation

### L06-0013 · S04, S09
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\animation\world_space_animation_copy_paste.md`
- **Gist:** Copies animation between objects or bones in world space so the motion looks identical under different parents; pasting keys every frame.
- **Verdict:** REFERENCE
- **Applies to:** root `transfer` segments; S04 landing 5.10; S09 vault 14.72–15.20; C2 §5/§7, C7; QA-ANI-04, QA-ANI-03
- **How:** The composer's `transfer` segment is the runtime version without the baking: at the 5.10 landing (city swing → train) and where the vault leaves pendulum V for the train-space parabola, it converts position and velocity once at the boundary, which must meet within 0.05 studs and 5 % (§9.3); nothing is re-keyed per frame.
- **Check:** QA-ANI-04, QA-ANI-03

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\navigate

### L06-0014 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\navigate\camera_view.md`
- **Gist:** How to view and place the active camera; cameras bound to frames create cuts, and a mirrored view helps check balance.
- **Verdict:** REFERENCE
- **Applies to:** event-table cuts (§8.1); `C.Shot(t)`; C1; QA-CAM-01, QA-CAM-07, QA-VIS-01
- **How:** Frame-bound camera switching is the mechanism behind 319's cut bleed (the Blender camera switched a frame before the declared half-frame cut). In 323 a cut is an integer-frame event (S10b at frame 1008) and `C.Shot(t)` selects one shot with no cross-cut interpolation. Proposal for C1 review: judge each shot's balance once mirrored, as a review-only view; screen direction is judged unmirrored.
- **Check:** QA-CAM-01, QA-VIS-01

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\preferences

### L06-0015 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\preferences\animation.md`
- **Gist:** Animation preferences: default keyed channels, insert-only-needed, visual keying of constrained results, and default interpolation and handles for new keys.
- **Verdict:** REFERENCE
- **Applies to:** composer constraints (plant, hand, strike, look); §9.6 target scaling; C3, C7; QA-ANI-10, QA-ANI-05
- **How:** Visual keying (baking constraint results into keys) is exactly what 323 avoids: plant, hand, strike and look are solved live each frame after the layers, so when §9.6 rescales a 0.8–1.6 target the contact witnesses (C-10…C-14, C-25) still land; a baked pose would miss them. This is the main reason the cut is not baked.
- **Check:** QA-ANI-10, QA-ANI-05

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\grease_pencil\modes\draw\tools

### L06-0016 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\grease_pencil\modes\draw\tools\arc.md`
- **Gist:** Grease Pencil drawing tool that creates arc strokes with a chosen brush, subdivisions and thickness profile.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing tool; motion arcs are covered by L06-0006 and QA-ANI-14.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\curves\properties

### L06-0017 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\curves\properties\path_animation.md`
- **Gist:** Path animation moves children along a curve by a keyable evaluation-time value, with optional clamping at the ends and follow rotation.
- **Verdict:** REFERENCE
- **Applies to:** SpiderStage323 `Train(tau)`; zNose(t) and the speed table (§4.4); C7; QA-LIF-01
- **How:** The train is a path animation: zNose(τ) = Z0 − ∫v is its evaluation time along the straight beam, integrated once from the §4.4 table. Proposal for C8: assert zNose(24.95) = −398.5 ± 0.05 and that the nose never passes Z_END = −400 at any τ (Blender's "Clamp"); no "Follow" rotation is needed beyond the authored lurch and settle.
- **Check:** QA-LIF-01

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\curve\primitives

### L06-0018 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\curve\primitives\arc.md`
- **Gist:** Geometry-nodes primitive that builds a poly-spline arc from a radius and angles or from three points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — procedural geometry, not a motion arc (motion arcs: L06-0006).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene

### L06-0019 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene\active_camera.md`
- **Gist:** Geometry-nodes input that outputs the scene's active camera object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L06-0008 (Active Camera node).
- **Check:** —

### L06-0020 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene\camera_info.md`
- **Gist:** Geometry-nodes input that outputs a camera's projection matrix, focal length, sensor size, shift, clipping and orthographic settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L06-0009 (Camera Info node); lens maths for 323 is in L06-0024.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix

### L06-0021 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix\transform_direction.md`
- **Gist:** Geometry-nodes utility that multiplies a direction vector by a transformation matrix.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L06-0011.
- **Check:** —

### L06-0022 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix\transpose_matrix.md`
- **Gist:** Geometry-nodes utility that flips a matrix over its diagonal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L06-0012.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\movie_clip\tracking\clip\sidebar\track

### L06-0023 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\movie_clip\tracking\clip\sidebar\track\camera.md`
- **Gist:** Settings of the physical camera that shot tracked footage: sensor width, pixel aspect, focal length, optical centre and distortion model.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion-tracking intrinsics for real footage; 323 has no live-action plate.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render

### L06-0024 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cameras.md`
- **Gist:** Camera settings: focal length or field of view, sensor fit, shift, clipping, depth of field, safe areas with centre-cut, background images and composition guides.
- **Verdict:** REFERENCE
- **Applies to:** every shot's `fov`; C1; SpiderChoreography323 camera; S02, S16; QA-CAM-05
- **How:** Roblox FieldOfView is vertical and fixed, like Blender's "Vertical" sensor fit; Blender's default 36 mm Auto fit at 16:9 gives vfov = 2·atan(10.125/f), so a "50 mm" reference is ≈ 23°. Proposal for C1/C8: run QA-CAM-05 also inside the 4:3 centre-cut (the middle 75 % of a 16:9 frame) and check S16's fill walls at 21:9, because wider screens show more at the sides.
- **Check:** QA-CAM-05

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\object_settings

### L06-0025 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\object_settings\cameras.md`
- **Gist:** Cycles panoramic camera projections: equirectangular, central cylindrical, cubemap face, fisheye and mirror ball.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline panoramic projections; Roblox renders one perspective camera, and S08b's 80° is a plain wide lens.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\osl

### L06-0026 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\osl\camera.md`
- **Gist:** Cycles custom cameras written as OSL shaders that turn a sensor position into a ray.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — renderer-specific custom lenses; S03's inverted frame is only a 180° roll.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\render_settings

### L06-0027 · S06–S10b
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\render_settings\motion_blur.md`
- **Gist:** Render motion blur integrates movement over a shutter interval measured in frames and placed before, around or after each frame.
- **Verdict:** REFERENCE
- **Applies to:** SpiderFX323U limb Trails (smears); S06 fist trail; S07, S09, S10a, S10b; C4; QA-VFX-03
- **How:** Roblox renders no motion blur; 323's equivalent is short limb Trails on only the fastest moves (the 0.06 s fist trail at 9.05–9.12, the heel and uppercut smears, the back-tuck and kick). Proposal for C4: keep smear lifetimes about 0.03–0.07 s, set in seconds (Trail lifetimes are time-based), so they look the same at 30, 60 and 144 Hz; no screen-wide blur is faked.
- **Check:** QA-VFX-03

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\eevee\render_settings

### L06-0028 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\eevee\render_settings\motion_blur.md`
- **Gist:** EEVEE motion-blur settings: shutter position and time, background bleeding bias, maximum blur and accumulation steps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same concept as L06-0027 for the other render engine.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\alpha

### L06-0029 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\alpha\distance_from_camera.md`
- **Gist:** Freestyle alpha-modifier page that includes the shared distance-from-camera description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Freestyle line rendering; 323 draws no outline strokes.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\color

### L06-0030 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\color\distance_from_camera.md`
- **Gist:** Freestyle modifier that maps a stroke's distance from the camera onto a property range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L06-0029.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\thickness

### L06-0031 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\thickness\distance_from_camera.md`
- **Gist:** Freestyle thickness-modifier page that includes the shared distance-from-camera description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same included content as L06-0029.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output

### L06-0032 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output\animation.md`
- **Gist:** Rendering animations to disk, straight to video or as frame sequences assembled later in the sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering workflow; 323 renders live on each client and is captured only as QA stills.
- **Check:** —

### L06-0033 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output\animation_player.md`
- **Gist:** Blender's player previews rendered frames at a chosen rate, with frame stepping, ping-pong and horizontal or vertical flipping for fresh eyes.
- **Verdict:** REFERENCE
- **Applies to:** QA-VIS-01, QA-VIS-03 review; SpiderUltPreview323; C8
- **How:** Proposal for C8 review: play each act's 10 fps filmstrip once normally and once flipped horizontally to catch pose and arc errors the eye has adapted to (review aid only; screen direction is judged unflipped), and step the contacts frame by frame at 60 fps.
- **Check:** QA-VIS-03, QA-VIS-01

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\shader_nodes\input

### L06-0034 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\shader_nodes\input\camera_data.md`
- **Gist:** Shader node giving the view vector, Z depth and distance from the camera to the shading point.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — shader input; Roblox materials expose no per-pixel camera data.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\scene_layout\object\editing

### L06-0035 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\scene_layout\object\editing\animation.md`
- **Gist:** Converts rotation animation between rotation modes while keeping the evaluated orientation, optionally keying every frame; interpolation may change afterwards.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 (quaternion poses); SpiderData323 `poses`; C2 §1, C7; QA-ANI-01, QA-ANI-02, QA-ANI-03
- **How:** This is the teardown's pop cause in Blender terms: the same three angles interpolate differently once the representation or order changes (179° hip at 12.03 s, 116° root at 8.33 s). 323 keeps angles only in authoring tables, converts each key once to a quaternion in the documented order and slerps or squads between keys; no Euler row is ever interpolated.
- **Check:** QA-ANI-01, QA-ANI-02, QA-ANI-03

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\sculpt_paint\sculpting\brushes

### L06-0036 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\sculpt_paint\sculpting\brushes\pose.md`
- **Gist:** Sculpt brush that bends mesh regions like a rig, with rotate, scale or squash modes and IK segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — mesh sculpting; the doubles are posed only through Motor6D joints.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\video_editing\setup

### L06-0037 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\video_editing\setup\directory_structure.md`
- **Gist:** Advice to keep a video project's footage, audio and project files in one numbered folder tree so nothing goes missing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video-editing housekeeping; 323's evidence folders are fixed by brief §12.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Routes

### L06-0038 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Routes\Animation and Timing.md`
- **Gist:** Route page listing manual sections on animation, actions, keyframes, graph editor, dope sheet, NLA and timeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — index of other pages; the mapped concepts are in L06-0002, L06-0006 and L06-0035.
- **Check:** —

### L06-0039 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Routes\Camera and Scene Layout.md`
- **Gist:** Route page listing manual sections on cameras, scenes, objects and the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — index of other pages; camera concepts are in L06-0014 and L06-0024.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects

### L06-0040 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects\Animation and Rigging.md`
- **Gist:** Subject index of Blender animation and rigging API types with one-line descriptions and member counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — index of type pages; the relevant types have their own entries (L06-0044, L06-0062, L06-0073).
- **Check:** —

### L06-0041 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects\Rendering Camera and Lighting.md`
- **Gist:** Subject index of Blender rendering, camera and lighting API types with descriptions and member counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — index of type pages; camera types have their own entries (L06-0050, L06-0053).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Python API Reference\Types

### L06-0042 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ActionKeyframeStrip.md`
- **Gist:** Blender 4.4 layered-action strip holding a bag of F-curves per action slot, with lookup and key-insert functions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — internal storage of layered actions; the composer's own layer stack is mapped at L06-0044.
- **Check:** —

### L06-0043 · S06, S07, S10b
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ActionPoseMarkers.md`
- **Gist:** An action's own markers, used to label poses or moments inside that action rather than on the scene timeline.
- **Verdict:** REFERENCE
- **Applies to:** clip layers (`from`, `speed`); C-10…C-14, C-25; C2 §2, C3; QA-ANI-10
- **How:** Treat each library clip's contact frame as a clip-local marker (Slash1 impact 0.392 s; M1–M4 contacts 0.10–0.16 s) and solve the layer's `from` so the marker lands on its event: from = contact − (event − t0)·speed. M1 layered from 9.30 thus reaches a 0.10 s contact at 9.40; the `strike` constraint then refines the witness.
- **Check:** QA-ANI-10

### L06-0044 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimData.md`
- **Gist:** An ID's animation container: active action, NLA tracks, the action's blend type and influence, extrapolation past its range, and drivers.
- **Verdict:** REFERENCE
- **Applies to:** body layers (`clip`, `keys`, `noise`: mode, weight, blendIn/blendOut); C7 §3; QA-ANI-01, QA-ANI-02
- **How:** Blender's blend types map onto the layer stack: REPLACE = `override`; COMBINE (quaternion maths for rotations) = `additive`, so additive rotation layers multiply quaternions and never add angles. Proposal for C7: a clip evaluated past its last frame holds that frame through its blendOut (Blender's "Hold Forward") and contributes nothing before t0, so a clip ending inside its blend window cannot pop.
- **Check:** QA-ANI-01, QA-ANI-02

### L06-0045 · S04, global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimDataDrivers.md`
- **Gist:** The collection of driver curves through which expressions compute a property every frame from other values.
- **Verdict:** REFERENCE
- **Applies to:** S04 lens 62°→74° from speed; speed-driven wind streaks; SpiderChoreography323, SpiderFX323U; C1, C4; QA-VFX-03, QA-CAM-02
- **How:** 323's drivers are S04's lens (40–90 studs/s mapped to 62–74°) and the speed-driven wind streaks. Their input speed must come from the composer's analytic positions over a fixed Δτ (e.g., τ and τ − 0.05), never from per-update displacement × 30 — the 319 bug that killed the streaks at 144 Hz (teardown §2.4).
- **Check:** QA-VFX-03, QA-CAM-02

### L06-0046 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimViz.md`
- **Gist:** Container of motion-visualisation settings; it holds the motion-path settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L06-0006.
- **Check:** —

### L06-0047 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimVizMotionPaths.md`
- **Gist:** Motion-path settings: display type and calculation range, head or tail point, frame step and numbers, keyframe highlighting and camera-space baking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings as the manual page L06-0006; the camera-space option has its own entry (L06-0093).
- **Check:** —

### L06-0048 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\BlendDataCameras.md`
- **Gist:** The blend file's camera collection, with functions to add, remove and tag camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender data management; 323 has one runtime camera under the director's lease.
- **Check:** —

### L06-0049 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\BoidRuleFight.md`
- **Gist:** Boid particle rule that makes flock members attack others within a distance and flee to another distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — particle flocking rule (a title match on "fight"); the fight is authored choreography.
- **Check:** —

### L06-0050 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Camera.md`
- **Gist:** The camera data-block API: lens and sensor, sensor fit, horizontal and vertical angles, clipping, shift, depth of field, safe areas, guides and panoramic types.
- **Verdict:** REFERENCE
- **Applies to:** every shot's `fov`; C1, C7; S02; QA-CAM-04, QA-CAM-05
- **How:** Roblox FieldOfView equals Blender's `angle_y` with sensor fit Vertical. Roblox has no lens shift, so off-centre framing comes from aim offsets (S02 aims 6 studs toward the canyon to hold him on the left third), and no adjustable clip start, one reason QA-CAM-04 keeps the lens 0.6 studs from the set and 0.5 from actors.
- **Check:** QA-CAM-04, QA-CAM-05

### L06-0051 · S02, S04, S07, S08b, S10b
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraBackgroundImage.md`
- **Gist:** Reference images or clips shown behind or over the camera view, with opacity, fit method, offset, scale, rotation and flips.
- **Verdict:** REFERENCE
- **Applies to:** reference receipts (owner rule 11); QA-VIS-02; C6, C8
- **How:** Roblox has no camera underlay, so the equivalent is a review step. Proposal for C8: for each QA-VIS-02 still with a frame receipt (the SM2 reveal frames, the Rivals sheets), save a 50 % overlay of the reference on the still at the same aspect so pose and framing differences show; M1–M5 and M7 stay "memory" receipts with no overlay.
- **Check:** QA-VIS-02

### L06-0052 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraBackgroundImages.md`
- **Gist:** Collection API to add, remove or clear a camera's background images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — collection wrapper for L06-0051.
- **Check:** —

### L06-0053 · S06
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraDOFSettings.md`
- **Gist:** Camera depth-of-field settings: focus object or bone, focus distance, f-stop, aperture blades, rotation and anamorphic ratio.
- **Verdict:** REFERENCE
- **Applies to:** S06 depth of field 8.00–9.25; SpiderDirector323 (DepthOfField); C1, C4
- **How:** Roblox's DepthOfField has no focus object, so S06's "focus on his head" means writing FocusDistance = |camera − head| every frame while the orbit changes it, with InFocusRadius 1.5 and FarIntensity .25; the pull at 8.9 eases FocusDistance to |camera − fist|. Proposal for C8: a probe that logs FocusDistance against the measured head distance (±0.2 studs).
- **Check:** —

### L06-0054 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraSolverConstraint.md`
- **Gist:** API type of the constraint that locks an object to the reconstructed camera motion of a tracked clip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L06-0005.
- **Check:** —

### L06-0055 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraStereoData.md`
- **Gist:** Stereoscopic camera settings: convergence mode and distance, interocular distance, spherical stereo and pole merging.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — stereo 3D rendering; the cutscene is framed for one camera.
- **Check:** —

### L06-0056 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CompositorNodeLensdist.md`
- **Gist:** API type of the compositor lens-distortion node, with projector, jitter and fit options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L06-0010.
- **Check:** —

### L06-0057 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FCurveKeyframePoints.md`
- **Gist:** Collection API for an F-curve's keys: insert, add, remove, clear, sort chronologically, remove duplicates and recalculate handles.
- **Verdict:** REFERENCE
- **Applies to:** SpiderData323 key tables; C7 §2 validator; QA-ANI-01, QA-CAM-02
- **How:** Proposal for the C7 validator: every keys table (root, layer, camera position, aim, fov, roll) must be strictly increasing in time with no duplicate times — a duplicated time is a zero-length segment, an instant jump — and tangents are recomputed after any edit, just as Blender sorts, de-duplicates and recalculates handles.
- **Check:** QA-ANI-01, QA-CAM-02

### L06-0058 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FunctionNodeTransformDirection.md`
- **Gist:** API type of the geometry-nodes Transform Direction node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L06-0011.
- **Check:** —

### L06-0059 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FunctionNodeTransposeMatrix.md`
- **Gist:** API type of the geometry-nodes Transpose Matrix node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L06-0012.
- **Check:** —

### L06-0060 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\GeometryNodeCurveArc.md`
- **Gist:** API type of the geometry-nodes Arc primitive, with radius or three-point mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L06-0018.
- **Check:** —

### L06-0061 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\GeometryNodeInputActiveCamera.md`
- **Gist:** API type of the geometry-nodes input that returns the scene's active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L06-0008 and L06-0019.
- **Check:** —

### L06-0062 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Keyframe.md`
- **Gist:** A Bézier keyframe: handle types, per-segment interpolation (constant, linear, Bézier, eased curves, overshooting back/bounce/elastic), easing side and key type.
- **Verdict:** REFERENCE
- **Applies to:** spec eases (linear, smooth, in, out, hold); root and camera Catmull–Rom keys; C2, C7; QA-ANI-07, QA-CAM-04, QA-ANI-01
- **How:** Proposal for C7: define `in`/`out` as cubic (Blender CUBIC ease-in/out), `smooth` as smootherstep and `hold` as constant, and allow no overshooting eases (back, bounce, elastic). Clamp Catmull–Rom tangents at local extrema, like Blender's Auto Clamped handles, so root heights cannot dip through the roof (QA-ANI-07) and camera paths cannot bulge into walls (QA-CAM-04).
- **Check:** QA-ANI-07, QA-CAM-04

### L06-0063 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleAlphaModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle alpha modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L06-0029.
- **Check:** —

### L06-0064 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleColorModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle colour modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L06-0029.
- **Check:** —

### L06-0065 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleThicknessModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle thickness modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L06-0029.
- **Check:** —

### L06-0066 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MotionPath.md`
- **Gist:** A cached list of an element's world-space positions per frame, with range, colours, thickness and line options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the motion-path data behind L06-0006 (the proposed arc probe stores the same per-frame positions).
- **Check:** —

### L06-0067 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MotionPathVert.md`
- **Gist:** One cached point of a motion path, with its location and selection state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — part of the motion-path data at L06-0006.
- **Check:** —

### L06-0068 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieReconstructedCamera.md`
- **Gist:** A camera solved from tracking for one frame: frame number, world matrix and reconstruction error.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — match-moving output; 323 has no tracked footage.
- **Check:** —

### L06-0069 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieTrackingCamera.md`
- **Gist:** Tracking-camera intrinsics API: distortion models and coefficients, sensor width, focal length in mm or pixels, optical centre and pixel aspect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same intrinsics as L06-0023.
- **Check:** —

### L06-0070 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieTrackingReconstructedCameras.md`
- **Gist:** Collection of solved tracking cameras, with lookup and an interpolated matrix by frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — match-moving output as in L06-0068.
- **Check:** —

### L06-0071 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\NodeSocketVectorDirection.md`
- **Gist:** Node socket type for a 3D direction vector with a default value.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node-editor socket type (a title match on "direction").
- **Check:** —

### L06-0072 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\NodeTreeInterfaceSocketVectorDirection.md`
- **Gist:** Node-group interface socket for a direction vector, with subtype, default and value limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same socket type as L06-0071.
- **Check:** —

### L06-0073 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Pose.md`
- **Gist:** An armature's pose: per-bone channels, IK solver settings, X-mirror options, and functions to apply or blend an action's pose at a chosen time.
- **Verdict:** REFERENCE
- **Applies to:** CinematicActors104 `Pose`; composer pose tables and layers; C2, C7; QA-ANI-01
- **How:** The R6 equivalent is the six-joint pose table (Root, Neck, Right, Left, RLeg, LLeg) the composer hands to `actor:Pose()` each frame. Applying or blending an action's pose at a time with a factor is exactly a `clip` layer sampled at local time with a weight; no IK solver runs — rigid limbs are aimed by the plant, hand and strike constraints.
- **Check:** QA-ANI-01

### L06-0074 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\PoseBone.md`
- **Gist:** One bone's pose channel: location, rotation in quaternion, Euler or axis-angle modes, IK locks, limits and stiffness, and final matrices after constraints.
- **Verdict:** REFERENCE
- **Applies to:** joint keys (§9.5); C2 §1 joint ranges; C7 validator; QA-ANI-01, QA-ANI-08
- **How:** Blender defaults pose bones to quaternions and labels every Euler order gimbal-prone; 323 matches that (angles authored, quaternions evaluated). Proposal for C2 §1/C7: write per-joint limits the way Blender writes IK limits (e.g., hip roll ≤ 20° whenever the root is more than 0.6 studs below standing, the owner crouch standard) and have the validator flag any key outside them.
- **Check:** QA-ANI-08, QA-ANI-01

### L06-0075 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\PoseBoneConstraints.md`
- **Gist:** A bone's ordered constraint stack, with functions to add, remove, copy and reorder constraints.
- **Verdict:** REFERENCE
- **Applies to:** composer constraints (plant, hand, strike, look); C3, C7; QA-ANI-05, QA-ANI-10
- **How:** Order matters as in Blender's stack: 323 runs constraints after all layers in the fixed order plant → hand → strike → look (§9.3). Because look runs last and may add up to 30 % Root yaw, Proposal for C7: inside strike windows and hand holds (C-10…C-14, C-16, C-25) look is Neck-only, so it cannot move a witness already solved.
- **Check:** QA-ANI-10, QA-ANI-05

### L06-0076 · S07–S11a
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\RetimingKey.md`
- **Gist:** A sequencer key that ties a strip frame to a timeline frame; moving keys changes playback speed between them.
- **Verdict:** REFERENCE
- **Applies to:** `C.Tau(t)` (§8.2); C7; QA-ANI-04
- **How:** τ(t) is a retiming curve: speed drops to 0 for 2, 2, 2 and 3 frames at 10.40, 11.25, 12.95 and 17.00, then a catch-up returns τ to t. Cuts, audio, subtitles, fade and shake keep real t; bodies, train, camera paths, webs and bursts read τ. 319's 1.36× and 1.2× catch-ups are the rushed follow-through 323 removes.
- **Check:** QA-ANI-04

### L06-0077 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\RetimingKeys.md`
- **Gist:** Collection API to add retiming keys to a strip or reset them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — collection wrapper for L06-0076.
- **Check:** —

### L06-0078 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ScriptDirectory.md`
- **Gist:** An extra Python script directory with a name and a path laid out like Blender's own script folders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender add-on paths; 323 is Luau in ReplicatedStorage and ServerStorage.
- **Check:** —

### L06-0079 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ScriptDirectoryCollection.md`
- **Gist:** Collection API to add or remove extra Python script directories.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — collection wrapper for L06-0078.
- **Check:** —

### L06-0080 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ShaderNodeCameraData.md`
- **Gist:** API type of the shader node that returns view vector, depth and distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L06-0034.
- **Check:** —

### L06-0081 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\TextureNodeCompose.md`
- **Gist:** Legacy texture node that composes a colour from separate channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — texture node graph (a title match on "compose"); 323 reuses existing texture ids only.
- **Check:** —

### L06-0082 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\TextureNodeDecompose.md`
- **Gist:** Legacy texture node that splits a colour into separate channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L06-0081.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Subjects

### L06-0083 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Subjects\Animation and Rigging.md`
- **Gist:** Route page listing the member archive's animation and rigging types with symbol counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — index of member cards; the mapped members have their own entries.
- **Check:** —

### L06-0084 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Subjects\Rendering Camera and Lighting.md`
- **Gist:** Route page listing the member archive's rendering, camera and lighting types with symbol counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — index of member cards; the mapped members have their own entries.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Action

### L06-0085 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Action\function-flip_with_pose.md`
- **Gist:** Mirrors a whole action across the X axis, using a reference armature to pair left and right bones.
- **Verdict:** REFERENCE
- **Applies to:** clip layer `mirror`; Anim323 mirrored clips; C2 §2, C3; QA-WEB-01, QA-ANI-01
- **How:** The spec's clip `mirror` flag does this for the R6 rig (Anim323's mirrored-clip path). Proposal for C2/C3: mirror a clip only when the side really changes, and drive every web from the wrist the spec names (W.wrist), never from the clip's original side — swing web A (left, 4.25) and the web-pull (right, 10.70) keep their wrists whatever clip side is used.
- **Check:** QA-WEB-01, QA-ANI-01

### L06-0086 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Action\property-pose_markers.md`
- **Gist:** An action's collection of pose markers, used to label poses inside it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L06-0043.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip

### L06-0087 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip\property-animation_offset_end.md`
- **Gist:** Sequencer adjustment-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video-sequencer trimming; 323 has no edited video and its cuts are camera events (§8.1).
- **Check:** —

### L06-0088 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip\property-animation_offset_start.md`
- **Gist:** Sequencer adjustment-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — start-side twin of L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths

### L06-0089 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-has_motion_paths.md`
- **Gist:** Read-only flag telling whether any bone motion paths need recalculating.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path setting; the concept is mapped at L06-0006.
- **Check:** —

### L06-0090 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_action_all.md`
- **Gist:** Motion-path option that searches the whole action for keyframes to mark instead of the bone's own group.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path display setting; concept at L06-0006.
- **Check:** —

### L06-0091 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_highlight.md`
- **Gist:** Motion-path option that emphasises where keyframes sit along the path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path display setting; concept at L06-0006.
- **Check:** —

### L06-0092 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_numbers.md`
- **Gist:** Motion-path option that prints frame numbers beside keyframes on the path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path display setting; concept at L06-0006.
- **Check:** —

### L06-0093 · S07, S10b, S12a
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-use_camera_space_bake.md`
- **Gist:** Bakes motion-path points into the active camera's screen space; the result only holds for that camera, not across marker-bound switches.
- **Verdict:** REFERENCE
- **Applies to:** QA-CAM-06 (screen direction); S07 launch, S10b finisher travel, S12a crossing; C1, C8
- **How:** Proposal for C8: per shot, project the key arcs onto the screen at the shot's own lens and report their direction, so the screen-direction law is checked numerically — the target leaves to screen-right in S10b (17.05–17.55) and the train crosses left to right in S12a. As in Blender, a screen-space path is valid only inside one shot.
- **Check:** QA-CAM-06

## 05 Models and Materials\Capability Library\Blender Members\Types\AnimViz

### L06-0094 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimViz\property-motion_path.md`
- **Gist:** Pointer from the motion-visualisation settings to their motion-path settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path setting; concept at L06-0006.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Armature

### L06-0095 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Armature\property-animation_data.md`
- **Gist:** Pointer from an armature data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — data-block plumbing; the animation-data concept is mapped at L06-0044.
- **Check:** —

### L06-0096 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Armature\property-pose_position.md`
- **Gist:** Shows an armature either in its rest (binding) pose or in its posed state.
- **Verdict:** REFERENCE
- **Applies to:** §9.5 pose convention; CinematicActors104 `Pose`; C2 §1, C7; QA-ANI-10
- **How:** Proposal for C7/C8: a rest test before any choreography — with every joint key zero and the root at standing height, `actor:Pose()` must reproduce the StarterCharacter rest pose exactly (C0rot⁻¹ · I · C0rot = I); then one ±30° step per joint axis confirms the §9.5 sign table (e.g., Right Shoulder +Z raises the arm sideways).
- **Check:** QA-ANI-10

## 05 Models and Materials\Capability Library\Blender Members\Types\AssetShelf

### L06-0097 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AssetShelf\property-search_filter.md`
- **Gist:** Text filter that narrows the assets shown in an asset shelf by name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender UI search field.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\BlendData

### L06-0098 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\BlendData\property-cameras.md`
- **Gist:** The blend file's collection of camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same collection as L06-0048.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Bone

### L06-0099 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Bone\function-convert_local_to_pose.md`
- **Gist:** Converts a bone matrix between local and pose space using caller-supplied rest and parent matrices, honouring inherit-scale and local-location options.
- **Verdict:** REFERENCE
- **Applies to:** §9.5 (`C0rot⁻¹ · pose · C0rot`); CinematicActors104 `Pose`; composer constraint solvers; C7; QA-ANI-10, QA-ANI-05
- **How:** The composer's constraint solvers need the same change of space: a world target (palm, sole or fist witness) is brought into the joint's frame through Part0 · C0 before aiming, and the aim is written back through C0rot⁻¹ · pose · C0rot. Proposal for C7: one shared, unit-tested conversion used by plant, hand, strike and look, so the four solvers cannot disagree on signs.
- **Check:** QA-ANI-10, QA-ANI-05

## 05 Models and Materials\Capability Library\Blender Members\Types\BrushGpencilSettings

### L06-0100 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\BrushGpencilSettings\property-fill_direction.md`
- **Gist:** Grease Pencil fill-brush option that fills either the enclosed area or its inverse.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D fill brush (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Brush

### L06-0101 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-grad_spacing.md`
- **Gist:** Brush option setting how far a stroke travels before its colour gradient repeats.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — paint-brush stroke spacing, not animation spacing.
- **Check:** —

### L06-0102 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_deform_type.md`
- **Gist:** Pose-brush deformation type: rotate and twist, scale and translate, or squash and stretch.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L06-0036.
- **Check:** —

### L06-0103 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_ik_segments.md`
- **Gist:** Number of IK chain segments the sculpt pose brush uses to bend the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L06-0036.
- **Check:** —

### L06-0104 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_offset.md`
- **Gist:** Offset of the sculpt pose brush's origin relative to the brush radius.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L06-0036.
- **Check:** —

### L06-0105 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_origin_type.md`
- **Gist:** How the sculpt pose brush finds the rotation origins of its segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L06-0036.
- **Check:** —

### L06-0106 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_smooth_iterations.md`
- **Gist:** Smoothing passes applied to the sculpt pose brush's per-vertex weights.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L06-0036.
- **Check:** —

### L06-0107 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-spacing.md`
- **Gist:** Distance between brush daubs as a percentage of the brush diameter.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — brush stroke spacing, as L06-0101.
- **Check:** —

### L06-0108 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_grab_silhouette.md`
- **Gist:** Grab-brush option that tries to auto-mask the object's silhouette.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — sculpt masking (a title match on "silhouette"); silhouette readability is a camera matter (C1).
- **Check:** —

### L06-0109 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pose_ik_anchored.md`
- **Gist:** Keeps the last segment of the sculpt pose brush's IK chain fixed in place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L06-0036.
- **Check:** —

### L06-0110 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pose_lock_rotation.md`
- **Gist:** Stops the sculpt pose brush rotating segments while in scale mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L06-0036.
- **Check:** —

### L06-0111 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pressure_spacing.md`
- **Gist:** Makes brush spacing follow tablet pressure.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — brush stroke spacing, as L06-0101.
- **Check:** —

### L06-0112 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_scene_spacing.md`
- **Gist:** Measures brush spacing in view space or in scene space at the stroke location.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — brush stroke spacing, as L06-0101.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CacheFile

### L06-0113 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CacheFile\property-animation_data.md`
- **Gist:** Pointer from a cache-file data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095 on another data-block type.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CameraBackgroundImage

### L06-0114 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CameraBackgroundImage\property-use_camera_clip.md`
- **Gist:** Background-image option that shows the movie clip of the active scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — tracking-clip display; reference overlays are handled as a review step (L06-0051).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Camera

### L06-0115 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-animation_data.md`
- **Gist:** Pointer from a camera data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095; 323's camera motion lives in the spec's camera shots.
- **Check:** —

### L06-0116 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-fisheye_lens.md`
- **Gist:** Focal length in millimetres of the fisheye panoramic lens.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — panoramic lens setting covered by L06-0025.
- **Check:** —

### L06-0117 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-lens.md`
- **Gist:** Perspective focal length in millimetres, 50 by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — lens maths at L06-0024 (a Blender "50 mm" is ≈ 23° vertical at 16:9); 323 authors vertical FOV directly.
- **Check:** —

### L06-0118 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-lens_unit.md`
- **Gist:** Whether the lens is edited in millimetres or as a field-of-view angle in the interface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — lens units are covered by L06-0024; 323 uses degrees of vertical FOV only.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask

### L06-0119 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-motion_blur_samples.md`
- **Gist:** Number of motion-blur samples used by the compositor's mask node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — compositor mask blur; 323's non-blur equivalent is at L06-0027.
- **Check:** —

### L06-0120 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-motion_blur_shutter.md`
- **Gist:** Mask-node motion-blur exposure expressed as a factor of the frame rate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same mask-node blur group as L06-0119.
- **Check:** —

### L06-0121 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled motion blur on the compositor's mask node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same mask-node blur group as L06-0119.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform

### L06-0122 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-motion_blur_samples.md`
- **Gist:** Number of motion-blur samples on the plane-track deform node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L06-0119 on another node.
- **Check:** —

### L06-0123 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-motion_blur_shutter.md`
- **Gist:** Plane-track deform node's motion-blur exposure as a factor of the frame rate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L06-0120 on another node.
- **Check:** —

### L06-0124 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled motion blur on the plane-track deform node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L06-0121 on another node.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Curve

### L06-0125 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Curve\property-animation_data.md`
- **Gist:** Pointer from a curve data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Curves

### L06-0126 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Curves\property-animation_data.md`
- **Gist:** Pointer from a hair-curves data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\DopeSheet

### L06-0127 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\DopeSheet\property-show_cameras.md`
- **Gist:** Dope-sheet filter that includes camera-related animation channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor channel filter.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\DynamicPaintBrushSettings

### L06-0128 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\DynamicPaintBrushSettings\property-ray_direction.md`
- **Gist:** Dynamic-paint brush option choosing the projection ray direction, canvas normal or brush normal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — dynamic paint (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Event

### L06-0129 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Event\property-direction.md`
- **Gist:** Direction of a mouse drag event: any, north, east, south or west.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — UI input event, unrelated to the screen-direction law.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ExplodeModifier

### L06-0130 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ExplodeModifier\property-use_edge_cut.md`
- **Gist:** Explode-modifier option that cuts face edges to make cleaner mesh shrapnel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — mesh shatter (a title match on "cut"); debris in 323 is non-mesh particles (owner rule 3).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FCurve

### L06-0131 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FCurve\function-convert_to_keyframes.md`
- **Gist:** Turns an F-curve's raw per-frame samples back into editable keyframes with linear interpolation.
- **Verdict:** REFERENCE
- **Applies to:** SpiderData323 vs SpiderData319 rows; C7; QA-ANI-01
- **How:** 319's data were samples (one Euler row per 1/30 s), so the runtime interpolated between distant samples through 139 studs/s swings and 360° spins (teardown §2.2). 323 stores sparse keys with eases plus library clips decoded once at `new()`; only the harness samples, at 60/240 Hz. Proposal for C7: no importer that turns dense rows into keys.
- **Check:** QA-ANI-01

### L06-0132 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FCurve\property-keyframe_points.md`
- **Gist:** An F-curve's collection of user-editable keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — key collection mapped at L06-0057.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FieldSettings

### L06-0133 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FieldSettings\property-z_direction.md`
- **Gist:** Force-field option to act along the positive, negative or both Z directions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — physics force field (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileAssetSelectIDFilter

### L06-0134 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileAssetSelectIDFilter\property-experimental_filter_camera.md`
- **Gist:** Asset-browser filter that shows camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — file-browser filter.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter

### L06-0135 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter\property-category_animation.md`
- **Gist:** File-browser filter that shows animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — file-browser filter.
- **Check:** —

### L06-0136 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter\property-filter_camera.md`
- **Gist:** File-browser filter that shows camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same filter as L06-0134.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams

### L06-0137 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams\property-directory.md`
- **Gist:** Directory currently shown in Blender's file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — file-browser path.
- **Check:** —

### L06-0138 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams\property-filter_search.md`
- **Gist:** Name or tag filter, with wildcards, in Blender's file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — file-browser search field.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings

### L06-0139 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings\property-cache_directory.md`
- **Gist:** Folder that stores a fluid simulation's cache files.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — fluid-simulation cache path.
- **Check:** —

### L06-0140 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings\property-noise_time_anim.md`
- **Gist:** Animation time of the noise added to a fluid simulation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — fluid-simulation noise; 323's noise layers are bounded sine sums (§9.3).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FollowTrackConstraint

### L06-0141 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FollowTrackConstraint\property-camera.md`
- **Gist:** Camera to which a follow-track constraint parents tracked motion, defaulting to the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion-tracking constraint.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet

### L06-0142 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet\property-exclude_silhouette.md`
- **Gist:** Freestyle line-set option that excludes silhouette edges.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Freestyle line selection (a title match on "silhouette").
- **Check:** —

### L06-0143 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet\property-select_silhouette.md`
- **Gist:** Freestyle line-set option that selects silhouette edges between visible and hidden faces.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L06-0142.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle

### L06-0144 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle\property-animation_data.md`
- **Gist:** Pointer from a Freestyle line style to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

### L06-0145 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle\property-texture_spacing.md`
- **Gist:** Spacing of textures along a Freestyle stroke.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — line-style texturing (a title match on "spacing").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GPencilSculptGuide

### L06-0146 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GPencilSculptGuide\property-spacing.md`
- **Gist:** Distance between guide lines for Grease Pencil sculpting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — drawing guide (a title match on "spacing").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilFrame

### L06-0147 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilFrame\property-keyframe_type.md`
- **Gist:** Tags a Grease Pencil frame as key, breakdown, extreme, jitter (filler or baked) or generated, to classify keys visually.
- **Verdict:** REFERENCE
- **Applies to:** C2 pose and phase tables; QA-ANI-09, QA-ANI-10
- **How:** Use the same vocabulary in C2's tables (not in the spec): extremes at every strike peak and contact, breakdowns that set each arc between them, "generated" for constraint-solved results. "Jitter" — keys on every frame — describes 319's baked rows and has no place in 323.
- **Check:** QA-ANI-09, QA-ANI-10

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier

### L06-0148 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_far.md`
- **Gist:** Far clipping distance of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Grease Pencil line-art rendering.
- **Check:** —

### L06-0149 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_near.md`
- **Gist:** Near clipping distance of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L06-0148.
- **Check:** —

### L06-0150 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_size.md`
- **Gist:** Orthographic coverage of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L06-0148.
- **Check:** —

### L06-0151 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-silhouette_filtering.md`
- **Gist:** Line-art choice between contours, group silhouettes and individual silhouettes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L06-0148.
- **Check:** —

### L06-0152 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-source_camera.md`
- **Gist:** Camera object the line-art modifier uses instead of the active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L06-0148.
- **Check:** —

### L06-0153 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_custom_camera.md`
- **Gist:** Switch that makes line art use a custom camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L06-0148.
- **Check:** —

### L06-0154 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_invert_silhouette.md`
- **Gist:** Line-art option that selects anti-silhouette lines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L06-0148.
- **Check:** —

### L06-0155 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_offset_towards_custom_camera.md`
- **Gist:** Line-art option to offset strokes toward the custom camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L06-0148.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier

### L06-0156 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier\property-use_negative_direction.md`
- **Gist:** Grease Pencil shrinkwrap option letting points move in the axis's negative direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — modifier projection direction.
- **Check:** —

### L06-0157 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier\property-use_positive_direction.md`
- **Gist:** Grease Pencil shrinkwrap option letting points move in the axis's positive direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L06-0156.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencil

### L06-0158 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencil\property-animation_data.md`
- **Gist:** Pointer from a legacy Grease Pencil object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3

### L06-0159 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3\property-animation_data.md`
- **Gist:** Pointer from a Grease Pencil v3 object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

### L06-0160 · S03, S07, S09, S10b
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3\property-onion_keyframe_type.md`
- **Gist:** Filters which key types appear as onion-skin ghosts around the current Grease Pencil frame.
- **Verdict:** REFERENCE
- **Applies to:** QA-VIS-02, QA-VIS-03; SpiderUltPreview323; C8
- **How:** Proposal for C8: one onion-skin still per key action — the dive, the heel kick, the uppercut launch, the vault and the flying kick — made by cloning the double at 0.05 s steps with transparency ≈ 0.7 in an Edit preview cleaned up in the same call (owner rule 12), so spacing, arcs and the single rotations read in one image.
- **Check:** QA-VIS-02, QA-VIS-03

## 05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary

### L06-0161 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary\property-hierarchy_root.md`
- **Gist:** The library-override ID at the root of the override hierarchy this ID belongs to.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — linked-library overrides (a title match on "hierarchy").
- **Check:** —

### L06-0162 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary\property-is_in_hierarchy.md`
- **Gist:** Whether a library override belongs to a hierarchy or stands alone.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same override group as L06-0161.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ID

### L06-0163 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-animation_data_clear.md`
- **Gist:** Removes all animation data from an ID.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender data operation; 323 cleanup is the director's restore list (§9.7).
- **Check:** —

### L06-0164 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-animation_data_create.md`
- **Gist:** Creates animation data on an ID type that supports it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L06-0163.
- **Check:** —

### L06-0165 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-override_hierarchy_create.md`
- **Gist:** Makes an editable local override copy of a linked data-block and most of its dependencies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same override group as L06-0161.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip

### L06-0166 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip\property-animation_offset_end.md`
- **Gist:** Image-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0167 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip\property-animation_offset_start.md`
- **Gist:** Image-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\KeyMapItem

### L06-0168 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\KeyMapItem\property-direction.md`
- **Gist:** Direction of a key-map drag event: any, north, east, south or west.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same drag direction as L06-0129.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Key

### L06-0169 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Key\property-animation_data.md`
- **Gist:** Pointer from a shape-key block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Lattice

### L06-0170 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Lattice\property-animation_data.md`
- **Gist:** Pointer from a lattice to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\LightProbe

### L06-0171 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\LightProbe\property-animation_data.md`
- **Gist:** Pointer from a light probe to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Light

### L06-0172 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Light\property-animation_data.md`
- **Gist:** Pointer from a light data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095; 323's hit light is animated by SpiderFX323U on time, not keys.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip

### L06-0173 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip\property-animation_offset_end.md`
- **Gist:** Mask-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0174 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip\property-animation_offset_start.md`
- **Gist:** Mask-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Mask

### L06-0175 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Mask\property-animation_data.md`
- **Gist:** Pointer from a mask data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Material

### L06-0176 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Material\property-animation_data.md`
- **Gist:** Pointer from a material to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Mesh

### L06-0177 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Mesh\property-animation_data.md`
- **Gist:** Pointer from a mesh data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MetaBall

### L06-0178 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaBall\property-animation_data.md`
- **Gist:** Pointer from a metaball data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip

### L06-0179 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip\property-animation_offset_end.md`
- **Gist:** Meta-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0180 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip\property-animation_offset_start.md`
- **Gist:** Meta-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClipProxy

### L06-0181 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipProxy\property-directory.md`
- **Gist:** Folder where a movie clip's proxy files are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — proxy media path (a title match on "directory").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip

### L06-0182 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip\property-animation_offset_end.md`
- **Gist:** Movie-clip-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0183 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip\property-animation_offset_start.md`
- **Gist:** Movie-clip-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClip

### L06-0184 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClip\property-animation_data.md`
- **Gist:** Pointer from a movie clip to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

### L06-0185 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClip\property-use_proxy_custom_directory.md`
- **Gist:** Stores a clip's proxy images in a custom folder instead of beside the movie.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same proxy-path group as L06-0181.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip

### L06-0186 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip\property-animation_offset_end.md`
- **Gist:** Movie-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0187 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip\property-animation_offset_start.md`
- **Gist:** Movie-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker

### L06-0188 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker\property-search_max.md`
- **Gist:** Corner of a tracking marker's search area, normalised and relative to the marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion-tracking search area (a title match on "search").
- **Check:** —

### L06-0189 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker\property-search_min.md`
- **Gist:** Opposite corner of a tracking marker's search area, normalised and relative to the marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L06-0188.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject

### L06-0190 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-is_camera.md`
- **Gist:** Marks a tracking object as the camera being solved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking.
- **Check:** —

### L06-0191 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-keyframe_a.md`
- **Gist:** First frame used to initialise a tracking reconstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — solver "keyframes" for match-moving, not animation keys.
- **Check:** —

### L06-0192 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-keyframe_b.md`
- **Gist:** Second frame used to initialise a tracking reconstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L06-0191.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingReconstruction

### L06-0193 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingReconstruction\property-cameras.md`
- **Gist:** Collection of cameras solved by tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same collection as L06-0070.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings

### L06-0194 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-default_motion_model.md`
- **Gist:** Default motion model for new tracks, from location only up to perspective variants.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking.
- **Check:** —

### L06-0195 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-default_search_size.md`
- **Gist:** Size of the search area for newly created tracks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tracking-settings group as L06-0194.
- **Check:** —

### L06-0196 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-use_keyframe_selection.md`
- **Gist:** Lets the tracking solver pick its own initial keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tracking-settings group as L06-0194.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack

### L06-0197 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack\property-motion_model.md`
- **Gist:** Motion model one track uses while tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L06-0194 on a single track.
- **Check:** —

### L06-0198 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack\property-select_search.md`
- **Gist:** Whether a track's search area is selected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — tracking UI selection.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip

### L06-0199 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip\property-animation_offset_end.md`
- **Gist:** Multicam-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0200 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip\property-animation_offset_start.md`
- **Gist:** Multicam-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip

### L06-0201 · S08b, S11a, global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_influence.md`
- **Gist:** Lets a keyed F-curve drive an NLA strip's influence instead of its automatic blend-in and blend-out ramps.
- **Verdict:** REFERENCE
- **Applies to:** layer `weight`, blendIn/blendOut; `hand` constraint weight keys; C2, C3, C7; QA-ANI-01, QA-ANI-05
- **How:** Default to the automatic ramps (blendIn/blendOut) and key a weight only where the brief asks for a partial layer — the 40 % Stunned upper-body layer over DownedHit in S11a, the hand constraint holding the roof edge (C-16, 13.30–14.72). Keyed weights must start and end at their ramp values so no layer appears or vanishes in one frame.
- **Check:** QA-ANI-01, QA-ANI-05

### L06-0202 · S05, S06
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_time.md`
- **Gist:** Lets a keyed F-curve drive an NLA strip's local time instead of plain linear playback.
- **Verdict:** REFERENCE
- **Applies to:** clip `speed` keys; target Slash1 7.30–9.10; C2 §6, C3; QA-ANI-11, QA-ANI-01
- **How:** S06's slowed lunge is this: the target's Slash1 runs at 1×, drops to 0.1× for 7.95–9.05 and returns to 1×, with local time = from + ∫speed. Integrate each speed segment analytically so local time stays continuous at every speed change, then confirm the fist still passes at 9.10 with 0.5 ± 0.15 studs of air (C-09).
- **Check:** QA-ANI-11, QA-ANI-01

### L06-0203 · S01, S05, S07, S15
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_time_cyclic.md`
- **Gist:** Wraps an animated strip time so it cycles between the action's start and end frames.
- **Verdict:** REFERENCE
- **Applies to:** clip `loop`; Spider316_Idle, StanceA, BlockIdle, HurtIdle; C2, C3, C7; QA-ANI-01
- **How:** Looping clips (Spider316_Idle 3.2 s, StanceA, BlockIdle, HurtIdle 2.63 s) sample local time modulo their length. Proposal for C7: test each looped clip's seam once at `new()` (last-to-first step ≤ 30°, QA-ANI-01) and crossfade 0.1 s across the wrap if it fails, which is what Blender's cycle-aware keying protects.
- **Check:** QA-ANI-01

## 05 Models and Materials\Capability Library\Blender Members\Types\NodeTree

### L06-0204 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodeTree\property-animation_data.md`
- **Gist:** Pointer from a node tree to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NodesModifierBake

### L06-0205 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodesModifierBake\property-directory.md`
- **Gist:** Disk folder where a geometry-nodes bake is stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node bake cache; 323 bakes nothing (see L06-0015).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NodesModifier

### L06-0206 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodesModifier\property-bake_directory.md`
- **Gist:** Disk folder where a nodes modifier stores its bake data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same bake path as L06-0205.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NormalEditModifier

### L06-0207 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NormalEditModifier\property-use_direction_parallel.md`
- **Gist:** Gives all custom normals one direction, from origin to target, in directional mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — mesh normals (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ObjectSolverConstraint

### L06-0208 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ObjectSolverConstraint\property-camera.md`
- **Gist:** Camera to which an object-solver constraint parents motion, defaulting to the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0141 on another tracking constraint.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Object

### L06-0209 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\function-calc_matrix_camera.md`
- **Gist:** Builds a camera object's projection matrix for a given render width, height and scale factors.
- **Verdict:** REFERENCE
- **Applies to:** SpiderUltPreview323 projection probes; C8; QA-CAM-05, QA-CAM-06
- **How:** Proposal for C8: the harness computes screen positions from each shot's own vertical FOV and a declared aspect (16:9 and 4:3) rather than from Studio's viewport size, so QA-CAM-05 gives the same answer on any monitor: tan(vfov/2) sets the half-height of the view and aspect × that value the half-width.
- **Check:** QA-CAM-05, QA-CAM-06

### L06-0210 · S07, S12a, S16
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\function-camera_fit_coords.md`
- **Gist:** Computes where a camera must stand, or its orthographic scale, to see every one of a set of points.
- **Verdict:** REFERENCE
- **Applies to:** C1 framing; Phase C clearance moves (build log); QA-CAM-05, QA-CAM-04
- **How:** When Phase C must move a camera for clearance (QA-CAM-04), use a fit like this instead of eyeballing: keep aim and FOV, slide along the view axis to the nearest position where both fighters' bounding points (or the strands' wall ends in S16) stay inside the action-safe frame, then log the before and after values in the build log (brief §0).
- **Check:** QA-CAM-05, QA-CAM-04

### L06-0211 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-animation_data.md`
- **Gist:** Pointer from an object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

### L06-0212 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-animation_visualization.md`
- **Gist:** An object's motion-visualisation settings (the field reuses the generic animation-data label).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L06-0006.
- **Check:** —

### L06-0213 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-motion_path.md`
- **Gist:** An object's cached motion path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L06-0006.
- **Check:** —

### L06-0214 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-pose.md`
- **Gist:** The current pose of an armature object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose concept is mapped at L06-0073.
- **Check:** —

### L06-0215 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-use_camera_lock_parent.md`
- **Gist:** When the viewport is locked to the camera, moves the camera's parent instead of the camera itself.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport navigation; 323's train-space cameras are computed each frame, not parented.
- **Check:** —

### L06-0216 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-visible_camera.md`
- **Gist:** Whether an object is visible to camera rays when rendering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — render visibility; 323 hides other players locally through SpiderStage323.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\OceanModifier

### L06-0217 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\OceanModifier\property-wave_direction.md`
- **Gist:** Main direction of aligned waves in the ocean modifier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — ocean simulation (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ParticleSettings

### L06-0218 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ParticleSettings\property-animation_data.md`
- **Gist:** Pointer from particle settings to their animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ParticleSystem

### L06-0219 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ParticleSystem\property-use_keyed_timing.md`
- **Gist:** Uses key times for a keyed particle system.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keyed particles; 323 particles are Roblox emitters timed by SpiderFX323U (C4).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PointCloud

### L06-0220 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PointCloud\property-animation_data.md`
- **Gist:** Pointer from a point cloud to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PoseBone

### L06-0221 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PoseBone\property-motion_path.md`
- **Gist:** A pose bone's cached motion path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L06-0006.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Pose

### L06-0222 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\function-apply_pose_from_action.md`
- **Gist:** Evaluates an action at a given time and applies the result to the selected bones, or all bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — mapped at L06-0073 (a clip layer sampled at local time).
- **Check:** —

### L06-0223 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\function-blend_pose_from_action.md`
- **Gist:** Evaluates an action at a given time and blends it into the current pose by a factor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — mapped at L06-0073 (a clip layer with a weight).
- **Check:** —

### L06-0224 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\property-animation_visualization.md`
- **Gist:** An armature pose's motion-visualisation settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L06-0006.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit

### L06-0225 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-keyframe_new_handle_type.md`
- **Gist:** Handle type given to new keyframes, auto-clamped by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — handle types are mapped at L06-0062 (clamped-tangent proposal).
- **Check:** —

### L06-0226 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-keyframe_new_interpolation_type.md`
- **Gist:** Interpolation for the first key of a new F-curve, Bézier by default, with eased and overshooting alternatives.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — interpolation modes are mapped at L06-0062.
- **Check:** —

### L06-0227 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-show_only_selected_curve_keyframes.md`
- **Gist:** Shows and edits keyframes only on selected F-curves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — graph-editor display preference.
- **Check:** —

### L06-0228 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_anim_channel_group_colors.md`
- **Gist:** Colours animation channels by their group, such as bone groups.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor display preference.
- **Check:** —

### L06-0229 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_auto_keyframe_insert_needed.md`
- **Gist:** Makes auto-keying skip keys that would not change the animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — keying preference; 323 keys are authored data tables, not recorded.
- **Check:** —

### L06-0230 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_duplicate_camera.md`
- **Gist:** Duplicates camera data together with a duplicated camera object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — duplication preference.
- **Check:** —

### L06-0231 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_keyframe_insert_available.md`
- **Gist:** Inserts keys only on properties that are already animated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-preference group as L06-0229.
- **Check:** —

### L06-0232 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_keyframe_insert_needed.md`
- **Gist:** Makes manual keying skip keys that would not change the animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-preference group as L06-0229.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths

### L06-0233 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-animation_player.md`
- **Gist:** Path to a custom external player for animations and frame sequences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — file-path preference; playback review is mapped at L06-0033.
- **Check:** —

### L06-0234 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-animation_player_preset.md`
- **Gist:** Preset choice of external frame player, the built-in one by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233.
- **Check:** —

### L06-0235 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-font_directory.md`
- **Gist:** Default folder Blender searches for fonts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233.
- **Check:** —

### L06-0236 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-i18n_branches_directory.md`
- **Gist:** Folder of a local translation checkout used to translate the interface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233.
- **Check:** —

### L06-0237 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-render_cache_directory.md`
- **Gist:** Folder where raw render results are cached.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233.
- **Check:** —

### L06-0238 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-render_output_directory.md`
- **Gist:** Default render output folder for new scenes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233.
- **Check:** —

### L06-0239 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-sound_directory.md`
- **Gist:** Default folder Blender searches for sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233; 323 audio uses existing Sound135 ids only.
- **Check:** —

### L06-0240 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-temporary_directory.md`
- **Gist:** Folder for temporary save files, ignored if it does not exist.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233.
- **Check:** —

### L06-0241 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-texture_directory.md`
- **Gist:** Default folder Blender searches for textures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L06-0233; 323 reuses existing texture ids (no uploads).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput

### L06-0242 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput\property-ndof_lock_camera_pan_zoom.md`
- **Gist:** With a 3D mouse, pans and zooms the camera view instead of leaving it when orbiting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 3D-mouse navigation preference.
- **Check:** —

### L06-0243 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput\property-touchpad_scroll_direction.md`
- **Gist:** Traditional or natural touchpad scroll direction on Wayland.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — input preference (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView

### L06-0244 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-pie_animation_timeout.md`
- **Gist:** Time for a pie menu's unfold animation, in hundredths of a second.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — interface animation (a title match on "animation").
- **Check:** —

### L06-0245 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-view2d_grid_spacing_min.md`
- **Gist:** Minimum number of pixels between grid lines in 2D editors.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor grid display.
- **Check:** —

### L06-0246 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-view_frame_keyframes.md`
- **Gist:** Number of keyframes around the cursor kept in view when framing the timeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — timeline view preference.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Preferences

### L06-0247 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Preferences\property-use_recent_searches.md`
- **Gist:** Sorts recently searched items to the top of search menus.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — interface search preference.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Property

### L06-0248 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Property\property-is_animatable.md`
- **Gist:** Whether an RNA property can be animated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender property metadata.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D

### L06-0249 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D\property-view_camera_offset.md`
- **Gist:** View shift applied while looking through the camera in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport display of the camera view.
- **Check:** —

### L06-0250 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D\property-view_camera_zoom.md`
- **Gist:** Zoom factor of the viewport's camera view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same viewport camera-view group as L06-0249.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine

### L06-0251 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine\function-camera_model_matrix.md`
- **Gist:** Render-engine call returning a camera's normalised model matrix, optionally for spherical stereo.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — render-engine API.
- **Check:** —

### L06-0252 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine\function-camera_shift_x.md`
- **Gist:** Render-engine call returning a camera's horizontal lens shift.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same render-engine group as L06-0251; Roblox has no lens shift (L06-0050).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderLayer

### L06-0253 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderLayer\property-use_motion_blur.md`
- **Gist:** Renders motion blur in this render layer when the scene enables it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings

### L06-0254 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_position.md`
- **Gist:** Places the shutter interval at, before or after the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

### L06-0255 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_shutter.md`
- **Gist:** Shutter time in frames between opening and closing, half a frame by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

### L06-0256 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_shutter_curve.md`
- **Gist:** Curve describing how far the shutter is open over time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

### L06-0257 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled 3D scene motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

### L06-0258 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_stamp_camera.md`
- **Gist:** Writes the active camera's name into the metadata of rendered images.
- **Verdict:** REFERENCE
- **Applies to:** QA-VIS-02, QA-VIS-03 evidence stills; 04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/; C8
- **How:** Proposal for C8: stamp every evidence still and filmstrip frame with shot id, t, τ and FOV in its file name or a sidecar line (e.g., `S10b_t17.000_tau17.000_fov44`), so the QA-VIS-02 receipts and the build log can be matched to the spec without guessing.
- **Check:** QA-VIS-02, QA-VIS-03

### L06-0259 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_stamp_lens.md`
- **Gist:** Writes the active camera's lens into the metadata of rendered images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same stamp idea as L06-0258 (FOV in the still's label).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneDisplay

### L06-0260 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneDisplay\property-light_direction.md`
- **Gist:** Direction of the workbench light used for viewport shadows and highlights.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport lighting; 323's sun comes from Lighting ClockTime 17.6 and latitude 41 (§4.5).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE

### L06-0261 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_depth_scale.md`
- **Gist:** EEVEE setting that limits background bleeding onto the blurred foreground.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

### L06-0262 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_max.md`
- **Gist:** Maximum distance in pixels that EEVEE motion blur may spread.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

### L06-0263 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_steps.md`
- **Gist:** Number of EEVEE accumulation steps used for accurate motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneRenderView

### L06-0264 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneRenderView\property-camera_suffix.md`
- **Gist:** Suffix that selects the cameras of one view in a stereo or multi-view render.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — multi-view rendering.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip

### L06-0265 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-animation_offset_end.md`
- **Gist:** Scene-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0266 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-animation_offset_start.md`
- **Gist:** Scene-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0267 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-scene_camera.md`
- **Gist:** Overrides which camera a sequencer scene strip renders through.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — sequencer scene strips; 323's shot camera is chosen by `C.Shot(t)` (L06-0014).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Scene

### L06-0268 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Scene\property-animation_data.md`
- **Gist:** Pointer from a scene to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

### L06-0269 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Scene\property-camera.md`
- **Gist:** The scene's active camera used for rendering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender scene state; 323's single camera is held through the director's lease (§9.7).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Screen

### L06-0270 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Screen\property-is_animation_playing.md`
- **Gist:** Read-only flag showing that animation playback is running.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor playback state.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ScriptDirectory

### L06-0271 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ScriptDirectory\property-directory.md`
- **Gist:** Alternate script path with startup, add-on, module and preset subfolders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same script-path member as L06-0078.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Sculpt

### L06-0272 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Sculpt\property-symmetrize_direction.md`
- **Gist:** Source and destination sides for the sculpt symmetrise operator.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — sculpting (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SequencerTimelineOverlay

### L06-0273 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SequencerTimelineOverlay\property-show_strip_retiming.md`
- **Gist:** Draws retiming keys on top of sequencer strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — sequencer overlay; retiming itself is mapped at L06-0076.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTangent

### L06-0274 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTangent\property-direction_type.md`
- **Gist:** Method the tangent shader node uses, such as radial around an axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — shader node (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick

### L06-0275 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick\property-squash.md`
- **Gist:** Width factor for brick rows picked by the offset frequency in the brick texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — procedural texture (a title match on "squash"; not squash-and-stretch).
- **Check:** —

### L06-0276 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick\property-squash_frequency.md`
- **Gist:** How often rows of the brick texture are squashed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same brick-texture group as L06-0275.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexSky

### L06-0277 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexSky\property-sun_direction.md`
- **Gist:** Direction from which the sky texture's sun shines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender sky texture; 323 uses the default Roblox sky with the sun set by ClockTime 17.6 and latitude 41 (§4.5).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier

### L06-0278 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier\property-use_negative_direction.md`
- **Gist:** Shrinkwrap option letting vertices move in the axis's negative direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same option as L06-0156 on the mesh modifier.
- **Check:** —

### L06-0279 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier\property-use_positive_direction.md`
- **Gist:** Shrinkwrap option letting vertices move in the axis's positive direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same option as L06-0157 on the mesh modifier.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip

### L06-0280 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip\property-animation_offset_end.md`
- **Gist:** Sound-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

### L06-0281 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip\property-animation_offset_start.md`
- **Gist:** Sound-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L06-0087.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor

### L06-0282 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor\property-show_graph_tracks_motion.md`
- **Gist:** Shows the speed curves of selected tracks in the clip editor's graph.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion-tracking display.
- **Check:** —

### L06-0283 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor\property-show_marker_search.md`
- **Gist:** Shows the search box of tracking markers in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tracking search area as L06-0188.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor

### L06-0284 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor\property-show_pose_markers.md`
- **Gist:** Shows the active action's own markers instead of scene markers in the action editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor display; action markers are mapped at L06-0043.
- **Check:** —

### L06-0285 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor\property-use_auto_merge_keyframes.md`
- **Gist:** Merges keys that land close together after a transform in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor behaviour; the no-duplicate-times rule for 323 key tables is at L06-0057.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor

### L06-0286 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor\property-use_auto_merge_keyframes.md`
- **Gist:** Merges keys that land close together after a transform in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same option as L06-0285 in another editor.
- **Check:** —

### L06-0287 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor\property-use_only_selected_keyframe_handles.md`
- **Gist:** Shows and edits handles only on selected keys in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — graph-editor display.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeEditor

### L06-0288 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeEditor\property-insert_offset_direction.md`
- **Gist:** Side to which nodes shift when a node is inserted between them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node editor (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeOverlay

### L06-0289 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeOverlay\property-show_timing.md`
- **Gist:** Overlay showing each node's last execution time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node profiling; 323's cost is measured per frame in the harness (§9.9).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceOutliner

### L06-0290 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceOutliner\property-use_filter_object_camera.md`
- **Gist:** Outliner filter that shows camera objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — outliner filter.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties

### L06-0291 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties\property-search_filter.md`
- **Gist:** Live search string in the properties editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — interface search field.
- **Check:** —

### L06-0292 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties\property-tab_search_results.md`
- **Gist:** Whether each visible properties tab holds a search match.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same search feature as L06-0291.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceSequenceEditor

### L06-0293 · S10b, S07, global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceSequenceEditor\property-show_overexposed.md`
- **Gist:** Marks overexposed areas of the sequencer preview with zebra stripes.
- **Verdict:** REFERENCE
- **Applies to:** owner rule 6 (never blinding white); QA-VFX-02, QA-VFX-04; S10b 17.00; C4, C8
- **How:** Proposal for C8: a zebra test on captured stills at the warm flash (17.00) and the medium hit stacks (10.40, 11.25, 12.95), plus one golden-hour wide per act — count pixels with every channel ≥ 250; a clipped patch larger than the flare core fails, putting a number beside "never white" and bloom threshold ≥ 1.25.
- **Check:** QA-VFX-02, QA-VFX-04

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D

### L06-0294 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-camera.md`
- **Gist:** Camera used by one viewport when it is unlocked from the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport camera.
- **Check:** —

### L06-0295 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-lens.md`
- **Gist:** Field of view of the free viewport, given as a lens value.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport lens, not a render camera (lens maths: L06-0024).
- **Check:** —

### L06-0296 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-lock_camera.md`
- **Gist:** Lets viewport navigation move the camera while in camera view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport navigation.
- **Check:** —

### L06-0297 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_camera_path.md`
- **Gist:** Shows the camera path reconstructed by motion tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion-tracking display.
- **Check:** —

### L06-0298 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_gizmo_camera_dof_distance.md`
- **Gist:** Viewport gizmo for adjusting the camera's focus distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport gizmo; S06's focus distance is mapped at L06-0053.
- **Check:** —

### L06-0299 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_gizmo_camera_lens.md`
- **Gist:** Viewport gizmo for adjusting focal length or orthographic scale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport gizmo.
- **Check:** —

### L06-0300 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_object_select_camera.md`
- **Gist:** Allows cameras to be selected in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport selection.
- **Check:** —

### L06-0301 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_object_viewport_camera.md`
- **Gist:** Shows camera objects in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport display.
- **Check:** —

### L06-0302 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_stereo_3d_cameras.md`
- **Gist:** Shows the left and right stereo cameras in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — stereo display (see L06-0055).
- **Check:** —

### L06-0303 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-use_local_camera.md`
- **Gist:** Uses a viewport-local camera instead of the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport camera.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Speaker

### L06-0304 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Speaker\property-animation_data.md`
- **Gist:** Pointer from a speaker object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\StripProxy

### L06-0305 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\StripProxy\property-directory.md`
- **Gist:** Folder where a sequencer strip's proxy files are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same proxy path as L06-0181.
- **Check:** —

### L06-0306 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\StripProxy\property-use_proxy_custom_directory.md`
- **Gist:** Stores a sequencer strip's proxy files in a custom folder.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same proxy option as L06-0185.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Strip

### L06-0307 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Strip\property-show_retiming_keys.md`
- **Gist:** Shows a strip's retiming keys so they can be moved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same overlay as L06-0273.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks

### L06-0308 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks\property-squash.md`
- **Gist:** Width factor for brick rows in the legacy bricks texture node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same brick-texture setting as L06-0275.
- **Check:** —

### L06-0309 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks\property-squash_frequency.md`
- **Gist:** Squashes every Nth row of the legacy bricks texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same brick-texture setting as L06-0275.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Texture

### L06-0310 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Texture\property-animation_data.md`
- **Gist:** Pointer from a texture to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor

### L06-0311 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor\property-path_keyframe_after.md`
- **Gist:** Theme colour of path keyframes after the current frame in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — interface theme colour.
- **Check:** —

### L06-0312 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor\property-path_keyframe_before.md`
- **Gist:** Theme colour of path keyframes before the current frame in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme group as L06-0311.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet

### L06-0313 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe.md`
- **Gist:** Theme colour of keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — interface theme colour.
- **Check:** —

### L06-0314 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0315 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0316 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_breakdown.md`
- **Gist:** Theme colour of breakdown keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313; key types are mapped at L06-0147.
- **Check:** —

### L06-0317 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_breakdown_selected.md`
- **Gist:** Theme colour of selected breakdown keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0318 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_extreme.md`
- **Gist:** Theme colour of extreme keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313; key types are mapped at L06-0147.
- **Check:** —

### L06-0319 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_extreme_selected.md`
- **Gist:** Theme colour of selected extreme keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0320 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_generated.md`
- **Gist:** Theme colour of tool-generated keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0321 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_generated_selected.md`
- **Gist:** Theme colour of selected tool-generated keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0322 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_jitter.md`
- **Gist:** Theme colour of jitter (filler) keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313; key types are mapped at L06-0147.
- **Check:** —

### L06-0323 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_jitter_selected.md`
- **Gist:** Theme colour of selected jitter keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0324 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_movehold.md`
- **Gist:** Theme colour of moving-hold keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313; key types are mapped at L06-0147.
- **Check:** —

### L06-0325 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_movehold_selected.md`
- **Gist:** Theme colour of selected moving-hold keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0326 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_scale_factor.md`
- **Gist:** Scale factor for the drawn height of keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme group as L06-0313.
- **Check:** —

### L06-0327 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_selected.md`
- **Gist:** Theme colour of selected keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor

### L06-0328 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the NLA editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0329 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the NLA editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor

### L06-0330 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe.md`
- **Gist:** Theme colour of keyframes in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0331 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0332 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0333 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_breakdown.md`
- **Gist:** Theme colour of breakdown keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0334 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_breakdown_selected.md`
- **Gist:** Theme colour of selected breakdown keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0335 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_generated.md`
- **Gist:** Theme colour of tool-generated keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0336 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_generated_selected.md`
- **Gist:** Theme colour of selected tool-generated keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0337 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_movehold.md`
- **Gist:** Theme colour of moving-hold keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0338 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_movehold_selected.md`
- **Gist:** Theme colour of selected moving-hold keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0339 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_selected.md`
- **Gist:** Theme colour of selected keyframes in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D

### L06-0340 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-bone_pose.md`
- **Gist:** Outline colour of selected pose bones in the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0341 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-bone_pose_active.md`
- **Gist:** Outline colour of the active pose bone in the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

### L06-0342 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-text_keyframe.md`
- **Gist:** Colour of the viewport text that marks keyed objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L06-0313.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TimelineMarker

### L06-0343 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TimelineMarker\property-camera.md`
- **Gist:** Camera that becomes active at a timeline marker's frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — frame-bound camera switching is mapped at L06-0014 (cuts as integer-frame events).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings

### L06-0344 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-keyframe_type.md`
- **Gist:** Key type given to newly inserted keys: key, breakdown, extreme, jitter or generated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — key-type vocabulary mapped at L06-0147.
- **Check:** —

### L06-0345 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-snap_anim_element.md`
- **Gist:** Chooses what transformed keys snap to: whole frames, whole seconds or the nearest marker.
- **Verdict:** REFERENCE
- **Applies to:** event-table cuts (§8.1); C7 validator; QA-CAM-01
- **How:** Proposal for the C7 validator: every cut time must be an exact 60 fps frame (t × 60 an integer; all 22 cuts in §8.1 are, e.g. 16.80 → 1008). 319 declared cuts at half frames (136.5, 166.5…), which is how its camera interpolated across five cuts. Other event times may fall between frames; they are sampled, never snapped.
- **Check:** QA-CAM-01

### L06-0346 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_cycle_aware.md`
- **Gist:** Keeps keys inserted into cyclic curves inside the cycle and keeps the loop ends in sync.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — loop seams are mapped at L06-0203.
- **Check:** —

### L06-0347 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_insert_auto.md`
- **Gist:** Automatic keying of objects, bones and masks whenever they are transformed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — interactive keying; 323 keys are authored data.
- **Check:** —

### L06-0348 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_insert_keyingset.md`
- **Gist:** Restricts automatic keying to the active keying set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same auto-keying group as L06-0347.
- **Check:** —

### L06-0349 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_snap_anim.md`
- **Gist:** Enables snapping while transforming keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — frame snapping is mapped at L06-0345.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TransformConstraint

### L06-0350 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TransformConstraint\property-use_motion_extrapolate.md`
- **Gist:** Lets a transformation constraint extrapolate beyond its mapped ranges.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender constraint option; 323's constraints are plant, hand, strike and look (§9.3).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UILayout

### L06-0351 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-prop_search.md`
- **Gist:** Interface layout call that draws a property field searchable against a collection.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — add-on interface scripting.
- **Check:** —

### L06-0352 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_menu_search.md`
- **Gist:** Interface template that adds a menu search field.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

### L06-0353 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_operator_search.md`
- **Gist:** Interface template that adds an operator search field.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

### L06-0354 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_search.md`
- **Gist:** Interface template drawing a searchable data-block selector with new and unlink buttons.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

### L06-0355 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_search_preview.md`
- **Gist:** Searchable data-block selector that shows preview thumbnails in rows and columns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo

### L06-0356 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-custom_directory.md`
- **Gist:** Local folder that holds an extension repository's extensions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — extension storage path.
- **Check:** —

### L06-0357 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-directory.md`
- **Gist:** Local folder containing an extension repository.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same extension-path group as L06-0356.
- **Check:** —

### L06-0358 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-use_custom_directory.md`
- **Gist:** Lets the user set where a repository's extensions are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same extension-path group as L06-0356.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UserSolidLight

### L06-0359 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserSolidLight\property-direction.md`
- **Gist:** Direction of one studio light used in solid viewport shading.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport lighting.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay

### L06-0360 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-show_camera_guides.md`
- **Gist:** Shows camera composition guides in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — composition guides are mapped at L06-0024.
- **Check:** —

### L06-0361 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-show_motion_paths.md`
- **Gist:** Shows the motion-path overlay in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L06-0006.
- **Check:** —

### L06-0362 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-use_gpencil_show_directions.md`
- **Gist:** Marks the start and end of Grease Pencil strokes with coloured dots.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — drawing overlay (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ViewLayer

### L06-0363 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ViewLayer\property-use_motion_blur.md`
- **Gist:** Renders motion blur in this view layer when the scene enables it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L06-0027.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Volume

### L06-0364 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Volume\property-animation_data.md`
- **Gist:** Pointer from a volume data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\WindowManager

### L06-0365 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\function-invoke_search_popup.md`
- **Gist:** Opens a search pop-up over an operator's enum property and runs the operator on confirmation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

### L06-0366 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\property-addon_search.md`
- **Gist:** Filters add-ons by name, author and category in the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — preferences search field.
- **Check:** —

### L06-0367 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\property-extension_search.md`
- **Gist:** Filters extensions by name, author and category in the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same search field as L06-0366.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\WipeStrip

### L06-0368 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WipeStrip\property-direction.md`
- **Gist:** Whether a sequencer wipe transition fades in or out.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video transition; 323 uses hard cuts plus the opening fade-up and the closing fade (§6).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\World

### L06-0369 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\World\property-animation_data.md`
- **Gist:** Pointer from a world data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L06-0095.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem

### L06-0370 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem\property-pose_is_controller_aim.md`
- **Gist:** Uses an action's poses as VR controller aim poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — VR session settings (a title match on "pose").
- **Check:** —

### L06-0371 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem\property-pose_is_controller_grip.md`
- **Gist:** Uses an action's poses as VR controller grip poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings

### L06-0372 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_angle.md`
- **Gist:** Rotation about Z to which VR headset rotation changes are applied.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0373 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_location.md`
- **Gist:** Location to which VR headset movement is applied.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0374 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_object.md`
- **Gist:** Object whose transform serves as the base for VR headset movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0375 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_type.md`
- **Gist:** Whether the VR view's base pose follows the scene camera, an object or a custom transform.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0376 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-show_object_select_camera.md`
- **Gist:** Allows camera selection inside the VR session.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0377 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-show_object_viewport_camera.md`
- **Gist:** Shows cameras inside the VR session.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState

### L06-0378 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\function-controller_pose_actions_set.md`
- **Gist:** Sets which actions define VR controller grip and aim poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0379 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\function-reset_to_base_pose.md`
- **Gist:** Resets the VR viewer's accumulated position and rotation changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0380 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\property-viewer_pose_location.md`
- **Gist:** Last known world location of the VR viewer, between the eyes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

### L06-0381 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\property-viewer_pose_rotation.md`
- **Gist:** Last known world rotation of the VR viewer, as a quaternion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L06-0370.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Namespaces

### L06-0382 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\anim.md`
- **Gist:** Index of Blender's anim operators: frame changes, channels, channel baking, drivers, keyframes, keying sets, action slots and the preview range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — operator index; mapped concepts are drivers (L06-0045), keys (L06-0062) and baking (L06-0015).
- **Check:** —

### L06-0383 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\camera.md`
- **Gist:** Index of the two camera operators: camera presets and safe-area presets.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — operator index; safe areas are mapped at L06-0024.
- **Check:** —

### L06-0384 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\export_anim.md`
- **Gist:** Index listing the operator that saves a BVH motion-capture file from an armature.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — mocap export; 323 exports no motion.
- **Check:** —

### L06-0385 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\import_anim.md`
- **Gist:** Index listing the operator that loads a BVH motion-capture file.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — mocap import; 323 uses only clip libraries already in the place (§9.4).
- **Check:** —

### L06-0386 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\pose.md`
- **Gist:** Index of Blender pose operators, including breakdown, push and relax pose sliders, quaternion flipping, rotation-mode setting, IK and motion-path tools.
- **Verdict:** REFERENCE
- **Applies to:** composer slerp/squad; C2 breakdown keys; C7; QA-ANI-01, QA-ANI-03
- **How:** Two lessons transfer. q and −q are the same orientation (Blender's quaternion flip), so before every slerp or squad the composer negates the next key when the dot product is negative — otherwise a joint spins the long way, like 319's 179° hip. And breakdown keys, placed between extremes, are what shape each arc in C2's intermediate poses.
- **Check:** QA-ANI-01, QA-ANI-03

### L06-0387 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\poselib.md`
- **Gist:** Index of pose-library operators: apply, blend, create, modify, copy, paste and convert legacy libraries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — operator index; the pose library is mapped at L06-0004.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\action

### L06-0388 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\action\keyframe_insert.md`
- **Gist:** Inserts keys in the action editor for all, selected or grouped channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — interactive keying operator; 323 keys are authored data.
- **Check:** —

### L06-0389 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\action\keyframe_type.md`
- **Gist:** Sets the type of selected keys: key, breakdown, moving hold, extreme, jitter or generated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — key-type vocabulary mapped at L06-0147.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\anim

### L06-0390 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_clear_button.md`
- **Gist:** Clears all keys on the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0391 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_clear_v3d.md`
- **Gist:** Removes all keyframe animation from the selected objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0392 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete.md`
- **Gist:** Deletes keys on the current frame for the properties of a keying set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0393 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_button.md`
- **Gist:** Deletes the current key of the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0394 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_by_name.md`
- **Gist:** Keymap alias for deleting keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0395 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_v3d.md`
- **Gist:** Removes keys on the current frame from the selected objects and bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0396 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert.md`
- **Gist:** Inserts keys on the current frame using the active keying set or the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0397 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_button.md`
- **Gist:** Inserts a key on the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0398 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_by_name.md`
- **Gist:** Keymap alias for inserting keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0399 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_menu.md`
- **Gist:** Inserts keys for a chosen keying set, prompting with a menu when none is set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0400 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\merge_animation.md`
- **Gist:** Merges the selected objects' animation into the active object's action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — action management; 323 keeps one spec per actor (§9.3).
- **Check:** —

### L06-0401 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\update_animated_transform_constraints.md`
- **Gist:** Updates curves and drivers on transform constraints in files from Blender 2.70 or earlier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — legacy file fix-up.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\armature

### L06-0402 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\armature\select_hierarchy.md`
- **Gist:** Selects the parent or children of the selected bones in edit mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — selection operator (a title match on "hierarchy").
- **Check:** —

### L06-0403 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\armature\switch_direction.md`
- **Gist:** Swaps head and tail along a chain of selected bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tool as L06-0003.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\buttons

### L06-0404 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\buttons\directory_browse.md`
- **Gist:** Opens a directory browser for a path field, with file-type filters and display modes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — file browser.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\clip

### L06-0405 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\camera_preset_add.md`
- **Gist:** Adds or removes a preset of tracking-camera intrinsics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — tracking intrinsics as in L06-0023.
- **Check:** —

### L06-0406 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\keyframe_delete.md`
- **Gist:** Deletes a tracking keyframe from the selected tracks at the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking.
- **Check:** —

### L06-0407 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\keyframe_insert.md`
- **Gist:** Inserts a tracking keyframe on the selected tracks at the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L06-0406.
- **Check:** —

### L06-0408 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\set_solver_keyframe.md`
- **Gist:** Sets the first or second keyframe the camera solver starts from.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — solver keyframes as in L06-0191.
- **Check:** —

### L06-0409 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\solve_camera.md`
- **Gist:** Solves camera motion from tracked points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the match-moving feature of L06-0005.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\constraint

### L06-0410 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\constraint\followpath_path_animate.md`
- **Gist:** Adds default evaluation-time animation to the path a follow-path constraint uses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — path animation mapped at L06-0017 (the train's zNose).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\curve

### L06-0411 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\curve\switch_direction.md`
- **Gist:** Reverses the direction of the selected curve splines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — curve editing (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\curves

### L06-0412 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\curves\switch_direction.md`
- **Gist:** Reverses the direction of the selected hair curves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same operation as L06-0411.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\cycles

### L06-0413 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\cycles\denoise_animation.md`
- **Gist:** Denoises a rendered animation sequence from multilayer EXR passes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline render post-process.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\file

### L06-0414 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\file\directory_new.md`
- **Gist:** Creates a new directory from the file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — file browser.
- **Check:** —

### L06-0415 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\file\edit_directory_path.md`
- **Gist:** Starts editing the directory field of the file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-browser group as L06-0414.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\font

### L06-0416 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\font\change_spacing.md`
- **Gist:** Changes the character spacing of 3D text.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — text objects (a title match on "spacing"); subtitles are plain UI text (owner rule 9).
- **Check:** —

### L06-0417 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\font\text_cut.md`
- **Gist:** Cuts the selected 3D text to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — text editing (a title match on "cut", not a film cut).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\graph

### L06-0418 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\graph\keyframe_insert.md`
- **Gist:** Inserts keys in the graph editor on all, selected, active or cursor channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L06-0388.
- **Check:** —

### L06-0419 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\graph\keyframe_jump.md`
- **Gist:** Jumps to the previous or next keyframe in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor navigation.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil

### L06-0420 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\bake_grease_pencil_animation.md`
- **Gist:** Bakes a Grease Pencil object's transform into drawing keyframes over a frame range, optionally reprojected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing bake; 323 bakes nothing (see L06-0015).
- **Check:** —

### L06-0421 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\primitive_arc.md`
- **Gist:** Draws predefined Grease Pencil strokes such as arcs, boxes, lines and circles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same drawing tool as L06-0016.
- **Check:** —

### L06-0422 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\stroke_switch_direction.md`
- **Gist:** Reverses the point order of the selected Grease Pencil strokes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same operation as L06-0411.
- **Check:** —

### L06-0423 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\weight_toggle_direction.md`
- **Gist:** Toggles add or subtract for the Grease Pencil weight-paint tool.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — weight painting (a title match on "direction").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\marker

### L06-0424 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\marker\camera_bind.md`
- **Gist:** Binds the selected camera to a marker on the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — frame-bound camera switching mapped at L06-0014.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\mask

### L06-0425 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\mask\switch_direction.md`
- **Gist:** Reverses the direction of the selected mask splines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same operation as L06-0411.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\mesh

### L06-0426 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\mesh\loopcut.md`
- **Gist:** Adds new edge loops between existing loops, with smoothness and falloff options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — mesh modelling (a title match on "cut").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\node

### L06-0427 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\node\links_cut.md`
- **Gist:** Cuts node links by dragging across them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — node editing (a title match on "cut").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\object

### L06-0428 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\anim_transforms_to_deltas.md`
- **Gist:** Moves an object's transform animation onto its delta transforms.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender transform layering; train-relative motion is handled by coordinate spaces and transfer segments (L06-0013).
- **Check:** —

### L06-0429 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\camera_add.md`
- **Gist:** Adds a camera object aligned to the world, the view or the 3D cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — scene editing.
- **Check:** —

### L06-0430 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\posemode_toggle.md`
- **Gist:** Turns pose mode on or off for an armature.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor mode.
- **Check:** —

### L06-0431 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\select_camera.md`
- **Gist:** Selects the active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — selection.
- **Check:** —

### L06-0432 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\select_hierarchy.md`
- **Gist:** Selects the parent or children of the active object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same selection operator as L06-0402, for objects.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\outliner

### L06-0433 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\outliner\collection_hierarchy_delete.md`
- **Gist:** Deletes the selected collection hierarchies in the outliner.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — outliner editing.
- **Check:** —

### L06-0434 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\outliner\show_hierarchy.md`
- **Gist:** Expands object entries and collapses everything else in the outliner.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same outliner group as L06-0433.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\particle

### L06-0435 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\particle\shape_cut.md`
- **Gist:** Cuts hair particles to match a shape object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — hair grooming (a title match on "cut").
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\pose

### L06-0436 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\pose\select_hierarchy.md`
- **Gist:** Selects the parent or children of the selected pose bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same selection operator as L06-0402.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\poselib

### L06-0437 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\apply_pose_asset.md`
- **Gist:** Applies a pose asset to the rig, with a blend factor and an optional flip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose library is mapped at L06-0004.
- **Check:** —

### L06-0438 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\blend_pose_asset.md`
- **Gist:** Interactively blends a pose asset into the rig, with a factor and an optional flip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose library is mapped at L06-0004.
- **Check:** —

### L06-0439 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\convert_old_object_poselib.md`
- **Gist:** Turns each pose marker of a legacy object pose library into a pose asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — legacy file conversion.
- **Check:** —

### L06-0440 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\convert_old_poselib.md`
- **Gist:** Turns each pose marker of the current action into a pose asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same legacy conversion as L06-0439.
- **Check:** —

### L06-0441 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\create_pose_asset.md`
- **Gist:** Creates a pose asset from the selected bones, with a name, library and catalogue.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose library is mapped at L06-0004.
- **Check:** —

### L06-0442 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\pose_asset_select_bones.md`
- **Gist:** Selects or deselects the bones a pose asset uses, optionally flipped.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — pose library at L06-0004 (the bones a pose uses = the layer's mask).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\render

### L06-0443 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\render\play_rendered_anim.md`
- **Gist:** Plays rendered frames or movies in the built-in or an external player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the player review idea is mapped at L06-0033.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\rigidbody

### L06-0444 · S04, S09
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\rigidbody\bake_to_keyframes.md`
- **Gist:** Bakes simulated rigid-body motion of the selected objects into keyframes over a frame range and step.
- **Verdict:** REFERENCE
- **Applies to:** root `pendulum` segments (web A swing, web V vault); C2 §5/§7, C7; QA-ANI-14, QA-ANI-04
- **How:** 323's only "bake" is internal and deterministic: the swing on A (4.40–4.90) and the vault on V are pre-simulated at `new()` at 240 Hz into a table and then sampled — never exported keys. Proposal for C7: assert during that pre-simulation that the rope length never grows and the body's long axis stays within 20° of the line (§7.2).
- **Check:** QA-ANI-14, QA-ANI-04

## 05 Models and Materials\Capability Library\Blender Operators\Operators\screen

### L06-0445 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_cancel.md`
- **Gist:** Stops playback and optionally returns to the starting frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — editor playback.
- **Check:** —

### L06-0446 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_play.md`
- **Gist:** Plays the animation forwards or in reverse, optionally synced.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same playback group as L06-0445.
- **Check:** —

### L06-0447 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_step.md`
- **Gist:** Steps through the animation by position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same playback group as L06-0445.
- **Check:** —

### L06-0448 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\keyframe_jump.md`
- **Gist:** Jumps to the previous or next keyframe.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same navigation as L06-0419.
- **Check:** —

### L06-0449 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\screenshot.md`
- **Gist:** Saves a picture of the whole Blender window.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender screenshots; 323 evidence stills are captured from Studio (QA-VIS-02).
- **Check:** —

### L06-0450 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\screenshot_area.md`
- **Gist:** Saves a picture of one editor area.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same screenshot tool as L06-0449.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer

### L06-0451 · S07, S08a, S10b
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_add_freeze_frame_slide.md`
- **Gist:** Adds a freeze frame to a sequencer strip and lets the editor slide it into position.
- **Verdict:** REFERENCE
- **Applies to:** holds {10.40, 2}, {11.25, 2}, {12.95, 2}, {17.00, 3} (§8.2); C-12, C-13, C-14, C-25; C7; QA-ANI-10
- **How:** The hit-stops are freeze frames on τ only: bodies, train, camera path and bursts freeze (burst TimeScale 0.05) while shake, audio, cuts and subtitles keep real time, so the impact sound and the camera punch land during the freeze, not after it. The holds are locked (§8.2); nothing may slide them.
- **Check:** QA-ANI-10

### L06-0452 · S07, S08a, S10b, S11a
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_add_transition_slide.md`
- **Gist:** Adds a smooth speed transition between two retimed segments and lets its duration be dragged.
- **Verdict:** REFERENCE
- **Applies to:** τ catch-up after each hold (§8.2); C7; QA-ANI-04; Open question Q1
- **How:** The catch-up is this transition, and the numbers are tight: the 3-frame hold leaves τ 0.05 s behind, recovered over 0.6 s at a mean 1.083×, so a smooth bell-shaped profile would peak ≈ 1.125×, over the 1.09× cap. Proposal for C7: flat-topped profiles (ramps ≤ 0.044 s after 17.00, ≤ 0.13 s after the 2-frame holds) — see Open question Q1.
- **Check:** QA-ANI-04

### L06-0453 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_freeze_frame_add.md`
- **Gist:** Adds a freeze frame of a set duration to a sequencer strip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the hold mapping is at L06-0451.
- **Check:** —

### L06-0454 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_key_add.md`
- **Gist:** Adds a retiming key at a timeline frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — retiming keys are mapped at L06-0076.
- **Check:** —

### L06-0455 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_key_delete.md`
- **Gist:** Retiming-key delete operator whose installed description reads as deleting the selected sequencer strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — retiming keys are mapped at L06-0076.
- **Check:** —

### L06-0456 · S06, S07, S10b
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_segment_speed_set.md`
- **Gist:** Sets the playback speed, in percent, of one retimed segment, optionally keeping the existing retiming.
- **Verdict:** REFERENCE
- **Applies to:** §8.2 (no other time warp); S06 authored slow motion; C7; QA-ANI-04
- **How:** 323 has no speed segments except the catch-ups (≤ 109 %); 319's 136 % and 120 % catch-ups are what rushed every follow-through. S06's 10 % world is authored per track (train speed table, Slash1 speed keys, particle TimeScale 0.1, Spider-Man's slow keys) while the camera keeps full speed — it is not a segment speed.
- **Check:** QA-ANI-04

### L06-0457 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_show.md`
- **Gist:** Shows retiming keys on the selected strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same overlay as L06-0273.
- **Check:** —

### L06-0458 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_transition_add.md`
- **Gist:** Adds a smooth transition of a set duration between two retimed segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the catch-up mapping is at L06-0452.
- **Check:** —

### L06-0459 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\text_edit_cut.md`
- **Gist:** Cuts text from a sequencer text strip to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same text-cut operation as L06-0417.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\sound

### L06-0460 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sound\bake_animation.md`
- **Gist:** Refreshes the cache of animated audio settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender audio cache; 323 audio cues are crossing-based (CinemaAudio264).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\text

### L06-0461 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\text\cut.md`
- **Gist:** Cuts the selected text in the text editor to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same text-cut operation as L06-0417.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\view3d

### L06-0462 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_background_image_add.md`
- **Gist:** Adds a background image to the active camera from a file.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — reference overlays are mapped at L06-0051.
- **Check:** —

### L06-0463 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_background_image_remove.md`
- **Gist:** Removes a background image from the camera by index.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — reference overlays are mapped at L06-0051.
- **Check:** —

### L06-0464 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_to_view.md`
- **Gist:** Moves the camera to match the current viewport view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport camera placement.
- **Check:** —

### L06-0465 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_to_view_selected.md`
- **Gist:** Moves the camera so the selected objects are framed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — camera fitting is mapped at L06-0210.
- **Check:** —

### L06-0466 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\object_as_camera.md`
- **Gist:** Makes the active object the camera for the view or the scene.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — scene camera assignment.
- **Check:** —

### L06-0467 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\view_camera.md`
- **Gist:** Toggles looking through the camera in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — viewport navigation.
- **Check:** —

### L06-0468 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\view_center_camera.md`
- **Gist:** Centres and fits the camera frame in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same viewport camera group as L06-0467.
- **Check:** —

### L06-0469 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\zoom_camera_1_to_1.md`
- **Gist:** Zooms the camera view so it matches the render size pixel for pixel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same viewport camera group as L06-0467.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\wm

### L06-0470 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_menu.md`
- **Gist:** Pop-up search over all menus in the current context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

### L06-0471 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_operator.md`
- **Gist:** Pop-up search over all operators available in the current context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

### L06-0472 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_single_menu.md`
- **Gist:** Pop-up search inside one chosen menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L06-0351.
- **Check:** —

## Totals (batch B06)

| Verdict | Count |
|---|---|
| APPLIED | 0 |
| CONSTRAINT | 0 |
| REFERENCE | 43 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 429 (NA-BLENDER 150, NA-DUPLICATE 270, NA-RECORD 9) |
| **Total** | **472** = the 472 paths in `batch_06.txt` (checked: ids L06-0001…L06-0472 in batch order, every Path identical to its batch line) |

By collection: Blender Production Reference 39 entries (11 REFERENCE), Blender Python API Reference 43 (12), Blender Members 299 (15), Blender Operators 91 (5). Most NA-DUPLICATE entries are grouped members of one type (26 `animation_data` pointers, 18 strip trim offsets, 32 theme colours, the motion-path, VR, line-art, tracking and keying-operator families); each cites the full entry that carries the content.

REFERENCE entries by the composer concept they inform:

| Concept | Entries | Chapters |
|---|---|---|
| Rotation representation and interpolation | L06-0035, L06-0062, L06-0074, L06-0386, L06-0131, L06-0057, L06-0147 | C2, C7 |
| Layers, clips, pose library, clip markers | L06-0004, L06-0043, L06-0044, L06-0073, L06-0085, L06-0201, L06-0202, L06-0203 | C2, C3, C7 |
| Constraints and coordinate spaces | L06-0013, L06-0015, L06-0075, L06-0096, L06-0099 | C3, C7 |
| Time: clock, τ map, holds, pre-simulation, train path | L06-0002, L06-0076, L06-0451, L06-0452, L06-0456, L06-0444, L06-0017 | C7 |
| Camera, lens, framing, cuts | L06-0014, L06-0024, L06-0050, L06-0053, L06-0093, L06-0209, L06-0210, L06-0345 | C1, C8 |
| Effects and drivers | L06-0027, L06-0045, L06-0293 | C4 |
| Review and evidence | L06-0006, L06-0033, L06-0051, L06-0160, L06-0258 | C8 |

## Proposals raised (for the chapter adoptions)

- **C1:** QA-CAM-05 also inside the 4:3 centre-cut, S16's fill walls checked at 21:9 (L06-0024); off-centre framing by aim offsets, no lens shift (L06-0050); a mirrored review pass for balance only (L06-0014); clearance moves solved by fitting the subject's points into the action-safe frame and logged (L06-0210).
- **C2:** layer weights stay within 0–1 (L06-0004); per-joint limits written as validator data (L06-0074); key / breakdown / extreme vocabulary in the pose and phase tables (L06-0147); clip `from` solved from each clip's contact frame, from = contact − (event − t0)·speed (L06-0043); webs always leave the spec's wrist whatever the clip's mirroring (L06-0085).
- **C4:** smear Trails 0.03–0.07 s, time-based (L06-0027); S04 lens and wind streaks driven by speed from analytic positions over a fixed Δτ (L06-0045); S06 FocusDistance written every frame from the camera–head distance (L06-0053).
- **C7:** ease definitions (`in`/`out` cubic, `smooth` smootherstep, `hold` constant, no overshoot eases) and clamped Catmull–Rom tangents at extrema (L06-0062); additive rotation layers multiply quaternions, ended clips hold their last frame through blendOut (L06-0044); quaternion hemisphere check before every slerp/squad (L06-0386); validator rules — strictly increasing key times (L06-0057), cuts on exact 60 fps frames (L06-0345); one shared space-conversion function for all constraint solvers (L06-0099); look Neck-only while a strike or hand constraint is active (L06-0075, Q2); flat-topped catch-up profile (L06-0452, Q1); loop-seam test at `new()` (L06-0203); keyed weights start and end at their ramp values (L06-0201); pendulum invariants asserted during pre-simulation (L06-0444); train stop and Z_END clamp asserts (L06-0017); no importer that turns dense rows into keys (L06-0131).
- **C8:** arc and spacing probe (L06-0006); screen-space direction check per shot (L06-0093); projection from the shot's FOV and a declared aspect (L06-0209); rest and sign test before choreography (L06-0096); onion-skin stills of the key actions (L06-0160); flipped filmstrip review (L06-0033); 50 % reference overlays for frame receipts (L06-0051); evidence stills stamped with shot, t, τ and FOV (L06-0258); zebra clipping test at the flashes (L06-0293); DOF-distance probe for S06 (L06-0053).

## Open questions for the lead

**Q1 — τ catch-up shape (brief §8.2, locked; raised by L06-0452).** §8.2 caps the catch-up at 1.09× over 0.5 s after the 2-frame holds and 0.6 s after the 3-frame hold at 17.00. The lag to recover is 0.033 s or 0.050 s, so the mean rate must be 1.067× or 1.083×. A smooth bell-shaped rate curve peaks at 1.5× its mean excess — 1.10× and 1.125× — over the cap; only a flat-topped profile fits (ramps ≤ 0.13 s after the 2-frame holds, ≤ 0.044 s ≈ 2.7 frames after 17.00). *Default answer (no locked value changes):* keep 0.5 s / 0.6 s and ≤ 1.09×; C7 specifies a trapezoid rate with cosine-eased ramps of 0.12 s (plateau ≈ 1.088×) after the 2-frame holds and 0.04 s (plateau ≈ 1.089×) after 17.00. A smooth bell would need windows of ≥ 0.56 s and ≥ 0.84 s, which only the lead can grant.

**Q2 — look after strike (brief §9.3 constraint order, locked format; raised by L06-0075).** Constraints run plant → hand → strike → look, and look may add up to 30 % Root yaw. Root yaw added after the strike solve moves the striking limb's witness (C-10…C-14, C-25) and the hanging hand (C-16) off their solved points. *Default answer (no format change):* C7's look solver uses the Neck only (Root share 0) whenever a strike or hand constraint has weight > 0; QA-ANI-10 guards it.
