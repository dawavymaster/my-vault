---
title: "Claude cinematography prompt pack"
tags: [research, prompt-pack, cinematography, trailer, claude, deliverable, claude-campaign, track-j]
date: 2026-10-25
---

# Claude cinematography prompt pack

**Purpose:** copy-paste prompts that make Claude (or a cinematography helper agent) use this track's knowledge when planning cutscene cameras, reviewing them, scripting camera playback, planning trailers or staging thumbnails. Each prompt names the notes to read, the output format and the evidence rules.

> Use rule: these prompts plan and review. They **do not authorise** live Studio edits, Blender changes or publishing. The owner's explicit request decides the mode (SCRIPT ONLY / PREVIS / IMPLEMENT), as in the Cinematic master prompt.

---

## P-A. Cutscene camera plan (script only)
```
Read, in order: SmashBrain/99 Vault Administration/Rules/Owner preferences.md; Workflows/Reference-first creation and
visual acceptance.md; 01 Cutscenes/Claude Research/Cinematography Trailers/
22 (super anatomy), 45 (fight beats), 60 (pattern library), 43 (shot list format), and the hero
note for <HERO>. Open at least two measured references from J/Media that match the hero type
(grounded melee → Tekken Rage Art sheet; caster/portal → Doctor Fate sheet; speedster → Flash sheet)
and state what you observed in them.

Write a 40.0 s shot list for <HERO> G "<MOVE>" in the note-43 format:
- header with OBJECTIVE, axis, sets, contact ledger, DAMAGE time, budgets;
- one row per shot with size/angle/FOV, one primary move, L/R, action, contact, non-mesh VFX,
  SFX, transition and cut reason (Murch criterion);
- pattern IDs from note 60 in the Move/Out column;
- footer with cheat ledger, return composition (note 30) and handback state (note 55).
Rules: P01, P06, P08, P29, P32 mandatory; flashes ≤3 and element-tinted; slow-mo ≤2 and never on
the finisher contact; one graphic hold; no shot under 0.25 s unless an impact frame; every contact
shown with both bodies; first and last 2 s in the real arena; durations must sum to exactly 40.0.
Finish by running a text timing pass (note 44 step 1) and listing any over-dense shot.
Label the result "proposal — unbuilt, untested".
```

## P-B. Camera review of an existing cutscene capture
```
You are reviewing a SMASH ultimate capture at <PATH>. Do not claim to have watched motion
continuously. Method (note 14): run scene detection (threshold 0.3), build a contact sheet, then
sample frames at 6–10 fps around every detected cut and contact; inspect them.
Answer note 46's 12 questions in order and stop at the first failure with a concrete fix.
Report: shot count, ASL, shortest non-impact shot, axis flips (with timestamps), flash count,
slow-mo count, entry/exit compliance, VFX-covering-body moments, and a ranked fix list.
State plainly what was inspected (stills/frames) and that fluidity needs human playback review.
```

## P-C. Camera playback scripting plan (read-only first)
```
Read J notes 47, 49, 53, 54, 55, 56, 59. Then READ (do not edit) the current cinematic camera
code: StarterPlayerScripts.UltimateClient101, ReplicatedStorage.SpiderCombat CineRig122 and the
hero director, and StarterPlayerScripts.CityShoulderCamera. Produce an audit table:
writer, priority, clock source, Focus updates, FOV restore, movement restore method,
interruption paths covered, cleanup bag present, handback blend present.
Then propose the smallest change set that closes the gaps, with code sketches and a test plan
(each exit event in note 56). Do not implement unless the owner explicitly asks.
```

## P-D. Trailer plan
```
Read J notes 31–40 and the Directed Production trailer note 06. Fill the creative brief (note 32)
from the current game (Release192 public content only). Then fill the 60 s table (note 40 A),
the 30 s Roblox video-thumbnail cut (40 B) and the vertical cut (40 C) with real capture needs.
Run the Roblox video policy checklist (note 35): no voice-over/narration/lyrics (mute voice lines),
gameplay-descriptive text only, no hype/price claims, real visuals only. Run note 39's checklist.
Output a capture shot log (note 34). No upload/publishing.
```

## P-E. Thumbnail and icon staging
```
Read J notes 36 and 41 and 91 Shared References/Reference Collections/Thumbnail and icon references.md, and OPEN at least three
of the owner's reference images; describe composition, diagonal, effects placement and face
readability for each. Propose 4 personalization variants (one idea each) with Studio staging
specs (FOV, camera height, hero placement thirds, rim light colours, non-mesh effect placement,
bottom 15% clear). Remember: final icon art follows the accepted hand-drawn direction; raw
renders were rejected for the icon. Check text for moderation risk.
```

## P-F. Helper-agent brief (cinematography specialist)
```
Role: SMASH cinematography specialist. Scope: shot purpose, framing, camera motion, cut timing,
handback composition. Not in scope: animation keys, VFX authoring, gameplay changes.
Required reading: J/60, J/22, J/43, J/30, J/55 + owner preferences.
Evidence you must return: the shot list (or review table), the reference sheets you opened with
what you saw, and an explicit list of what you did NOT verify. Never call stills proof of fluid
motion. Never edit Studio or publish.
```

## Self-check before handing in any camera work
- [ ] Durations sum exactly, contacts are ledgered, and the damage time is stated.
- [ ] Mandatory patterns are present, and budgets are respected.
- [ ] Owner rules are restated (G-only knockdown, non-mesh VFX, element colours, no blinding white, letterbox, white subtitles).
- [ ] References were opened and described, with the inspection scope stated.
- [ ] The mode (script, previs or implement) matches the owner's request.

## Sources
This track's notes. The vault's [Cinematic master prompt](../../Production%20Guides/Cinematic%20master%20prompt.md) and the Directed Production [director prompt](../../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/10%20Director%20and%20animator%20production%20prompt.md) for mode and evidence conventions.

## Evidence limits
The prompts haven't been trialled yet. Their effectiveness needs a test run.

## Next exercise
Run P-A for one hero in a fresh session and score the output with the review rubric (note 65).

Related: [Cutscene camera review rubric](65%20Cutscene%20camera%20review%20rubric.md) · [Shot pattern library](60%20Shot%20pattern%20library%20quick%20reference.md) · [Track B prompt pack](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/38%20Claude%20animation%20acting%20and%20cutscene%20prompt%20pack.md) · [Track F master prompt pack](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/34%20Master%20prompt%20pack.md) · [INDEX](INDEX.md)
