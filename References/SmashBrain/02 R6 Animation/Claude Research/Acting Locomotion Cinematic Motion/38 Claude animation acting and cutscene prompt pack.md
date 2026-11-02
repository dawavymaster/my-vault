---
title: "Claude animation acting and cutscene prompt pack"
tags: [research, prompts, animation, acting, cutscene, claude, claude-campaign, track-b]
date: 2026-10-25
---

# Claude animation acting and cutscene prompt pack

**Purpose:** copy-ready prompts that make Claude (or a helper agent) apply this track's acting, locomotion and cinematic-motion knowledge in order, with built-in self-review. They extend, and do not replace, the vault's [director and animator production prompt](../../Directed%20Production/Eclipse%20and%20Animation/10%20Director%20and%20animator%20production%20prompt.md) and the [reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).

## How the pack works

Run prompts P1 to P6 in order for a new cutscene. Each produces an artifact the next one consumes. Each ends with its own rubric. A failed rubric item sends the work back to that prompt, not forward. Prompt R is the independent reviewer. Fill the `{braces}`.

---

### P1: Intent and beat sheet

```
You are directing a ~{40}-second SMASH Universe cutscene for {HERO} vs {OPPONENT}.
First read: 99 Vault Administration/Rules/Owner preferences.md (animation + cutscene sections, newest dated lines win),
02 R6 Animation/Claude Research/Acting Locomotion Cinematic Motion/15 Beats structure for a 40-second hero cutscene.md,
01 Acting means pursuing an objective against an obstacle.md, 04 Psychological gesture and character rhythm.md.
Write:
1. HERO gesture (one verb) and rhythm (legato/staccato/irregular), justified by named reference files you opened.
2. A beat sheet using the template in note 15: per beat VERB->TARGET, visible OBSTACLE, CHANGE, start-end seconds.
3. Mark the turn beat and the single empathy/decision moment (<=3 s total).
4. Per beat, the medium for each element: body / mesh prop / non-mesh effect / camera (note 28).
Do not pad to reach the duration. If the story needs 34 s, say so.
```
**Rubric P1:** every beat has a transitive verb and a visible obstacle; a turn exists; empathy ≤3 s; no two adjacent beats share a verb; the media table is complete; reference files are named with paths.

### P2: Reference packet

```
For each beat in the P1 sheet, open the actual relevant vault media (video excerpt or image).
Record: path, excerpt time range, review mode (normal speed / frame-stepped / still),
what you observed (support, timing in frames, direction), and the R6 adaptation you will make.
Never list a file you did not open. State what you could not inspect.
```
**Rubric P2:** at least one inspected excerpt per action beat; times and review modes recorded; observations separated from adaptations; uninspected items listed.

### P3: Layout and staging

```
Using notes 29, 30 and 31: produce a top-down floor plan per beat (character positions in studs, facing),
the axis line, every camera position/scale/height, shot durations, and cut points.
Check: axis respected or crossing motivated; average shot length 1.5-3 s (report it);
both bodies visible in exchanges; cuts on action, never mid-anticipation.
```
**Rubric P3:** axis violations = 0 unmotivated; the ASL is stated; distances match beat meaning (note 30 table); one-shot vs cut choices justified.

### P4: Stepped blocking

```
Block every beat with key poses only (Constant/stepped interpolation) on the real R6 rig at the shot cameras.
Use the pose notation from note 34. For each key pose give root offset, torso pitch/yaw/roll,
head yaw/pitch, both arms, both legs, and contacts (which foot/hand is planted where).
Apply: decision beats (note 02), status (03), line of action and no twinning (08),
weight shift before foot lift (09), planting compensation (13), amplitude by shot scale (07).
Export a stepped playblast. Review it as a slideshow at normal speed and write what reads and what does not.
```
**Rubric P4:** the story reads with holds only; every planted frame is compensated; no twinning (≥15° offset); silhouettes pass at the shot camera; the head leads each decision; nothing exceeds the stylised max in note 07 without a stated reason.

