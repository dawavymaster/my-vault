---
title: "Claude Roblox animation community prompt pack"
tags: [research, animation, roblox, prompts, claude, track-h, claude-campaign]
date: 2026-10-25
---

# Claude Roblox animation community prompt pack

**Purpose:** copy-paste prompts that make Claude (or a helper agent) apply this track's Roblox-specific knowledge: playback contracts, community critique patterns, tutorial translation and camera handback. Use with Track A's [P1](../R6%20Combat%20Animation/P1%20Claude%20R6%20combat%20animation%20prompt%20pack.md) (posing), Track B's [38](../Acting%20Locomotion%20Cinematic%20Motion/38%20Claude%20animation%20acting%20and%20cutscene%20prompt%20pack.md) (acting) and Track F's [master pack](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/34%20Master%20prompt%20pack.md).

All prompts assume the vault rules: read owner preferences and the reference-first workflow, inspect real footage, keep BZ1 locomotion, non-mesh VFX, G-only knockdown, and never claim visual completion without normal-speed review.

---

## Prompt 1: Roblox playback contract for a new clip

```
You are authoring <move> for <hero> in Eclipse for SMASH (R6, Motor6D unless AJU is confirmed on).
Before posing, write a PLAYBACK CONTRACT table:
- authoring FPS; clip length in frames and seconds
- joints keyed and joints deliberately NOT keyed (per-joint priority: unkeyed joints inherit lower tracks)
- AnimationPriority and weight; why it beats or layers over BZ1 locomotion (Movement)
- Play fade-in, Stop fade-out (strikes 0.03-0.05 s in; reactions 0 in)
- markers: exact names and parameter strings (Hit, Vfx, Sfx, Step, Cancel, Cam), entered as real event names
- first pose equals <previous clip's cancel pose or stance>; last pose within ~5 degrees of stance
- easing: CubicV2 only, never legacy Cubic; state whether "In/Out" refers to PoseEasingDirection, and plan a runtime sample to confirm direction
Then pose. Report the contract, pose table, and what was verified at runtime versus only in the editor.
Reference: Track H notes 01, 02, 12, 14, 16, C5.
```

## Prompt 2: Roblox-veteran critique pass

```
Review <clip/capture> as an experienced Roblox animator would on the DevForum, then fix.
1. Watch at normal speed, then 0.25x, from a fixed camera on a default-looking rig.
2. Go through Track H's C1 critique library rows P1-P21. For each hit, write:
   timestamp | body part | community symptom | root cause | fix | check
3. Discard taste-only notes, or mark them as taste.
4. Measure: phase frame counts (anticipation >= 2x strike), largest per-frame step at contact,
   sole drift < 0.05 stud/frame, last-pose difference to stance.
5. Never write "looks smooth" as a pass reason.
Output the table, the fixes made, and the remaining defects.
```

## Prompt 3: Translate a community tutorial

```
The owner/helper cited this tutorial: <title/link, chapters or description>.
1. Extract the TECHNIQUE (spacing, posing, layering, camera), not the tool clicks.
2. Translate each tool step with Track H note 48 (Moon/native -> Eclipse); mark steps that do not transfer.
3. Convert all frame counts to SMASH's authoring FPS.
4. List what must be tested at runtime before trusting it.
Do not claim you watched a video if you only read its description.
```

## Prompt 4: Editor-versus-game mismatch triage

```
Symptom: <clip looks different in game>.
Work Track H note 18 checks in order, stopping at the first failure:
priority -> missing joint keys -> legacy Cubic easing -> root/HRP/rig/HipHeight -> other scripts writing the joint
-> tool welds -> load/replication -> speed/FPS -> retargeting -> test avatar.
Capture the same timestamp in editor and in game for each check. Change one thing at a time.
Report which check found it, the evidence, and the single change made.
```

## Prompt 5: Camera move with safe handback

```
Plan a camera move for <shot> using Track H route A (frame export) unless a reason is given.
Write: shot table (time, camera offset relative to an anchor captured ONCE, FOV, cut or move),
FOV track separate from CFrame, Focus updated every frame at RenderPriority.Camera,
AutoRotate false during, and one restore function run on Ended, death, reset and removal
that blends back over 0.25-0.4 s and restores CameraType, subject, FOV and AutoRotate.
Cuts are Constant keys. Review the animatic as stills before animating.
```

## Prompt 6: Helper brief (visual helper)

```
Task: <animation job>. Read first: Rules/Owner preferences.md; Workflows/Reference-first creation and visual acceptance.md;
Track H INDEX; the matching Track H recipe (R1-R8 or catalog S-a..S-l); Track A ledger if one exists.
Reference packet: <paths + exact excerpt times>. Record review mode (continuous or sampled).
Deliver: playback contract (Prompt 1), pose table, runtime capture at normal speed, critique table (Prompt 2),
and an explicit list of what was NOT verified. No live-game edits, no publishing, no purchases.
```

## Prompt 7: Report template

```
Move / hero:
Authoring FPS / length:
Playback contract: priority | weight | fade in/out | keyed joints | markers
Reference used (path, times, review mode):
Checks run: phase counts | contact step | sole drift | end-pose match | direction sample | runtime capture
Critique rows hit (C1) and fixes:
Not verified:
Next step:
```

## Failure checklist

- [ ] Prompt used without the playback contract section.
- [ ] Critique pass without timestamps.
- [ ] Tutorial claimed as watched from its description.
- [ ] Camera restore only on the happy path.

## Sources and what was read

Built from this track's notes; see [S1](S1%20Sources%20ledger%20and%20gaps.md).

## Evidence limits

The prompts have not been trialled on a real SMASH task; their value is unproven until used and reviewed.

## Next exercise

Run Prompt 2 on the current Haymaker candidate and compare the result with the owner's 2026-10-25 feedback.

Related: [Track H index](INDEX.md) · [Critique library](C1%20Critique%20patterns%20library.md) · [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [F33 helper brief template](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/33%20Helper%20brief%20template%20for%20visual%20tasks.md)
