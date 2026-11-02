---
title: "Translating Moon tutorials into Eclipse"
tags: [research, animation, roblox, eclipse, moon-animator, workflow, track-h, claude-campaign]
date: 2026-10-25
---

# Translating Moon tutorials into Eclipse

**Purpose:** most community technique is taught in Moon Animator or the native editor. This table translates each common tutorial step into its Eclipse equivalent and flags steps that don't transfer.

## Translation table

| Tutorial step (Moon / native) | Eclipse equivalent (from official chapters/store) | Transfers? |
|---|---|---|
| Insert key (+ / Numpad +) | Insert keyframe (V) | Yes |
| Edit key easing (7) | Keyframe settings (double-click), keyframe graphs | Yes, then verify direction at runtime |
| Mirror (Ctrl+R) | Not named in the chapter list | Verify; may need manual mirroring |
| Time Stretch / Stretch (3) | Scale keyframes (J) | Yes |
| Split (M) | Split keyframes (M) | Yes |
| Looper | Loop/unloop (cycle repetition not named) | Partly |
| Wiggler | Not named; use graph editor or layers | Partly |
| Easy Weld (props) | Dynamic parenter, edit pivot, add object | Yes, different method |
| CFrame track for films | Unparented keyframe (P); physics | Different; check export |
| Camera track + export frames | Add camera, camera target, attach camera to part, Module Exporter | Likely; inspect output format |
| AttachToPart (first person) | Attach camera to part | Yes |
| Subtitles (constant keys) | Effects → Subtitles; event type Subtitles | Yes |
| Keyframe markers | Animation events (Event, VFX, Sound, Begin, Subtitles) | Verify marker names at runtime |
| "No IK, animate legs by hand" | IK keyframe toggle | Better in Eclipse, but R6 legs are still one rigid part |
| Moon2Cutscene runtime | Module Exporter output | Different runtime; test |
| Onion skin (CDP add-on/Moon 2 issue threads) | Onion skin (B), motion paths | Native in Eclipse |
| Native editor "Add Keyframe Here" | V at scrubber | Eclipse keys at the scrubber (verify) |

## Things that never transfer

- **FPS assumptions.** Native editor defaults to 30 fps; Moon camera exports at 60. State Eclipse's rate in every brief.
- **Easing labels.** "Cubic InOut" in a 2021 Moon tutorial may correspond to legacy Cubic data; re-derive the intended spacing ([02](02%20Cubic%20versus%20CubicV2%20and%20the%20editor-runtime%20flip.md)).
- **Tutorial poses.** Copying a tutorial's punch pose is not reference use. Follow the mandatory reference-first workflow with real footage.

## Application to Smash Universe

When the owner sends a community tutorial or a helper cites one, Claude should: (1) extract the technique, not the tool steps; (2) translate with this table; (3) mark untransferable steps; (4) run the matching witness before claiming the result.

## Failure checklist

- [ ] Tool steps copied verbatim into an Eclipse brief.
- [ ] Untransferable step silently skipped.
- [ ] Translated result not checked at runtime.

## Sources and what was read

- Built from [Moon map](46%20Moon%20Animator%202%20feature%20and%20hotkey%20map.md) and [Eclipse map](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md) sources (DevForum 476330, 1181691, 2948591, 4541141; YouTube kBKwmw2hcSk, q8tGNMo_jHg, Ltd-lpGAB78 descriptions; store listings).

## Evidence limits

Every "Eclipse equivalent" is inferred from chapter titles and store text; none was operated.

## Next exercise

Take the 2022 combo tutorial's chapter list (dyNbP_kV4qs) and write the Eclipse step list for its hook and uppercut sections, then check it in an authorized Eclipse session.

Related: [Track H index](INDEX.md) · [Moon map](46%20Moon%20Animator%202%20feature%20and%20hotkey%20map.md) · [Eclipse map](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md) · [Practice ladder and production prompt](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Practice%20ladder%20and%20production%20prompt.md)
