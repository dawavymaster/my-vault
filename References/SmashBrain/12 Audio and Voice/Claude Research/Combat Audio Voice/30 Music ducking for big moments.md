---
title: Music ducking for big moments
tags: [research, audio, music, ducking, voice]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Music ducking for big moments

**Purpose:** set how far and how fast music drops under voice lines, ultimates and finishers, and how it returns.

## Mechanism
Ducking lowers one category while another speaks. Practitioner numbers for dialogue: drop music to about 30-40% amplitude (roughly -8 to -10 dB) over ~200 ms, hold, and restore over ~500 ms. God of War Ragnarok excluded music and dialogue from its HDR ducking and handled them by state-based mixing instead, while sidechain compression kept dialogue clear in the final boss fight. Doom (lead) fades music out during glory kills and snaps it back.

Three parameters define a duck: **depth** (how many dB), **attack** (how fast it goes down) and **release** (how fast it comes back). Fast attack and slower release sound natural; a fast release "pumps" audibly.

The vault's existing rule is essential: the player's volume and mute are the baseline; ducks are temporary owned requests applied on top, and releasing a duck recomputes from the baseline and any remaining requests, never restoring a stale captured value.

## Application to Smash Universe
| Trigger | Music depth | Attack | Release | Owner |
|---|---|---|---|---|
| Own gameplay voice line | -6 dB | 150 ms | 500 ms | VoiceDuck |
| Others' voice line nearby | -3 dB | 150 ms | 500 ms | VoiceDuck |
| G activation (participant) | -10 dB | 200 ms | at cutscene end, 800 ms | UltDuck |
| Pre-impact gap | -12 dB or filter | 100 ms | 300 ms after hit | UltDuck |
| M1 finisher | none | | | |
| Result phrase | music state change, not a duck | | | |

Existing behaviour to keep: CinemaAudio264 sets cutscene SFX to 0.7 (about -3.1 dB) while a line plays (Battle Beast 324 C5). For gameplay, a VoiceDuck request on the Music fader is the analogue.

Roblox: implement either by tweening an `AudioFader.Volume` with a request-stack owner, or by an `AudioCompressor` whose **Sidechain** pin receives the voice bus ([35](35%20Sidechain%20ducking%20with%20AudioCompressor.md)). The compressor approach ducks automatically with the actual voice signal.

## Failure checklist
- [ ] Duck restores to a captured value and undoes a player's mute.
- [ ] Two overlapping ducks; the first release brings music back while the second line still plays.
- [ ] Release so fast the music pumps.
- [ ] Every M1 ducks music (constant pumping).
- [ ] Duck depth so big that music vanishes for long stretches.

## Sources
- [abratabia: Dynamic game music](https://abratabia.com/web-game-audio/dynamic-game-music.php): read via fetch summary (30-40%, 200 ms down, 500 ms up).
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (music/dialogue excluded from HDR; sidechain for dialogue).
- Vault: [Ducking with explicit ownership](../../Development%20Studies/Audio/Ducking%20with%20explicit%20ownership.md), Battle Beast 324 C5.

## Evidence limits
dB values are proposals adapted from one practitioner source.

## Next exercise
Play two overlapping voice lines 1 s apart and mute music halfway through; check that music stays muted and returns only after the second line ends.

Related: [Index](INDEX.md) · [35 Sidechain ducking](35%20Sidechain%20ducking%20with%20AudioCompressor.md) · [31 Mix bus hierarchy](31%20Mix%20bus%20hierarchy%20for%20SMASH.md) · [12 Silence and the pre-impact gap](12%20Silence%20and%20the%20pre-impact%20gap.md)
