---
title: "Session failure case studies (2026-10-24/25)"
tags: [research, claude-campaign, track-f, postmortem, visual-qa, lessons]
date: 2026-10-25
---
# Session failure case studies (2026-10-24/25)

Related: [Track F index](INDEX.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Reference study protocol](31%20Reference%20study%20protocol.md) · [Import and orientation sanity checks](32%20Import%20and%20orientation%20sanity%20checks.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Timeline](../../../99%20Vault%20Administration/History/Timeline.md)

## Purpose

Four pieces of visual work were shipped to the owner and rejected in one session. Each one is analysed here as a blameless postmortem so the rest of Track F can be built from real failures, not from generic advice. Every checklist in this folder traces back to one of these four cases.

## Case 1: bulky skin shells and basic hair

**What shipped.** The 327 skins (Green Lantern Batman, OG Captain America and others) were built as 3D armour shells wrapped around the limbs and torso, with an odd cyan collar and a blank shield face. Hair was a free classic catalog hair.

**Owner verdict.** "Did you even try?" The shells were called "dogshit". The lantern skins built by an earlier session were "all perfect". The hair was "basic stupid ugly".

**Root causes.**
- No in-house reference was studied first. The project already had a proven skin method (YellowBatman099, WhiteLanternSuperman, LanternCorpsSuit115), but nobody opened those skins before building the new ones. The best reference was the game itself.
- The task was read as "model the suit" when the real target was "look like the comic suit on a blocky R6 body". Bulk was added in place of graphic design.
- The hair rule ("use a real catalog hair") was followed literally, and the quality bar implied by it was missed. Satisfying a rule's letter was treated as meeting the owner's taste.
- The candidate was judged alone, never beside the approved lantern skins at the same camera.

**Fix that worked.** The skins were rebuilt lantern-style and checked in Play beside Yellow Lantern Batman (`Blender/GreenBatman327/play_check_vs_yellow.jpg`). That side-by-side image is the kind of evidence that should have existed before the first delivery.

## Case 2: a misread reference video

**What shipped.** Spider-Man's X "Haymaker Charge" was animated as a low skimming lunge.

**Owner verdict.** The move "does NOTHING that the actual video showed". The clip shows him jumping high and spinning into a super haymaker.

**Root causes** (from the [corrected reference note](../../../91%20Shared%20References/Reference%20Collections/Spider-Man%20X%20punch%20reference%20%28Inferno%20Charge%29.md)).
- The 5120x1440 ultrawide capture was viewed as tight crops on the character, as contact sheets at 2-frame steps. A tight crop removes the ground and the shadow. The shadow sitting two body heights below him was the cue that proved the jump.
- The clip was never watched in real-time playback, so the yaw of the full air spin read as a "torso twist" in single frames.
- The beat sheet was written from the stills and never read back against the owner's own words ("looks EXACTLY like" the clip). Nobody asked "where is the jump?"
- A later coordinator compared the clips to the reference, but against the wrong beat sheet. Review cannot catch an error baked into the spec it checks against.

**Fix that worked.** A re-study with a wide crop (the w_air and w_lunge sheets) found the jump, the spin and the slam. Lesson: always do one wide pass that includes the floor and shadow before zooming in.

## Case 3: AI-look UI

**What shipped.** UI with rounded rectangles, thin coloured outline strokes and corner glints (the VIP ACTIVE pill, the [VIP] tag, the Weekly Mega Pack card, the ALL HEROES and CUTSCENE buttons).

**Owner verdict.** It is the look that AI-made UI is known for.

**Root causes.** Anthropic calls this *distributional convergence*: with no strong direction, a model samples the most common design choices in its training data ([frontend design blog](https://www.claude.com/blog/improving-frontend-design-through-skills)). "Rounded card, thin accent stroke, glow" is that centre for game UI. Theme089/Inked Steel existed, but it was not turned into banned patterns and explicit values, so defaults leaked through.

**Fix that worked.** UI327 "Inked Plate": square plates, an uneven heavy ink edge, a cut corner, a solid tab or band in place of the outline, halftone and a soft shadow. Gaps remain: hero cards, the rarity strip, the window frame and large glowing buttons were not converted.

## Case 4: a mirrored import found only after a complaint

**What shipped.** Skins327 template pieces were imported from FBX without the 180° per-mesh yaw. The OG Cap shield's stripe face pointed inward, so the visible face looked blank.

**Owner verdict.** It was found only because the owner complained about the shield.

**Root causes.**
- The rule was already in the vault. [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md) has recorded since 2026-10-11 that the importer turns each mesh 180° in yaw and that symmetric pieces hide the error. The knowledge existed and was not retrieved for this task.
- No asymmetric witness check: nobody looked at a part whose front and back differ (the shield face, an emblem, a buckle) from the front after import.
- The fix (YAW=180 in the installers) was then also shipped before a visual check, because the viewport was not rendering. It was recorded honestly as unverified, which was correct.

## Cross-case pattern

| Failure mode | Case | Countermeasure note |
| --- | --- | --- |
| Best reference not opened | 1, 4 | [Reference boards and packets](18%20Reference%20boards%20and%20packets.md) |
| Rule letter met, intent missed | 1, 3 | [Art direction prompt patterns](09%20Art%20direction%20prompt%20patterns.md) |
| Tight crop, stills only, no playback | 2 | [Reference study protocol](31%20Reference%20study%20protocol.md) |
| Spec never read back to the owner's words | 2 | [Feature kickoff document](19%20Feature%20kickoff%20document.md) |
| No side-by-side with an approved example | 1, 3 | [Side-by-side comparison method](25%20Side-by-side%20comparison%20method.md) |
| Known gotcha not retrieved | 4 | [Import and orientation sanity checks](32%20Import%20and%20orientation%20sanity%20checks.md) |
| Generic defaults | 3 | [Distributional convergence and the AI look](07%20Distributional%20convergence%20and%20the%20AI%20look.md) |

## Failure checklist

- [ ] Did I open the closest approved in-game example before building?
- [ ] Did I do a wide pass on the reference, including floor and shadow, and watch it at normal speed?
- [ ] Did I write the owner's exact words next to my beat sheet and check every noun and verb in them is covered?
- [ ] Did I compare the candidate beside the reference and an approved example at the same camera?
- [ ] Did I search the vault for known gotchas for this pipeline step (import, export, rig)?

## Sources

- [vault] `99 Vault Administration/History/Timeline.md` lines for 2026-10-24 and 2026-10-25 (Spider325X, Skins327, UI327, GL mask, yaw fix). Read in full for those dates.
- [vault] `99 Vault Administration/Rules/Owner preferences.md`, section "2026-10-25 owner feedback". Read in full.
- [vault] Spider-Man X punch reference note, including its correction block. Read in full.
- [official] Anthropic, "Improving frontend design through skills", https://www.claude.com/blog/improving-frontend-design-through-skills. Read via a fetched summary.

## Evidence limits

This analysis reads the vault's written record. The rejected candidates themselves were not re-inspected for this note, and the owner was not asked to confirm the root causes. The causes are inferred from the timeline and the corrections.

## Next exercise

Before the next skin, UI or animation task, fill the failure checklist above in the task note and attach the side-by-side image. Compare the owner's first reaction with this session's to see whether the countermeasures worked.
