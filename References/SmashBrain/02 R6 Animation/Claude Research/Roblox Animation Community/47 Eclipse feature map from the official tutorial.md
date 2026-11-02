---
title: "Eclipse feature map from the official tutorial"
tags: [research, animation, roblox, eclipse, tools, track-h, claude-campaign]
date: 2026-10-25
---

# Eclipse feature map from the official tutorial

**Purpose:** give Claude a feature and hotkey map of Eclipse Animator, the owner's animation tool, taken from the official tutorial's chapter list and the current store description. It complements the vault's [Plugin Training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md) notes, which studied sampled tutorial frames.

## Identity (as seen 2026-10-25)

- Store asset 86116556258301, creator riftkuro; description ends "v1.098"; updated 2026-10-24.
- Official tutorial "Eclipse | Official Tutorial" by just7 (13:11, 417k views) lists owners Seven (sevenqor) and Riftkuro (owner and developer), the Blender companion repo riftkuro/eclipse-blender, and a video repo riftkuro/eclipse-video.
- A DevForum post (4934601, 2026-10-14) announced a free pre-order window before it became paid. A reply joked it would turn into malware, then admitted making it up. Treat plugin trust per [C26](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md).

## Controls from the tutorial chapters

| Area | Feature (hotkey) |
|---|---|
| Keys | Insert keyframe (V), delete (X), scale keyframes (J), split (M), keyframe settings (double-click), reset key CFrame (U / P), keyframe graphs |
| Key types | Inherited rotation (IR), unparented keyframe (P), inverse-kinematics keyframe (FK/IK toggle) |
| Axis and transform | Switch axis (T), scale axis (Shift+T), global/local (Y), Blender-style grab (G) and rotate (R), trackball rotation, uniform scale (J) |
| General | Add object, loop/unloop, **live recording**, dock, save project, export animation, close |
| Camera | Add camera, camera view (Ctrl+B), camera grid (L), camera preview, camera FOV (R), move camera, camera target, attach camera to part |
| Utilities | Master control, motion paths, onion skin (B), dynamic parenter, animation layers, edit pivot, live sessions, library, annotate tool, folders |
| Effects | Subtitles, vignette, letterboxing, camera shake, screen cover |
| Animation events | Add event: Event, VFX, Subtitles, Begin, Sound |
| Reference | Image previewer, video previewer (store: syncs with the timeline) |
| Advanced | Blender → Roblox rig import (Blender add-on, export/import armature), bone dynamics, ragdolls, physics |

Store-listed extras: graph editor, grease pencil, pose/animation/face library, Blender camera navigation, **Module Exporter** (convert animations and cutscenes to scriptable files), Blender ↔ Eclipse animation export, GIF backgrounds.

Note the overloaded keys in the chapter list (J for scaling keys and uniform scale; R for rotate and camera FOV); they are probably context-dependent. Verify in the plugin.

## Application to Smash Universe

- Twitch diagnosis tools exist natively: motion paths, onion skin, graph editor. Use them before adding keys ([A29](../R6%20Combat%20Animation/29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md)).
- Video previewer: load the owner's reference clip (e.g. the Spider-Man X Haymaker reference) beside the timeline and record exact reference times, as the mandatory reference workflow requires.
- Event types VFX/Sound/Begin: whether they become KeyframeMarkers that SMASH code (and Forge) can read is unverified ([markers](16%20Markers%20parameters%20and%20the%20Moon%20cosmetic-name%20trap.md)).
- Physics, ragdoll and bone dynamics output: treat as authoring aids; the result must still be an R6 Motor6D animation.

## Failure checklist

- [ ] Hotkeys assumed from Moon or Blender.
- [ ] Event types assumed to integrate with Forge without a witness.
- [ ] Module Exporter output used without inspecting its format.
- [ ] Claim of Eclipse proficiency from this map (it lists features; nothing was operated).

## Sources and what was read

- YouTube description and full chapter list: "Eclipse | Official Tutorial", https://www.youtube.com/watch?v=kBKwmw2hcSk. Read; video not watched.
- Roblox economy listing for asset 86116556258301 (store description). Read.
- DevForum (lead): https://devforum.roblox.com/t/4934601. Read.
- YouTube description: "Eclipse animator: An upcoming animation plugin", https://www.youtube.com/watch?v=NJWmvn0dspo (links an official Google document, which needed sign-in and was not read).

## Evidence limits

Chapter titles are not instructions. The official Google document and the Discord were not accessible.

## Next exercise

Open Eclipse (owner-authorized session only) and confirm ten of the hotkeys above; record version and any differences.

Related: [Track H index](INDEX.md) · [Moon map](46%20Moon%20Animator%202%20feature%20and%20hotkey%20map.md) · [Translating Moon tutorials](48%20Translating%20Moon%20tutorials%20into%20Eclipse.md) · [Eclipse R6 workflow](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20R6%20animation%20workflow.md) · [Plugin identity](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Plugin%20identity%20and%20version%20evidence.md)
