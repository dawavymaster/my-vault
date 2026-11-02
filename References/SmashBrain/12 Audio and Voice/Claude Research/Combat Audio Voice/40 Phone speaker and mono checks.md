---
title: Phone speaker and mono checks
tags: [research, audio, mobile, mono, qa]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Phone speaker and mono checks

**Purpose:** make sure SMASH sounds survive the most common Roblox listening device: a phone speaker, often mono, at low volume, in a noisy room.

## Mechanism
Phone and laptop speakers reproduce little below roughly 200-300 Hz and often sum stereo to mono. Consequences:
- **Bass-only weight disappears.** A heavy hit whose weight is all sub-bass becomes a click. Weight must also live in the low mids (150-400 Hz) and in a harmonic "growl" the speaker can play.
- **Stereo tricks collapse.** Wide stereo effects can partially cancel when summed to mono (phase cancellation), making some sounds thin or quiet.
- **Highs get harsh.** Small drivers emphasise upper mids; a slightly bright sound on headphones can be piercing on a phone.
Practitioner guidance: high-pass UI and small cues aggressively, avoid piercing highs, and audition on the cheapest playback available. The vault's mono cue study already asks that every combat cue stays recognisable in mono. A Sound Effect's mixing guide lists checking the mix across target endpoints, including TV speakers, as a core step.

## Application to Smash Universe
Upload most SFX in **mono** (smaller, no collapse risk, spatialised by AudioEmitter anyway); keep stereo for music, ambience beds and select cinematic layers. Test protocol for any new combat sound:
1. Play it on a phone speaker at about 30% volume in the actual game context.
2. Can you still tell T0 from T2? If T2's weight is gone, add low-mid body or a saturated harmonic layer (an `AudioDistortion` at low Level on a duplicate low layer can add audible harmonics; better done offline).
3. Sum to mono (most DAWs/Audacity can) and compare loudness; a drop of more than ~3 dB means a phase problem.
4. Listen for harshness at 2-5 kHz.

## Failure checklist
- [ ] Heavy hits sound identical to light hits on a phone.
- [ ] Stereo SFX that thin out in mono.
- [ ] Wide stereo voice lines (voice should be mono).
- [ ] Mix approved only on headphones or studio monitors.
- [ ] Ambience beds whose detail lives entirely below 150 Hz.

## Sources
- [Violet Recording: UI sounds](https://violetrecording.com/how-to-design-ui-sounds/): read via fetch (test on cheapest speakers; high-pass; avoid piercing highs).
- [A Sound Effect: Game audio mixing demystified](https://www.asoundeffect.com/game-audio-mixing-demystified/): read via fetch summary (check across endpoints).
- [Designing Sound: loudness ranges for console and mobile](https://designingsound.org/2013/02/20/different-loudness-ranges-for-console-and-mobile-games): read via fetch summary (distortion-prone phone speakers).
- Vault: [Mono speaker cue recognition](../../Development%20Studies/Audio/Mono%20speaker%20cue%20recognition.md).

## Evidence limits
Speaker frequency limits are general knowledge and vary by device; not measured here.

## Next exercise
Record a 30-second SMASH fight from a phone's own output (screen recording with internal audio) and compare it with the PC version; list sounds that changed meaning.

Related: [Index](INDEX.md) · [38 Loudness range across devices](38%20Loudness%20range%20across%20devices.md) · [24 UI levels](24%20UI%20sound%20levels%20durations%20and%20tactility.md) · [C1 Combat mix checklist](C1%20Combat%20mix%20checklist.md)
