---
title: Claude prompt pack for arena maps and lighting
tags: [prompts, maps, lighting, claude, helpers, research, track-n]
date: 2026-10-25
---
# Claude prompt pack for arena maps and lighting

## Purpose
Ready-to-paste prompts for Claude sessions and helper agents doing SMASH map, lighting and art-direction work. Each one carries the right vault notes, owner rules, evidence gates and scope limits, so helpers don't improvise from generic defaults.

## Mechanism (own words)
Track F found that good helper briefs:
- state the goal, constraints, evidence required and scope limits;
- point to specific files instead of retyping them;
- separate research from live changes.

Every prompt below follows that shape and ends with a required evidence list. Placeholders are in `<angle brackets>`.

## Application to Smash Universe

### P1: Map layout review (no Studio edits)
```
Task: Review the layout of <MAP> for SMASH Universe. Research and report only; do not edit Studio or files outside the vault.
Read first: SmashBrain/99 Vault Administration/Rules/Owner preferences.md (Maps section); SmashBrain/06 Maps and Worlds/SMASH Maps/<MAP>.md;
06 Maps and Worlds/Claude Research/Arena Maps Lighting/ notes 01, 03, 05, 07, 08, 09, 13, 15, 70.
Do: build a bubble diagram (pockets, routes, spawns) from the map note and screenshots; compute walkable area per fighter;
run the camping audit (note 13); list sightlines >150 studs; check spawn rules (note 09).
Output: table of findings with PASS/FAIL/UNVERIFIED per checklist item A4, A5, B1-B7 (note 70), each with evidence (file path or measurement).
Do not claim anything you did not measure. Proposals are labelled as proposals.
```

### P2: Lighting preset pass (scratch copy only)
```
Task: Tune the lighting of <MAP> to its recipe in a SCRATCH copy of the place. Never edit the live place's Lighting service; never save or publish.
Read first: N Arena Maps Lighting notes 33, 36, 37, 38, 39, 42, 43, 45, 50, the map's style card (28-32) and recipe (62-68); Maps/<MAP>.md; Batcave brief section 3 for the claim/release pattern.
Facts: LightingStyle/PrioritizeLightingQuality are Studio-only (Realistic + true). Light range max is 120 (Sept 2025). Owner: no blinding white, no heavy bloom, characters never glow.
Do: run the read-only audit script (note 69) before and after; apply the recipe values; adjust Brightness/Exposure in 0.1 steps until the luma bands in note 33 pass.
Evidence required: before/after audit output; 8 gameplay-camera views; three-dummy shots per pocket at quality 2 and 10 with luma numbers; one 20 s motion capture. Report remaining defects honestly.
```

### P3: Art-direction style card for a new map
```
Task: Write a style card for <NEW MAP> (e.g. Themyscira) in the format of N notes 28-32.
Read first: N notes 20, 27, 33, 34; Rules/Owner preferences.md; 99 Vault Administration/Rules/INDEX.md (moderation).
Gather a reference packet: 8-12 images from approved sources, saved into SmashBrain/91 Shared References/Reference Collections/<map>/ and actually viewed (record what you looked at and what you took from each).
Output: style name, references with paths, palette (5-7 hex), time of day, value key with luma bands, landmark tiers, do/don't list, readability risks. Mark it as a proposal for owner approval.
```

### P4: Blender builder brief, map kit (helper)
```
Task: Build the <KIT NAME> modular kit in Blender for SMASH (headless allowed). Models only; no Studio import.
Read first: N notes 02, 03, 54, 58, 59, 47, 51; the job folder BRIEF.md/LAYOUT.md; Maps/<MAP>.md asset pipeline section.
Rules: grid 8 studs; pivot bottom-front-left; doors 8x12; each module exported ONCE at the origin; <=10k tris (aim <2k); one collision proxy per module;
UVs onto the shared trim sheet; no text in textures unless moderation-checked; no Z-fighting (no coplanar overlaps).
Evidence: render of every module from 3 angles next to an R6 scale figure; loopback/stack/gap test scene renders; truth.json sizes; triangle counts table.
```

### P5: Blockout and playtest (scratch place)
```
Task: Block out <MAP/VARIANT> in a scratch place from the approved bubble diagram and run the greybox playtest protocol.
Read first: N notes 02, 03, 08, 09, 17, 18, 60.
Do: grid MaterialVariant (StudsPerTile 8); R6 scale dummies; spawns and barrier; bots via Arena AI; record time-to-contact, heatmap, spawn deaths, camera pops, stuck events, roof time share.
Evidence: plan screenshot, playtest data table per iteration, and what changed between iterations. No art pass until the owner approves the layout.
```

### P6: Performance capture
```
Task: Measure <MAP> performance with the protocol in N note 57. Read-only; do not optimise yet.
Read first: N notes 51, 52, 53, 55, 56, 57; skill studio-performance-evidence.
Evidence: filled capture card (device, quality, views, scenarios A/B/C, fps, draw calls, triangles, memory labels, load time) with matched conditions. List top 3 suspected costs with the data that points at them.
```

### P7: Independent map review (reviewer agent)
```
Task: Independently review the candidate <MAP change> against N note 70. You did not build it. Do not trust the builder's summary; open the evidence files yourself.
For each checklist item return PASS / FAIL / UNVERIFIED with the evidence path you inspected. Flag any claim without evidence. Do not suggest new features beyond scope.
```

### P8: Quick lighting audit only
```
Task: Run the read-only lighting audit script from N note 69 in a Play test (client view) in the lobby and inside <MAP>. Paste both outputs into Maps/<MAP>.md under a dated heading and list differences from the recipe (notes 62-68). Change nothing.
```

**Always-on reminders for every prompt:**
- The vault is mandatory. Record changes in the map note and in History/Timeline.md.
- Never save or publish; the owner does.
- Back up scripts before editing them.
- Non-mesh VFX rule for any effect; physical props stay meshes.
- Blender for models, Figma for flat art.
- State what was actually inspected and tested; report unverified items as such.

## Failure checklist
- [ ] A prompt without a read-first list.
- [ ] A prompt that lets a helper edit the live place.
- [ ] No evidence list.
- [ ] Generic "make it look good" wording without value bands or recipes.
- [ ] Missing moderation and owner-rule reminders.

## Sources (what was read)
- Vault track F: [06 Subagent brief design](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/06%20Subagent%20brief%20design.md), [33 Helper brief template for visual tasks](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/33%20Helper%20brief%20template%20for%20visual%20tasks.md), [34 Master prompt pack](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/34%20Master%20prompt%20pack.md).
- This track's notes, linked inside each prompt.
- Project CLAUDE.md rules as given in this session.

## Evidence limits
- The prompts haven't been used in a real session yet. Refine them after first use.

## Next exercise
Use P8 then P1 on Metropolis in the next map session and note which prompt lines the helper ignored or misread.

Related: [70 Map review checklist](70%20Map%20review%20checklist.md) · [69 Lighting preset as data](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) · [17 Layout process](17%20Layout%20process%20from%20parti%20to%20blockout.md) · [INDEX](INDEX.md)
