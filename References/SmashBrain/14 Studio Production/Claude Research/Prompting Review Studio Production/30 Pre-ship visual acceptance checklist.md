---
title: "Pre-ship visual acceptance checklist"
tags: [research, claude-campaign, track-f, checklist, visual-qa, acceptance]
date: 2026-10-25
---
# Pre-ship visual acceptance checklist

Related: [Track F index](INDEX.md) · [Session failure case studies](00%20Session%20failure%20case%20studies%202026-10-25.md) · [Checklist design](28%20Checklist%20design.md) · [Side-by-side comparison method](25%20Side-by-side%20comparison%20method.md) · [Reference-first creation and visual acceptance](../../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Purpose

A short DO-CONFIRM checklist to run before any skin, model, UI, animation, VFX or map result goes to the owner. It was built from the four rejections on 2026-10-24/25. It does not replace the [reference-first workflow](../../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md). It is the final pause point that catches what that workflow lets slip.

## Mechanism

Checklists work best when they are short, list only the "killer items" (steps that are dangerous to skip and still get skipped), and run at a fixed pause point ([Checklist design](28%20Checklist%20design.md)). DO-CONFIRM means the work is done from skill and memory, then the list is read to confirm nothing was missed. Each item below names the past failure it would have caught, so the reason stays attached to the rule.

## The checklist (run at the pause point "before I tell the owner it is ready")

### A. Intent (every visual task)
1. **Owner's words beside the result.** I pasted the owner's exact request into my handoff, and every noun and verb in it maps to something visible in the candidate. *(Case 2: "jumping high spinning" was in the clip, not in the build.)*
2. **Closest approved example opened.** I opened the most similar thing the owner has already approved (in-game, not only in notes) and matched its method. *(Case 1: the lantern skins.)*
3. **Rule intent, not only its letter.** For each rule I applied, I asked what quality bar the owner wants from it. *(Case 1: "catalog hair" means the best-matching high-quality catalog hair, not any catalog hair.)*

### B. Evidence (every visual task)
4. **Side-by-side image exists.** Candidate beside reference beside approved example, same camera, same scale, same lighting. Saved to disk with its path in the handoff. *(Cases 1 and 3.)*
5. **The real destination was inspected.** The capture comes from Studio Play or the real dressing or UI path, not only Blender or Figma. *(Case 4: Blender looked right and Studio was mirrored.)*
6. **Asymmetric witness checked.** For any import, I looked from the front at a piece whose front and back differ (shield face, emblem, buckle, text-free decal). *(Case 4.)*
7. **Multiple views.** Front, three-quarter both sides, side, and the target gameplay camera distance. A single hero shot hides problems.

### C. Discipline-specific killer items
8. **Skins and models:** slim blocky R6 body kept, no bulky limb or torso shells, hero's base head pieces kept, bold flat comic suit as clothing or decal, only thin panels, belts, boots, gauntlets and true signature props. No textures with links, hashtags or banned words (moderation).
9. **Hair:** a real catalog or UGC hair, the best match to the reference silhouette, compared with the owner's good example image. Never modelled.
10. **UI:** none of the banned AI-look patterns (rounded rect with a thin coloured stroke, corner glints, generic glow pills). Theme089/Inked Steel kept. Checked in real states (hover, pressed, disabled, empty, long text) and at phone and desktop sizes.
11. **Animation:** watched at normal speed in the saved or exported clip, not only stills. Beat order matches the reference beat sheet, including airborne beats confirmed against the ground or shadow. Known failing intervals re-checked. Approved locomotion untouched.
12. **VFX:** non-mesh carriers only (Green Lantern constructs excepted). Real origin and direction. Readable from the target view. Cleared quickly. Not used to hide broken motion. Checked with effects off as well as on.
13. **Maps:** walked at player height, routes and clearance checked, not only a beauty shot.

### D. Honesty (every task)
14. **Stage named.** I say which stages I actually checked (source, export, Studio Edit, Play, multi-client) and which I did not.
15. **No self-awarded score.** No "looks perfect", no numerical self-rating in place of evidence.
16. **Known defects listed.** Anything I saw and did not fix goes into the handoff and `99 Vault Administration/History/Open issues.md`.

If any item from 1 to 13 fails, the work is not ready. Fix it or report it as unfinished.

## Application to SMASH

- The coordinator runs this list on every helper handoff before relaying it to the owner. The [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md) asks helpers to return the evidence each item needs.
- When the Studio viewport is not rendering (the owner is playing), items 4 to 7 cannot pass. The work is then reported as "installed, not visually verified", never as done.
- Paste the filled list into the hero or system note together with the image paths.

## Failure checklist (for this checklist)

- [ ] It grew past about 16 items. Prune it. Long checklists get skimmed.
- [ ] Items were ticked from memory without opening the image. Ticks must point to a file.
- [ ] It was run after delivery rather than before.
- [ ] A new owner rejection was not turned into a new or changed item.

## Sources

- [vault] Owner preferences, 2026-10-24/25 sections (hair, skins, UI, female body, GL mask). Read in full.
- [vault] Timeline 2026-10-24/25 entries. Read.
- [vault] Reference-first creation and visual acceptance workflow. Read in full.
- [secondary] Checklist Manifesto summaries (DO-CONFIRM vs READ-DO, killer items, pause points), e.g. https://www.stevegrossi.com/on/the-checklist-manifesto. Read via search summaries; the book itself was not read.
- [official] Claude Code best practices, "Give Claude a way to verify its work" and "Verify UI changes visually", https://code.claude.com/docs/en/best-practices. Read in full.

## Evidence limits

This list has not yet been used on a real delivery. Whether it lowers the rejection rate is untested. The items are adapted to SMASH rules. They are not an industry standard.

## Next exercise

Run it on the next skin and the next UI screen. Record in the hero or UI note which items failed on the first pass and how long the check took. After five uses, prune items that never fail and add ones that would have caught any new rejection.
