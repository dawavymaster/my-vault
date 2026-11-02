---
title: Gameplay voice trigger review
tags: [research, audio, voice, review, smash]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Gameplay voice trigger review

**Purpose:** review SMASH's existing gameplay voice-line system against the research in this track and list concrete improvements for the owner to approve.

## Current system (from vault notes)
- `StarterPlayerScripts.HeroVoice200` (local, occasional); Spider-Man uses `SpiderVoice197`.
- Triggers: Spawn (new round), Kill (RoundKOs), Hit (knocked down or a single hit of 18+ damage), Ability1/Ability2 mapped to X/C/V/G slots per hero.
- IDs in `ReplicatedStorage.SpiderCombat` attributes `HeroVO_<Hero>_<Kind>` (207 attributes, 41 heroes in the 2026-10-22 save); optional `_2` alternate take chosen 50/50.
- Subtitles in `VoiceLines214.TEXT`, plain white, no background, speaker name "Name:" (2026-10-25).
- Owner rules: spawn lines every spawn; other players' lines audible nearby with no jumble; own lines subtitled bottom-right; no wording moderation could read as harm to children.
- Sources: ElevenLabs takes, many tagged `ivc` (instant voice clone); owner decided to keep existing lines as they are (323 decision O-1).

## Verified against code (offline save 2026-10-22, [70](70%20Current%20SMASH%20audio%20engine%20audit.md))
Chances/cooldowns: Kill 60%/30 s, Hit 45%/22 s, Ability 45%/25 s, 9 s global gap, Spawn always. Own line 2D at Volume 0.9; others' lines 3D, InverseTapered 12-110 studs, one at a time, nearest first, 2.2 s gap. Alternate takes by coin flip. No per-hero gain. Voice Sounds use no SoundGroup, so there is no voice slider (only the VoiceLines on/off setting).

## Findings
1. **Loudness inconsistency (measured):** about 21 LU between quietest and loudest source files ([37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)). Fix with per-ID gain attributes, no re-upload needed.
2. **"Hit" trigger includes G knockdowns and 18+ damage hits:** good trigger discipline (information-bearing). Add a speaker cooldown so a combo of big hits doesn't fire twice.
3. **50/50 alternate takes:** replace the coin flip with strict alternation (two-item shuffle bag) so the same take never plays three times in a row ([06](06%20Shuffle%20selection%20and%20anti-repeat.md)).
4. **"Audible nearby, no jumble":** already implemented (one at a time, nearest first, 2.2 s gap, 110-stud max). Optional: tighten the max to ~90 studs if playtests still feel busy ([41](41%20Distance%20rolloff%20curves%20for%20arenas.md)).
5. **Timing:** start reaction lines 80-150 ms after the impact transient.
6. **Ducking:** own line ducks music about -6 dB and combat about -2 dB; others' lines duck music about -3 dB ([30](30%20Music%20ducking%20for%20big%20moments.md)).
7. **Licensing risk:** ElevenLabs' use policy prohibits cloning a living person's voice without consent and restricts experiences directed at under-18s without written approval. This is a risk to report to the owner, not something to change silently ([62](62%20AI%20voice%20cloning%20risk%20review.md)).

## Failure checklist (for any future change)
- [ ] Changing live voice behaviour without owner approval.
- [ ] Re-uploading audio and breaking attribute IDs.
- [ ] Subtitles drifting from the audio text (QA-AUD-02 style check exists in 324).
- [ ] Spawn line made conditional.

## Sources
- Vault: [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md), [Game overview index](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md), Battle Beast 324 C5 and C7, [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
- [ElevenLabs use policy](https://elevenlabs.io/use-policy): read via fetch summary.

## Evidence limits
Code was read from the 2026-10-22 offline save (no Studio, by track rules); the live game may differ.

## Next exercise
Draft (not install) the per-ID gain table and the alternation change as a diff against HeroVoice200/VoiceLines214 for owner review.

Related: [Index](INDEX.md) · [45 Bark system](45%20Bark%20system%20triggers%20cooldowns%20pools.md) · [48 Subtitles](48%20Subtitles%20for%20voice%20lines.md) · [37 Measured loudness](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)
