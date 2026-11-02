---
title: G ultimate audio arc
tags: [research, audio, ultimate, cutscene, mix]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# G ultimate audio arc

**Purpose:** structure the sound of a G ultimate from activation through cutscene to handback, so it feels like the biggest moment in the match without being the loudest thing in the player's ears.

## Mechanism
Big set-piece audio in shipped games is built as an arc with deliberate contrast:
- God of War Ragnarok deprioritised combat during its big battle so score and scripted beats stood out, but protected finishers, impacts and VO.
- Doom fades music during glory kills (lead) so the finisher's own sounds breathe.
- Mortal Kombat 1 designs Fatal Blow and X-ray moments with custom efforts and reactions, timing both characters' screams onto the same climactic beat.
- Wwise HDR and sidechain ducking make the big event *relatively* loud by lowering others.

## Application to Smash Universe
SMASH ultimates (cutscenes run through CinemaAudio264 with groups CinemaSfx264 and CinemaVoice264, participants only) follow this arc:

| Phase | Time (typical) | Sound job | Mix move |
|---|---|---|---|
| 1. Activation sting | 0-0.4 s | Warn everyone nearby; hero signature | short duck of others' combat (-4 dB) |
| 2. Entry to cutscene | 0.4-1.0 s | Transition: whoosh or energy draw-in into the letterbox | match music state to "ultimate"; gameplay ambience fades |
| 3. Build | 1-60% of the cut | Rising layers, voice line if one exists | bed low, VO above SFX (existing CinemaAudio264 SFX at 0.7 during VO) |
| 4. Pre-impact gap | 150-400 ms | Silence/duck | everything except the build drops |
| 5. Climax hit | one beat | T3 impact + both characters' vocals together | the loudest moment, still under the limiter |
| 6. Aftermath | 1-3 s | Debris settling, low ring, breath | quiet; lets the ear recover |
| 7. Handback | 0.3-0.6 s | Return to gameplay ambience and music | crossfade; no jump in level |

Rules:
- Spectators and late joiners hear nothing from the cutscene (already the design); in-world, they hear only the activation sting and the in-world effect.
- No comic onomatopoeia overlays (Battle Beast 324 brief); audio carries the comic energy instead.
- Subtitles only while a real voice line plays (plain white, owner rule).
- Peak loudness of phase 5 should be measured, not guessed ([36 Loudness targets](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md)).

## Failure checklist
- [ ] Handback causes a level jump (cutscene quieter or louder than gameplay).
- [ ] Every phase at the same loudness (no contrast, no climax).
- [ ] Cutscene loops survive an interrupted ultimate.
- [ ] Spectators hear cutscene VO.
- [ ] Climax hit and voice clash in the same frequencies (voice unintelligible).

## Sources
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary.
- [A Sound Effect: Mortal Kombat 1](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (shared climactic beat).
- [Wwise Help: Understanding HDR](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=understanding_hdr): read.
- Vault: Battle Beast Ultimate 324 C5 (CinemaAudio264 semantics, duck at 0.7 during VO), [Studio Mastery 09 Sound perspective and quiet time](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/09%20Sound%20perspective%20and%20quiet%20time%20across%20a%20cinematic.md).

## Evidence limits
Phase durations are proposals; CinemaAudio264 behaviour is quoted from vault notes, not re-read from the game.

## Next exercise
Take one existing ultimate cue table (e.g. Q.BattleBeast281) and label each cue with its phase; flag any phase that is missing (often the aftermath and the handback).

Related: [Index](INDEX.md) · [12 Silence and the pre-impact gap](12%20Silence%20and%20the%20pre-impact%20gap.md) · [20 Ultimate announcements](20%20Ultimate%20announcements%20for%20allies%20and%20victims.md) · [57 Interaction groups and cutscene routing](57%20Interaction%20groups%20and%20cutscene%20routing.md)
