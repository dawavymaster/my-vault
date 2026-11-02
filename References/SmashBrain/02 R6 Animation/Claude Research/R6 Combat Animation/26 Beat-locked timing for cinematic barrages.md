---
title: Beat-locked timing for cinematic barrages
tags: [research, animation, r6, rhythm, cinematics, timing]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Beat-locked timing for cinematic barrages

**Purpose:** use Hi-Fi Rush's music-locked animation method to time SMASH cutscene barrages and combos (for example the owner's requested Flash punch barrage) so many hits feel rhythmic and readable instead of crammed.

## Mechanism (sources)

- **CEDEC 2023, Tango Gameworks (gameanim.com coverage):** Hi-Fi Rush animation was authored at **120 BPM at 60 fps**, with **key poses placed on the beat**. The timing was then changed dynamically so everything stayed in sync with the music at other tempos.
- **Director John Johanas (IGN, via Gameranx):**
  - the animation system interpolates actions performed slightly early or late so they still land on the beat;
  - animations that looked good in isolation often did not *feel* on the beat, so the team relied on constant trial and error;
  - cutscenes were built from a script and a BPM on a **click track**, and took about 3× as long as normal cutscenes.

At 120 BPM and 60 fps, one beat = 30 frames, an eighth note = 15 frames, a sixteenth = 7.5 frames (use 7/8 alternation).

## R6 translation

**Barrage grid:** pick a tempo, put contacts on the grid, and let anticipation and recovery fill between.

| Tempo (BPM) | Frames per beat at 60 fps | Use |
|---|---|---|
| 97 | ≈ 37 | Close to SMASH's 0.37 s M1 cadence (22 f is about an eighth at 82 BPM; a 37 f beat at 97 BPM). Useful when a cutscene should "feel like" gameplay M1s |
| 120 | 30 | Standard action beat; eighths 15 f, sixteenths 7–8 f |
| 150 | 24 | Fast barrage; sixteenths 6 f (one punch every 0.1 s is about the readability floor) |
| 180 | 20 | Climactic flurry; use only 1–2 s, then a held accent |

**Structure of a 2-second barrage at 120 BPM:**

1. 4 beats: the first beat is a loaded anticipation hold (30 f).
2. Beats 2–3 carry sixteenth-note jabs (8 hits, alternating arms, about 7.5 f apart; each jab a 2-frame extend, 1-frame contact, 4-frame retract).
3. Beat 4 is a downbeat finisher with 8 f hitstop and a held stretch pose.

The rest-then-burst-then-accent shape protects readability (owner 2026-10-16: never cram several actions into a blink; hold key poses).

**Rapid alternating jabs on R6:** at 7–8 frames per hit, each arm cycles every 15 frames. Keep the torso yaw oscillation small (±8°), with the root slowly advancing (0.02 studs/frame), so the body reads as one driving force. Alternate the head nod by 1–2° per hit at most. Add an arm Trail only on the final 2–3 hits so the barrage does not become a smear cloud.

**Gameplay vs cinematic:** gameplay M1s do *not* snap to music; the server cadence rules. Beat-locking is for cutscenes, trailers and authored ultimates. Johanas's "early/late input interpolated to the beat" approach changes responsiveness and would require an explicit design decision.

**Sound:** place the impact sound on the contact frame, not the beat line, if they differ by a frame. Audio-visual sync errors over about 2 frames (33 ms) become noticeable in hits (a general guideline; verify by watching).

## Failure checklist

- [ ] Hits faster than about 6 frames apart for more than 1 s (unreadable blur).
- [ ] Every hit has equal emphasis (no downbeat accent).
- [ ] No hold before the barrage (no contrast).
- [ ] Barrage contacts drift off-grid after retiming.
- [ ] Gameplay M1s retimed to music without approval.
- [ ] Trails on every barrage hit (smear cloud hides the poses).

## Sources and what was read

- [gameanim.com, Hi-Fi Rush CEDEC 2023](https://www.gameanim.com/?p=106877): read 120 BPM at 60 fps and key poses on the beat.
- [Gameranx on Hi-Fi Rush](https://gameranx.com/updates/id/436553/article/hi-fi-rush-is-a-huge-technical-achievement-heres-how-tango-gameworks-pulled-it-off/): read the interpolation-to-beat quote, the click track and the 3× cost.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Flash barrage request 2026-10-16, readable pacing), [Cadence as a character point of view](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/27%20Cadence%20as%20a%20character%20point%20of%20view.md).

## Evidence limits and next exercise

No Hi-Fi Rush footage was viewed. The audio-sync threshold is a general guideline, not a sourced figure. **Exercise:** block a 2-second barrage on an offline dummy at 120 BPM with a click track. Export normal-speed video and confirm that each contact frame falls within ±1 frame of the grid line.

Related: [Index](INDEX.md) · [Combo strings](25%20Combo%20strings%20and%20repetition%20control.md) · [Stepped keys](09%20Stepped%20keys%20for%20accents%20only.md) · [Hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [One timing contract across Eclipse, Blender and Forge](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
