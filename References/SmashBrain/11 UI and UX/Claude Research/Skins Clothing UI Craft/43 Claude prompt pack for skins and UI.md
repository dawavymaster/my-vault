---
title: Claude prompt pack for designing skins and UI
tags: [prompts, skins, ui, claude, workflow]
date: 2026-10-25
---
# Claude prompt pack for skins and UI

## Purpose
Copy-ready prompts for Claude (coordinator or helper agents) so every skin and UI task starts from the owner's rules, the references and this track's methods, and ends with real evidence. Each prompt is self-contained for a helper that has none of this conversation.

## Mechanism
The owner's rejections came from skipped steps: no reference reading for value structure, default construction (shells), default UI styling (AI look), and self-approval. The prompts force the order: rules > references opened > brief > flats > render > Studio captures > checklist > honest report.

## P1. Skin designer (Figma clothing + small pieces)
```
You are designing the <SKIN> skin for <HERO> in Smash Universe (Roblox, blocky R6).
Read first: SmashBrain/99 Vault Administration/Rules/Owner preferences.md (2026-10-24 and 2026-10-25 lines),
SmashBrain/14 Studio Production/Workflows/Reference-first creation and visual acceptance.md,
SmashBrain/11 UI and UX/Claude Research/Skins Clothing UI Craft/
  01, 02, 05, 09, 10, 18, 19 and 23.
Open and look at: <reference image paths> and the lantern-style capture
Blender/Skins327/_studio_review_20261025/lantern_style_reference_previews.jpg.
Rules: keep the hero's own cowl/hair/jaw/cape and the slim R6 body; print a bold comic
suit on a 585x559 classic Shirt/Pants designed in Figma; add only small pieces (belt,
ring, emblem plate, boots/gauntlet trims, true props). NO limb or torso shells. NO letters,
numbers, logos or links in any texture. Hair = real catalog hair, never modelled.
Steps: 1) fill the skin brief template; 2) flats only, run 64 px + greyscale test;
3) apply the shading recipe layer stack; 4) list 3D pieces with sizes; 5) export PNGs.
Report: brief, Figma URL, exported file paths, which reference parts you matched and
which you could not, open defects. Do not claim it looks good; show the tests.
```

## P2. Skin reviewer (independent)
```
Review the <SKIN> candidate. Do not read the designer's opinion first. Open: the owner
references <paths>, the candidate captures <paths> (front, side, back, shop camera,
lobby, 64 px), and E Skins Clothing UI Craft/17 and 44. Answer each test yes/no with
the image path that proves it. Name the single biggest problem and the fix.
Reject if any shell, text, wrong hair source, value collapse (greyscale one mass),
or silhouette loss.
```

## P3. Catalog hair scout
```
Find 5 real Roblox catalog hairs (UGC allowed) for <HERO/SKIN>. Target from reference
<path>: colour, length, parting, signature lock. Use E Skins Clothing UI Craft/24.
For each: asset id, name, creator, thumbnail observation, R6 blocky-head fit result
(if Studio access is authorised), baked colour, issues. Mark everything UNVERIFIED
until the owner sees captures. Never model or edit hair.
```

## P4. UI screen designer (Figma, Inked Steel)
```
Design the <SCREEN> in Figma for Smash Universe. Read: SmashBrain/11 UI and UX/SMASH UI/INDEX.md,
11 UI and UX/SMASH UI/UI direction - Inked Steel.md, Owner preferences 2026-10-25 UI line, and
E Skins Clothing UI Craft/29, 30, 31, 32, 33, 39. Open the owner references in
SmashBrain/11 UI and UX/SMASH UI/refs/ (shop crates, daily rewards, level and cash bars) and the
current capture of this screen.
Visual language: gunmetal plates, bevelled gold, 3 px ink outlines, soft
bottom-right ink shadow, 26 px cut corners, slanted bars, hex medallions, Oswald Bold
caps with black stroke, Bangers only for callouts, halftone only in shadow zones.
BANNED: rounded rectangles with thin coloured/glowing outline strokes, corner glints,
purple/cyan glow gradients, identical card grids, everything centred, bounce easing.
Make one focal element; design 1920x1080 and 844x390 frames; components with variants.
Report: Figma URL, a filled anti-AI checklist with pass/fail per line, and open issues.
```

## P5. UI implementer (Roblox build from Figma)
```
Build <SCREEN> in Roblox to match Figma frame <URL/node>. Use 9-slice ImageLabels
(ScaleType Slice, SliceCenter in source pixels), live TextLabels with UIStroke,
UIAspectRatioConstraint + UISizeConstraint, ScreenInsets CoreUISafeInsets for
interactive GUIs. Follow E Skins Clothing UI Craft/40, 41, 42, 38. Record new image ids
in UI_IDS (LoadingScreen182). Only edit what the task authorises. Capture Studio at
both sizes next to the Figma frames; list every visible difference.
```

## P6. Self-critique before handoff (append to any prompt)
```
Before reporting: compare candidate vs reference side by side; run the relevant
checklist line by line; state what you actually inspected (paths, views); list
remaining defects and unverified items. No score, no "perfect", no "matches exactly"
unless a side-by-side image shows it.
```

## Application to SMASH
Use P1+P2 for the five batch-2 skins, P3 for every haired hero, P4+P5 for the four owner-named UI offenders first.

## Failure checklist
- [ ] Prompt sent without reference paths.
- [ ] Helper given the coordinator's conclusion (anchors the reviewer).
- [ ] Prompt omits the no-shell or no-text rule.
- [ ] Report accepted without capture paths.

## Sources
- Owner preferences 2026-10-24/25; CLAUDE.md visual acceptance rules; this track's notes.
- Impeccable/Noqta anti-pattern sources (via note 29).

## Evidence limits
Prompts are untested in production; refine after the first owner review.

## Next exercise
Run P1 then P2 on Green Lantern Batman and record what the reviewer caught.

Related: [INDEX](INDEX.md) · [Skin design brief template](02%20Skin%20design%20brief%20template.md) · [UI anti-AI-look checklist](29%20UI%20anti-AI-look%20checklist.md) · [Skin and UI review rubric](44%20Skin%20and%20UI%20review%20rubric.md)
