---
title: Source ledger and gaps
tags: [research, audio, sources, evidence, gaps]
date: 2026-10-25
status: ledger
implementation: false
---

# Source ledger and gaps

**Purpose:** list every source this track used, how it was read, its evidence level, and what remains unresearched.

## Search budget
15 web searches used (the shared cap for this track). After that, research continued only by fetching known pages, following links inside opened pages (asoundeffect game-audio pages, Wwise Help table of contents, Roblox creator-docs paths, a DevForum topic JSON), and reading local files. No search endpoints were used as workarounds.

## Official / primary documentation (read)
| Source | How read | Used in |
|---|---|---|
| Roblox creator-docs: audio overview, audio objects, audio effects, audio assets, asset privacy, 2D-audio tutorial (raw markdown from github.com/Roblox/creator-docs) | full text | 05, 11, 24, 41-43, 52-60 |
| Roblox API reference YAML: AudioPlayer, AudioEmitter, AudioListener, Wire, AudioFader, AudioCompressor, AudioLimiter, AudioEqualizer, AudioFilter, AudioReverb, AudioPitchShifter, AudioDistortion, AudioAnalyzer, AudioDeviceOutput, AudioGate, AudioChannelSplitter, Sound, SoundGroup, SoundService; enums RollOffMode, DistanceAttenuationMode, ListenerLocation, AudioFilterType | extracted summaries and key descriptions | 11, 15, 27-28, 32, 35, 41, 53-58 |
| Roblox DevForum: [Action Needed] audio privacy changes (2022), topic 1701697 | first post via JSON | 56, 59, 60, 63 |
| Wwise Help 2025.1: Managing priority; Random Containers; Interactive music; Transitions; Stingers; Dynamic dialogue; Understanding HDR; Using HDR | full page text via curl | 05, 06, 26-29, 32, 34, 45 |
| GANG IESD Mix Recommendations v03.02 (PDF) | read in full | 36-38 |
| Xbox Accessibility Guideline 104 | read in full | 21, 48, 49 |
| ElevenLabs use policy; commercial SFX FAQ | fetch summaries | 47, 62-64 |
| Stability AI licence; AudioCraft README and AUDIOGEN.md | fetch summary; raw text | 64 |
| Freesound FAQ; Sonniss GDC bundle page | fetch summaries | 63 |

## Interviews and articles (secondary, credible)
- A Sound Effect: God of War (2018); God of War Ragnarok; Mortal Kombat 1; Marvel's Spider-Man; Game audio mixing demystified; Game audio design document. All via fetch summaries.
- PCGamesN on Overwatch GDC 2016; MobileSyrup Spider-Man 2 tech interview; Designing Sound: Garry Taylor interview and loudness-range article; Kotaku on barks; Source Gaming translation of Sakurai's hitstop column; Nintendo Wire summary of Sakurai's hitstop video; Violet Recording UI sound guide; abratabia dynamic music guide; everythingisnoise Doom feature.

## Leads only (search summaries, community or unverified)
Daredevil punch layering (MotionPictures.org), SoundBridge punch tutorial, SF6 accessibility cues (Automaton), Audiokinetic Overwatch and UI-audio blogs (fetch blocked), Berklee adaptive music (503), bugnet UI/music guides (fetch returned an index), pulsegeek bark timing, StraySpark Godot barks, Doom glory-kill music fade (student blog), Soundcy Dragon Ball power-up, USPTO sound marks and National Law Review (search summaries), Meta loudness (-16 LUFS Quest), DevForum short-SFX privacy thread, Stable Audio Open model card.

## Local evidence produced
- Loudness measurement of 172 + 72 + 36 + 10 local voice files with PyAV ebur128 ([37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)); tool saved at `RobloxGames/Tools/Audio/lufs_measure.py`.
- Static audit of the 2026-10-22 offline save (FX135 F.sound, Sound135, HeroVoice200, VoiceLines214, Cues135F, settings, loops) ([70](70%20Current%20SMASH%20audio%20engine%20audit.md)).
- Subtitle length count of 207 voice lines ([48](48%20Subtitles%20for%20voice%20lines.md)); moderation word scan ([50](50%20Moderation-safe%20line%20writing.md)).

## Gaps (not researched or not verified)
1. **No video or audio was watched or listened to** (GDC talks, game footage, SMASH builds). All craft claims rest on text.
2. GDC Vault talks (Overwatch, God of War, Doom music) only seen as listings.
3. Anime sound production: no primary interviews found; [66](66%20Anime%20SFX%20conventions.md) is convention-level.
4. BBC subtitle reading-speed numbers (fetch blocked).
5. Roblox-specific performance cost of AudioPlayers, emitters, effects and acoustic simulation on mobile: unmeasured.
6. Whether `Play(atTime)` keeps looping stems locked over long sessions: untested.
7. SMASH's current audio code: **partly closed** by static reading of the 2026-10-22 offline save ([70](70%20Current%20SMASH%20audio%20engine%20audit.md)); runtime behaviour and post-10-22 edits remain unverified.
8. Battlegrounds-genre (Roblox) audio conventions, community DevForum audio techniques, YouTube creator tutorials: not reached (search budget).
9. Full licence texts (Sonniss licence page, ElevenLabs terms) not read in full.
10. Overwatch friendly/enemy ultimate line versions: recalled, not sourced.

## Next exercise
Close gap 1 for the highest-value case: record 2 minutes of real SMASH combat (owner capture) and do a listening review with [C1](C1%20Combat%20mix%20checklist.md) plus a loudness measurement of the capture.

Related: [Index](INDEX.md) · [68 Shipped game audio case studies](68%20Shipped%20game%20audio%20case%20studies.md) · [Evidence levels for reference studies](../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md) · [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
