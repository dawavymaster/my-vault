---
title: Combat mix checklist
tags: [research, audio, checklist, mix, qa, deliverable]
date: 2026-10-25
status: checklist
implementation: false
---

# Combat mix checklist

**Purpose:** the pre-ship audio checklist for any SMASH change that adds or alters sound. Use it with the vault's visual acceptance rules: no audio change is "done" from code alone; it needs listening evidence.

## A. Asset checks (before upload)
- [ ] Ledger row exists: source, licence, attribution, uploader, voice consent ([65](65%20Audio%20asset%20license%20ledger.md)).
- [ ] No ripped franchise audio, no theme melodies, no long verbatim franchise text ([61](61%20Signature%20sounds%20legal%20caution.md)).
- [ ] WAV/FLAC, at most 48 kHz, mono for SFX/VO, under 20 MB / 7 min ([59](59%20Audio%20upload%20formats%20limits%20and%20quotas.md)).
- [ ] Leading silence 0-5 ms; tail length within its tier ([03](03%20Weight%20tiers%20matched%20to%20hitstop.md)).
- [ ] Loudness within target: VO -20 LUFS +/-1; family within +/-1.5 LU; peak <= -1 dBTP ([36](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md), [37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)).
- [ ] Neutral, moderation-safe name and description ([50](50%20Moderation-safe%20line%20writing.md)).
- [ ] Uploaded by the experience owner; tested in a published place ([60](60%20Audio%20privacy%20and%20ownership.md)).

## B. Meaning checks
- [ ] Every sound has one written job ([01](01%20Combat%20audio%20as%20gameplay%20information.md)).
- [ ] Tier matches hit class and hitstop; non-G moves have no knockdown/stun sound.
- [ ] Hit, block, parry, whiff are distinct (blind test) ([04](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md)).
- [ ] Outcome sounds play only on server confirmation; whoosh/effort predicted ([11](11%20Audio%20sync%20with%20hitstop%20and%20confirmation.md)).
- [ ] Telegraphs give at least ~250 ms and come from the source in 3D ([21](21%20Threat%20telegraph%20cues.md)).
- [ ] Hero identifiable by signature cue and movement.

## C. Repetition and annoyance
- [ ] Frequent events (20+/min) have 4+ variants and small randomization ([05](05%20Pitch%20and%20volume%20randomization.md), [06](06%20Shuffle%20selection%20and%20anti-repeat.md)).
- [ ] M1 tails under ~150 ms; no heavy layers on M1 ([39](39%20Annoyance%20audit%20and%20the%20Battle%20Beast%20lesson.md)).
- [ ] 10-minute loop test passed; bystander test passed.
- [ ] No harsh 2-5 kHz spikes at low phone volume.

## D. Mix and routing
- [ ] Routed through the correct bus; no direct-to-output bypass; no double routing ([31](31%20Mix%20bus%20hierarchy%20for%20SMASH.md)).
- [ ] Concurrency caps and steal rules applied ([32](32%20Voice%20limits%20priority%20and%20stealing.md)).
- [ ] Distance curve set for its category; not default bounds ([41](41%20Distance%20rolloff%20curves%20for%20arenas.md)).
- [ ] Ducks are owned requests; player volume/mute is the baseline ([30](30%20Music%20ducking%20for%20big%20moments.md)).
- [ ] Threat cues never ducked.
- [ ] Master limiter rarely engages (meter check, [58](58%20AudioAnalyzer%20and%20GetWaveformAsync%20as%20meters.md)).

## E. Lifecycle
- [ ] Every loop stops on end, cancel, death, respawn, cutscene start, round end, leave ([13](13%20Choke%20and%20cut-off%20rules.md)).
- [ ] Choke fades 30-80 ms, no clicks.
- [ ] Preloaded before first use; not-ready sounds skipped, never played late ([56](56%20Scheduling%20preload%20and%20readiness.md)).
- [ ] No duplicate playback from prediction + confirmation.

## F. Voice and subtitles
- [ ] One other-player line per listener at a time; own line subtitled bottom-right, plain white ([45](45%20Bark%20system%20triggers%20cooldowns%20pools.md), [48](48%20Subtitles%20for%20voice%20lines.md)).
- [ ] Subtitle text matches audio; chunks of at most 2 rows of ~40 characters.
- [ ] Spawn line always plays.

## G. Listening evidence (required)
- [ ] Listened at normal game speed in a real fight, on headphones **and** a phone speaker ([40](40%20Phone%20speaker%20and%20mono%20checks.md)).
- [ ] Recorded: device, volume, map, players/bots, what was heard, defects found.
- [ ] Loudness measured where claimed (numbers, tool, date).
- [ ] Anything not checked is reported as unverified.

## Sources
Compiled from this track's notes; aligns with [F30 Pre-ship visual acceptance checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md) and [Audio review evidence and listening notes](../../Development%20Studies/Audio/Audio%20review%20evidence%20and%20listening%20notes.md).

## Evidence limits
The checklist has not yet been used on a real change.

## Next exercise
Apply it to the next audio change and record how long each section took and which items caught a real defect.

Related: [Index](INDEX.md) · [P1 Claude audio prompt pack](P1%20Claude%20audio%20prompt%20pack.md) · [R1 Recipes](R1%20Recipes%20per%20move%20tier.md) · [69 Audio design document](69%20Audio%20design%20document%20for%20SMASH.md)
