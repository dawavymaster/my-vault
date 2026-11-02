---
title: Measured loudness of SMASH voice files
tags: [research, audio, loudness, voice, measurement, evidence]
date: 2026-10-25
status: measured
implementation: false
---

# Measured loudness of SMASH voice files

**Purpose:** record an actual measurement (not a proposal) of how consistent the uploaded hero voice-line source files are, and what to do about it.

## Mechanism
Integrated loudness (EBU R128 / BS.1770) was measured for every local voice-line source file using libavfilter's `ebur128` filter through PyAV (installed; no ffmpeg binary needed). The script decodes each MP3, runs it through `ebur128` with metadata on, and records the final integrated value `lavfi.r128.I` and the sample peak.

Reusable tool: `RobloxGames/Tools/Audio/lufs_measure.py` (run `python -I lufs_measure.py <folder> [ext] [target]`; prints per-file LUFS, peak, duration and gain to target, plus a summary; tested 2026-10-25 on `12 Audio and Voice/References/spider197-audio`). Core logic:
```python
g = av.filter.Graph(); src = g.add_abuffer(template=stream)
eb = g.add('ebur128', 'metadata=1:peak=true'); sink = g.add('abuffersink')
src.link_to(eb); eb.link_to(sink); g.configure()
# push decoded frames, pull filtered frames, keep last metadata['lavfi.r128.I']
```

## Results (2026-10-25)
**`SmashBrain/12 Audio and Voice/References/hero-vo/` (172 files, 34 heroes):**
- Integrated loudness: min **-34.9**, max **-13.9**, median **-24.1**, mean -24.8 LUFS, standard deviation 3.6 LU.
- Sample peak: -17.3 to -0.8 dBFS (median -8.6).
- Durations 1.3-11.7 s (median 3.1 s).
- 61 files quieter than -26 LUFS; 2 louder than -16 LUFS.
- Quietest heroes (mean): Supergirl -33.7, Green Arrow -30.1, Reverse Flash -29.8, Wonder Woman -28.8, Green Lantern -28.3, Cyborg -28.2, Superman -28.1, Batman -28.0.
- Loudest heroes (mean): Sentry -17.3, Martian Manhunter -18.7, Venom -21.5, Hulk -21.6, Aquaman -21.7.
- Largest spread inside one hero: Sentry 7.2 LU (-21.1 to -13.9), Martian Manhunter 5.6, Cyborg 5.4.

**`Blender/HeroVO324/up324` (72 files, newer batch):** -26.1 to -12.9 LUFS, median -19.9; peaks to -0.7 dBFS.
**`Blender/HeroVO321/upload` (36 files):** -35.1 to -11.8 LUFS, median -21.8 (stdev 6.2 LU, the least consistent set).
**`12 Audio and Voice/References/spider197-audio` (10 files):** -24.1 to -19.2, median -22.1 (fairly consistent).

## What this means
Between the quietest and loudest voice files there is about **21 LU**. Unless SMASH compensates with per-hero Volume values (not found in the vault notes), Supergirl's lines would play about 16 LU quieter than Sentry's at the same Volume, i.e. roughly a quarter to a third of the perceived loudness. A player hears some heroes as mumbling and others as shouting. This also interacts with the owner's rule that other players' lines are audible nearby: quiet lines vanish under combat.

## Application to Smash Universe
1. Normalise every voice source to **-20 LUFS integrated +/-1 LU, peak <= -2 dBFS** before upload (or compute a per-file Volume multiplier `10^((-20 - measured)/20)` and store it next to the ID, e.g. as an attribute `HeroVO_<Hero>_<Kind>_Gain`).
2. Prefer re-uploading normalised files for new batches; for existing IDs, a gain attribute avoids re-upload and keeps IDs stable (re-upload uses quota and moderation).
3. Keep character in delivery: a whispery villain may sit at -22, a screaming brute at -18, but within +/-2 LU of the target, decided per hero, written down.

## Failure checklist
- [ ] New batches uploaded without measurement.
- [ ] Gain fixed by ear on one device.
- [ ] Normalising peaks instead of loudness (a peaky line still sounds quiet).
- [ ] Re-uploading files and breaking existing IDs without updating attributes.

## Sources
- Local files measured with PyAV `ebur128` (libavfilter's EBU R128 implementation), 2026-10-25.
- [IESD Mix Recommendations v03.02](https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf): read (BS.1770 measurement basis).

## Evidence limits
Measured the **source files on disk**, not in-game playback. In-game `Volume` values, Roblox transcoding and any existing per-hero compensation were not checked. Integrated loudness on 1-3 s clips is valid under BS.1770 gating but sensitive to silence trimming.

## Next exercise
Read `HeroVoice200` (offline save) for any per-hero volume table. If none, propose the gain attribute table for all 207 `HeroVO_*` IDs, with the owner's approval before any live change.

Related: [Index](INDEX.md) · [36 Loudness targets](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md) · [44 Voice line direction](44%20Voice%20line%20direction%20for%20heroes.md) · [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md)
