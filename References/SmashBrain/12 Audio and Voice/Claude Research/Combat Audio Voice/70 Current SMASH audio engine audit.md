---
title: Current SMASH audio engine audit
tags: [research, audio, audit, smash, evidence]
date: 2026-10-25
status: measured
implementation: false
---

# Current SMASH audio engine audit

**Purpose:** record what SMASH's audio code actually does (read offline from the latest recovery save), so every proposal in this track starts from reality.

## Method
Parsed `RobloxGames/Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` (92,069 instances) with the existing offline reader (`su323anim/tools/rbxl.py`, Python `-I`); read script sources for `FX135`, `Sound135`, `HeroVoice200`, `VoiceLines214`, `Cues135F` and scanned all scripts for Sound creation, SoundGroup use, audio settings and loops. No Studio was opened. The save predates 2026-10-25 changes (e.g. the Battle Beast M1 sound removal).

## Findings
**Engine and API**
- The game uses the **legacy Sound API only**: 64 Sound instances, 2 SoundGroups, 5 EqualizerSoundEffects, and **no AudioPlayer, AudioEmitter or Wire** in the save.
- `SoundService.DefaultListenerLocation = Camera` (enum value 3), `AmbientReverb = NoReverb`, `RolloffScale = 1`.
- 85 scripts create Sounds at runtime (102 `Instance.new("Sound")` sites).

**Shared combat sound function (`FX135` `F.sound`)**
- Creates a **new Sound per call** (no pooling), parented to a temporary anchor or the character; destroyed by Debris after 7 s (30 s if looped).
- Global cap: no new sound when **more than 30** are live.
- Random pitch per play: PlaybackSpeed x (1 +/- 4%) by default (`vary = .08` total range).
- Rolloff: **InverseTapered, Min 10, Max 160 studs** by default; sounds beyond 160 studs from the camera aren't created.
- **No SoundGroup** assignment, so combat sounds bypass any bus and no player slider can control them.
- Bank (`Sound135`): Pro Sound Effects clips from Roblox's public audio library (found with `AssetService:SearchAudio`), each with a base volume (mostly 0.4-0.7) and speed. `sledge` (vol .5) and `grounder` (vol .6) are bank entries; the 2026-10-25 removal took them off Battle Beast's M1.

**Player settings**
- Audio-related settings found: **VoiceLines** (on/off) and **Subtitles** (on/off) only. **No music, effects or master volume sliders.**

**Gameplay voice (`HeroVoice200` + `VoiceLines214`)**
- Per-kind rules: Spawn always; Kill 60% chance, 30 s cooldown; Hit 45%, 22 s; Ability1/2 45%, 25 s; Ability3 (Sentry G) always, 15 s; plus a **9 s global gap** between non-Spawn lines.
- Hit triggers on knockdown (KnockdownUntil) or a single loss of 18+ health; ability lines 0.12 s after the cooldown attribute starts; Kill 0.35 s after RoundKOs increments; Spawn after RoundJoinedAt when InMatch.
- Alternate takes: 50/50 coin flip when `_2` exists.
- Own line: 2D Sound in SoundService, **Volume 0.9**, subtitle bottom-right; relayed to others even if the speaker has voice lines off.
- Others' lines: 3D on their character, **InverseTapered Min 12 / Max 110 studs**, Volume 1, **one at a time, nearest first, with a 2.2 s gap** after each.
- Spawn clips preloaded with `ContentProvider:PreloadAsync`. Lines stand down during `Cinematic101Active` and in the lobby.

**Music and ambience**
- Pack reveal uses an APM-licensed "Ode to Joy" track (ID 1836280076) unless an override attribute is set.
- Cutscene beds exist (CinemaAudio264, hero Sound188 modules, SpiderSound197) with SoundGroups for cinema mixes.
- No lobby or match music system was found in the scanned scripts (absence noted, not proven).
- Several older cutscene FX scripts (e.g. BatmanFX118, DarkseidFX119, VaderFX120, SpiderFX122, IsagiFX123) use Roblox's built-in placeholder files `rbxasset://sounds/action_falling.ogg` and `electronicpingshort.wav` as rain, engine, crowd, wind and hum loops.

## What this means for the proposals
| Track proposal | Reality | Priority |
|---|---|---|
| Buses + player sliders ([31](31%20Mix%20bus%20hierarchy%20for%20SMASH.md)) | none for combat; only VoiceLines/Subtitles toggles | high |
| Loudness consistency ([37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)) | own VO fixed 0.9, others 1.0, no per-hero gain | high |
| Pooling and caps ([32](32%20Voice%20limits%20priority%20and%20stealing.md)) | global 30-sound cap, no per-category caps, new instance per sound | medium |
| Variation ([05](05%20Pitch%20and%20volume%20randomization.md)) | +/-4% pitch already; variants depend on cue author | fine; add shuffle bags |
| Rolloff ([41](41%20Distance%20rolloff%20curves%20for%20arenas.md)) | one default 10-160 curve for all combat | medium |
| Voice rules ([45](45%20Bark%20system%20triggers%20cooldowns%20pools.md)) | already strong: cooldowns, global gap, one-at-a-time, nearest-first | keep; add alternation |
| Placeholder loops | built-in action_falling/electronicping used as rain/engine/hum | medium (quality) |
| New API migration ([53](53%20Roblox%20modular%20audio%20graph.md)) | not started | low, deliberate |

## Failure checklist
- [ ] Proposals written as if a bus system or sliders already exist.
- [ ] Changing F.sound globally without testing every hero that calls it.
- [ ] Treating this save as current (newer live changes exist).

## Sources
- Offline save and script sources listed above (read 2026-10-25).
- [Roblox ListenerLocation enum](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/ListenerLocation.yaml): read (value 3 = Camera).

## Evidence limits
Static code reading of a 2026-10-22 save; runtime behaviour, later edits and live server state were not observed.

## Next exercise
Propose (for owner approval) the smallest high-value change: route `F.sound` and voice Sounds into three SoundGroups (Effects, Voice, Music) and add Effects/Music sliders, keeping all current levels as the 100% baseline.

Related: [Index](INDEX.md) · [47 Gameplay voice trigger review](47%20Gameplay%20voice%20trigger%20review.md) · [55 Legacy Sound](55%20Legacy%20Sound%20SoundGroup%20and%20RollOffMode.md) · [Player volume settings and safe defaults](../../Development%20Studies/Audio/Player%20volume%20settings%20and%20safe%20defaults.md)
