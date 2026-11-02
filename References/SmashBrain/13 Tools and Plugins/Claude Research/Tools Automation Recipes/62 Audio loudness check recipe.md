---
title: "Audio loudness check recipe"
tags: [tools, audio, loudness, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Audio loudness check recipe

## Purpose
SFX and voice lines from mixed sources (free libraries, generated, recorded) arrive at wildly different levels. In a fighter, a quiet punch and an ear-splitting ultimate break the mix. This recipe measures loudness consistently before upload. Track M covers mix design. This note is only the measurement tooling.

## Mechanism
- **Integrated loudness** (LUFS, from ITU-R BS.1770) measures perceived loudness over a whole clip. **True peak** (dBTP) catches inter-sample clipping.
- `ffmpeg -af ebur128=peak=true` prints both.
- `loudcheck` wraps that in a pass or fail verdict against broadcast standards: EBU R128 at −23 LUFS ±0.5 with a −1 dBTP maximum, or ATSC A/85 at −24 LKFS ±2. Its output includes the gain fix.
- Broadcast targets are **not** game targets. Use the measurement, but set SMASH's own targets per category.
- For short SFX, integrated loudness is unreliable because of the gating. Use **momentary or short-term maximum** and true peak instead. loudcheck's `--detailed` reports them.

## Recipe (requires ffmpeg, **not installed here**)
```powershell
ffmpeg -hide_banner -nostats -i punch_heavy.wav -af ebur128=peak=true -f null - 2>&1 | Select-String "I:|LRA:|Peak:"
# or, after an approved install:
uvx loudcheck punch_heavy.wav --standard BS_1770 --detailed --json
```
Normalising, as a two-pass loudnorm or a simple gain:
```powershell
ffmpeg -i in.wav -af "volume=-3.6dB" out.wav
```

## Proposed SMASH targets (to calibrate by ear with the owner)
| Category | Measure | Starting target |
| --- | --- | --- |
| M1 hits | short-term max | about −16 LUFS, peak ≤ −1 dBTP |
| Ability (X/C/V) | short-term max | about −14 LUFS |
| Ultimate (G) cutscene stingers | short-term max | about −12 LUFS, the loudest category |
| Voice lines | integrated | about −18 LUFS |
| UI clicks | short-term max | about −24 LUFS |

These numbers are **starting hypotheses**, not standards. Track M and the owner's ears decide. Roblox `Sound.Volume` and SoundGroups mix at runtime on top.

## Applying it to SMASH
- Measure every new SFX batch before upload ([35](35%20Assets%20API%20upload%20recipe.md)). Audio uploads are capped at 100 per month when ID-verified, so avoid re-uploading because of level problems.
- Record the measured values in the asset ledger next to the asset id.

## Failure checklist
- Integrated LUFS on a 0.2 s punch, which is meaningless.
- Normalising peaks only, so perceived loudness still varies.
- Clipping from gain without a true-peak check.
- Applying broadcast targets blindly.
- Installing ffmpeg or loudcheck without approval.

## Sources
- [loudcheck README](https://github.com/chaoz23/loudcheck): raw read 2026-10-25. Covers the standards, CLI flags (`--standard`, `--json`, `--detailed`) and the ffmpeg 5.0+ requirement. **Community tool: lead.**
- ffmpeg `ebur128` filter (general knowledge; not runnable here).
- [Assets usage guide](https://create.roblox.com/docs/cloud/guides/usage-assets): audio caps.

## Evidence limits
Nothing was run (no ffmpeg). The targets are hypotheses.

## Next exercise
If the owner approves ffmpeg, measure five existing SMASH punch sounds and record their spread. A spread over 6 LU means normalising is worth doing.

Related: [Track P index](INDEX.md) · [Track M combat audio](../../../12%20Audio%20and%20Voice/Claude%20Research/Combat%20Audio%20Voice/INDEX.md) · [C13 SFX sources](../Tools%20Plugins%20Integrations/13%20Open%20and%20free%20SFX%20sources%20-%20ChipTone%20jsfxr%20Freesound%20Sonniss%20Stable%20Audio%20Open.md) · [35 Assets API](35%20Assets%20API%20upload%20recipe.md)