### P5: Splines, locomotion and polish

```
Convert to splines per note 17 (hold keys on strong poses; impacts arrive without deceleration;
mid keys on arcs). Solve locomotion with note 20 (travel speed from stride and cycle),
starts/stops/turns with notes 21-22, jumps with note 24, flight (cutscene only) with note 23.
Add the overlap cascade (note 11), moving holds (note 10), and hit reactions (note 32).
Then measure, from the exported take:
- planted-foot drift per frame (target <0.02 studs; owner limit 0.05 for support feet),
- direction reversals per joint per 0.5 s window during holds (max 1),
- the strike frame counts vs owner rules (3-6 frames at 30 fps; state the authoring FPS).
```
**Rubric P5:** measured numbers reported (not estimated); no Elastic/Bounce on holds; no gameplay animation altered (BZ1, fliers); any stepped/anime timing flagged for the owner with a smooth alternative.

### P6: Effects, accents and delivery

```
Add non-mesh VFX keyed to animation markers (GetMarkerReachedSignal), impact frames/hit-stop per note 27,
letterbox and plain white subtitles. Review twice: effects OFF, then ON.
Report: what was inspected (exported file, normal-speed playback, slowed intervals with times),
what was not, and remaining defects. No completion claim from code running.
```
**Rubric P6:** the body reads with effects off; smears and trails ≤2 frames; impact frames rare and photosensitivity-safe; the report lists the actual artifacts and the checks not done.

---

### R: Independent acting reviewer (give the reviewer the exported take, not the author's conclusions)

```
You are reviewing a SMASH R6 cutscene candidate. You have: {export path}, {beat sheet}, {reference packet}.
Watch at normal speed first, without reading the author's notes. Then score with
02 R6 Animation/Claude Research/Acting Locomotion Cinematic Motion/39 Acting and motion self-review rubric.md.
For every failure give a timestamp, the visible symptom, the probable stage (acting intent / staging /
blocking pose / spline / locomotion math / effects / pipeline), and one concrete fix.
Do not accept "smooth" as proof of quality; do not accept stills as proof of fluidity.
```

### Micro-prompts for common repairs

- **"It looks stiff."** List every joint that starts and stops on the same frame as another. Offset per the note 11 cascade. Then check whether a hold is dead (note 10).
- **"Feet slide."** Compute required versus actual travel per note 20. List the frames where the torso or root moved without hip compensation (note 13). Fix the math; never add smoothing.
- **"Too fast to grasp."** Find the actions with no decision beat (note 02) or with a cut mid-anticipation (note 29). Add 4–10 frame evaluate holds. Do not slow strikes.
- **"Twitchy."** Count reversals per 0.5 s (note 10) and check the pipeline for competing writers first (vault twitch diagnosis note).
- **"Generic / no character."** Re-derive the psychological gesture (note 04) and status (note 03). Check whether the intro and victory poses express the gesture at full size.

## Failure checklist (for using the pack)

- [ ] Prompts run in order, and failed rubric items returned to their prompt.
- [ ] The reference packet holds actual inspected media, not titles.
- [ ] The reviewer received the export, not the author's summary.
- [ ] Owner rules re-read at P1 (newest dated lines).

## Sources and what was read

This pack synthesises notes 01–37 of this track (sources listed in each) and the vault's existing directed-production prompt and reference-first workflow.

## Evidence limits

The pack has not yet been run end to end on a real cutscene. Its effectiveness is unmeasured. Treat the first run as a trial and record where it failed.

## Next exercise

Run P1–P4 on the next queued hero cutscene. Have a separate helper run prompt R on the stepped playblast. Log every rubric failure and its fix, then update this pack where a prompt let a fault through.

Related: [Track B index](INDEX.md) · [Self-review rubric](39%20Acting%20and%20motion%20self-review%20rubric.md) · [A director packet Claude can execute and falsify](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/14%20A%20director%20packet%20Claude%20can%20execute%20and%20falsify.md) · [Cinematic master prompt](../../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md)
