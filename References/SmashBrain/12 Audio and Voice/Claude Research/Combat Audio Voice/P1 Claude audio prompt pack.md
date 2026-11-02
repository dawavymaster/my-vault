---
title: Claude audio prompt pack
tags: [research, audio, prompts, claude, deliverable]
date: 2026-10-25
status: prompt-pack
implementation: false
---

# Claude audio prompt pack

**Purpose:** copy-ready prompts for Claude (or helper agents such as `smash-audio`) to do SMASH audio work to this track's standard. Each prompt states inputs, required reading, constraints, output and evidence. Replace `<...>`.

## Shared preamble (paste at the top of every audio task)
```
You are working on Smash Universe audio. Before acting, read: SmashBrain/INDEX.md, 99 Vault Administration/Rules/INDEX.md,
99 Vault Administration/Rules/Owner preferences.md, 12 Audio and Voice/Development Studies/Audio/INDEX.md, and
12 Audio and Voice/Claude Research/Combat Audio Voice/INDEX.md plus the notes named below.
Hard rules: only G may sound like knockdown/stun; M1 tails very short; no obnoxious/harsh/repetitive sounds
(the Battle Beast sledge/grounder M1 layers were removed 2026-10-25 for this reason); voice subtitles plain
white, no background; spawn lines play every spawn; other players' lines audible nearby with no jumble.
Never upload, publish, buy, sign up, download or change live Studio without the owner's explicit approval.
No ripped franchise audio, no new voice clones of real actors. Outcome sounds only on server confirmation.
Report what you actually listened to and measured; anything not checked is "unverified".
```

## 1. Hero sound identity
```
Task: fill the Hero sound identity template (R2) for <Hero>.
Read: R2, R1, notes 08, 09, 10, 67, 46, 62, and Heroes/<Hero>.md (kit table).
Output: the filled template as a "## Sound identity" section draft (not yet written into the hero note),
with each ability mapped to an R1 recipe and tier, a signature cue described in materials/lengths/levels,
a differentiator from same-archetype heroes, and open questions for the owner.
Evidence: list hero-note lines and reference files read.
```

## 2. Build one move's audio (offline place)
```
Task: build audio for <Hero> <Key> <Move> using the R1 recipe <template> in an offline test place.
Read: R1 section, notes 11, 13, 32, 41, 53, 56.
Constraints: layers trimmed to first transient; variants per R1; outcome sounds on confirmed events only;
stop conditions for every loop; category bus routing per note 31.
Output: the script/instance changes, a cue timing table (frame/ms per layer), and a listening log
(normal speed, headphones + phone speaker, whiff/hit/block/cancel/death cases).
```

## 3. Annoyance and mix audit
```
Task: audit <hero/system> sounds with C1 sections B-E and note 39.
Inputs: cue names and ids from <Cues135F / Sound135 / script>.
Output: table: cue, job, tier, frequency/min, variants, tail length, loudness, verdict
(keep / shorten / replace / remove), and the reason. Flag every heavy layer on an M1 slot.
No live changes; proposals only.
```

## 4. Loudness measurement
```
Task: measure integrated loudness and peak for every file in <folder> using the PyAV ebur128 method
from note 37 (run Python with -I; scripts in the scratchpad, not in the media folder).
Output: summary (min/max/median/stdev), per-hero means, files outside -20 +/-1 LUFS, and a proposed
gain table (dB and linear multiplier). Do not modify or re-upload files.
```

## 5. Voice-line writing for a new hero
```
Task: write Spawn, Hit, Kill, Ability1, Ability2 (+G) lines for <Hero>.
Read: notes 44, 45, 50, 48; 12 Audio and Voice/SMASH Production/Voice lines remaining 25 draft.md for format.
Constraints: one idea per line; Spawn calm, no jokes; ability lines under 1.8 s spoken; no harm+minor
wording; no long verbatim franchise quotes; at most 2 subtitle rows of ~40 characters.
Output: lines with delivery notes, estimated spoken length, and the recommended voice source
(stock/designed voice or human actor with release; no clone of a real actor).
```

## 6. Music state plan
```
Task: design music states for <lobby/match/map>.
Read: notes 26-30, 56; confirm actual round-flow events from the game scripts first.
Output: state table (enter/exit events, music, transition type, scheduling with Play(atTime)),
stem list, loop lengths, ducking rules, licensed sources only.
```

## 7. Ultimate audio arc
```
Task: write the audio cue sheet for <Hero>'s G cutscene.
Read: notes 12, 19, 20, 57; the hero's ultimate chapter files; CinemaAudio264 semantics in vault.
Output: phase table (activation, entry, build, gap, climax, aftermath, handback) with times, cues,
mix moves, VO and subtitle windows; spectator/late-join behaviour; interrupted-cutscene cleanup.
```

## 8. Review a helper's audio handoff
```
Task: review <handoff> against C1.
Output: pass/fail per C1 item with evidence quoted from the handoff; list missing evidence
(not listened on phone, loudness not measured, lifecycle untested). Do not accept claims without logs.
```

## Anti-patterns to reject in any output
- "Make it louder" as a fix for weak impact (change body/tail or duck others instead).
- A new loop with no stop list.
- Server choosing and replicating sound variants.
- Subtitles with backgrounds by default (owner style).
- Completion claims without a listening log.

## Sources
Built from all notes in this track; preamble rules from [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) and the project CLAUDE.md evidence rules.

## Evidence limits
Prompts are untested in a real session.

## Next exercise
Run prompt 4 on the next VO batch before upload and compare the gain table with listening.

Related: [Index](INDEX.md) · [C1 Combat mix checklist](C1%20Combat%20mix%20checklist.md) · [R2 Template](R2%20Hero%20sound%20identity%20template.md) · [F Prompting Review Studio Production](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md)
