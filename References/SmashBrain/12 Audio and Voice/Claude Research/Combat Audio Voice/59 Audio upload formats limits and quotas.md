---
title: Audio upload formats, limits and quotas
tags: [research, audio, roblox, upload, assets]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Audio upload formats, limits and quotas

**Purpose:** list the current Roblox rules for importing audio so SMASH batches upload first time.

## Mechanism (Roblox docs, read 2026-10-25)
Requirements for importing custom audio (Asset Manager, Creator Dashboard or Open Cloud):
- You have the legal rights to the audio, and it follows the Community Rules and Terms of Use.
- Single track in **.mp3, .ogg, .wav or .flac**.
- **Under 20 MB and under 7 minutes.**
- Sample rate **at or below 48 kHz**.
- Channels: mono, or stereo 2.0, 3.0 or 5.1 surround.
- Quota: **2,000 free audio imports per 30 days if ID-verified; 100 per 30 days if unverified** (any older daily limit is replaced by this monthly one).
- Studio transcodes on import to standardise playback and check for corrupt files; old tools that write invalid headers can cause rejections.
- New uploads enter the moderation queue and are visible only to the uploader until approved.
- Uploads are classified automatically as **sound effect** or **song**. Songs can appear on the game's details page if they pass moderation and copyright checks, meet duration/plays/age requirements, have a meaningful title, the uploader is ID-verified and has accepted the Audio Upload License Agreement; this is on by default when eligible and can be toggled on the asset's Configure page.
- Open Cloud's Create Asset endpoint accepts `assetType: Audio` with an API key, for scripted batch uploads.

The 2022 announcement first introduced free uploads with monthly limits (100/month for verified accounts at the time); the current doc's 2,000/100 per 30 days supersedes it.

## Application to Smash Universe
Batch checklist (matches the existing workflow: Asset Manager Import with up to ~256 characters of quoted file names per dialog, IDs read by inserting assets):
1. Export WAV or FLAC at 48 kHz (avoid MP3-to-MP3 double encoding); mono for SFX and VO, stereo for music/ambience.
2. Normalise per [36](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md); trim leading silence.
3. Neutral file names without combat words or links ([50](50%20Moderation-safe%20line%20writing.md)).
4. Record source, licence and owner in the ledger before upload ([65](65%20Audio%20asset%20license%20ledger.md)).
5. Upload under the **same user or group that owns the experience** ([60](60%20Audio%20privacy%20and%20ownership.md)).
6. After approval, insert, read the ID, store it in the attribute/table, and test playback in a published test place.
7. Music: decide whether the song should appear on the game page (toggle on Configure).

Open Cloud could automate uploads later, but it needs an API key: Claude must not create keys or enter credentials; that is for the owner.

## Failure checklist
- [ ] Files over 48 kHz or over 20 MB rejected.
- [ ] Multi-track or odd channel layouts.
- [ ] Uploaded under a different account than the experience owner.
- [ ] Quota exhausted mid-batch (count before starting).
- [ ] Song auto-listed on the game page when not wanted.

## Sources
- [Roblox audio assets guide](https://create.roblox.com/docs/audio/assets): read in full (via creator-docs markdown).
- [Roblox DevForum: changes to asset privacy for audio (2022)](https://devforum.roblox.com/t/1701697): read (historical quota).
- Vault: [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md) (current upload workflow).

## Evidence limits
Quotas and limits change; re-check the docs page before each large batch.

## Next exercise
Before the next VO batch, run a pre-flight script over the folder: sample rate, channels, size, duration, loudness; print any file that would fail.

Related: [Index](INDEX.md) · [60 Audio privacy and ownership](60%20Audio%20privacy%20and%20ownership.md) · [65 Audio asset license ledger](65%20Audio%20asset%20license%20ledger.md) · [Asset permissions as release dependencies](../../../14%20Studio%20Production/Development%20Studies/Production%20and%20release/Asset%20permissions%20as%20release%20dependencies.md)
