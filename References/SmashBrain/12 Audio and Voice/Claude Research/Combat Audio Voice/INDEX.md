---
title: "Track M: Combat audio, SFX and voice direction"
tags: [index, research, audio, campaign]
date: 2026-10-25
---

# Track M: Combat audio, SFX and voice direction

Wave 2 of the [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md). 76 notes on how SMASH should sound: impacts, whooshes, charge-ups, ultimates, UI, music, mix and loudness, voice direction and subtitles, the Roblox audio APIs, permissions and upload rules, licensing, and AI tools. It includes two pieces of real evidence: the measured loudness of 290 local voice files, and a static audit of the game's audio code from the latest offline save. Everything else is researched guidance, not tested implementation.

**Read first:** [70 Current SMASH audio engine audit](70%20Current%20SMASH%20audio%20engine%20audit.md), [37 Measured loudness of SMASH voice files](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md), [C1 Combat mix checklist](C1%20Combat%20mix%20checklist.md), [R1 Recipes per move tier](R1%20Recipes%20per%20move%20tier.md), [P1 Claude audio prompt pack](P1%20Claude%20audio%20prompt%20pack.md).

Related: [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Audio production studies](../../Development%20Studies/Audio/INDEX.md) · [Audio Design Specialist](../../../14%20Studio%20Production/Agents/Audio%20Design%20Specialist.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Deliverables
- [R1 Recipes per move tier](R1%20Recipes%20per%20move%20tier.md): when building any move's sound; one recipe for each SMASH move template.
- [R2 Hero sound identity template](R2%20Hero%20sound%20identity%20template.md): before making any hero's sounds.
- [R3 Hero identity worked examples](R3%20Hero%20identity%20worked%20examples.md): Batman, Superman, Spider-Man, Green Lantern, Battle Beast and Naruto, filled in.
- [C1 Combat mix checklist](C1%20Combat%20mix%20checklist.md): before calling any audio change done.
- [P1 Claude audio prompt pack](P1%20Claude%20audio%20prompt%20pack.md): when briefing Claude or a helper on audio work.
- [S1 Source ledger and gaps](S1%20Source%20ledger%20and%20gaps.md): to check how strong a claim's evidence is.

## Evidence about SMASH
- [70 Current SMASH audio engine audit](70%20Current%20SMASH%20audio%20engine%20audit.md): what the code really does (legacy Sounds, no buses or sliders, voice rules, placeholder loops).
- [37 Measured loudness of SMASH voice files](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md): the 21 LU spread between voice files, and the gain fix.
- [47 Gameplay voice trigger review](47%20Gameplay%20voice%20trigger%20review.md): the voice system checked against this research.
- [39 Annoyance audit and the Battle Beast lesson](39%20Annoyance%20audit%20and%20the%20Battle%20Beast%20lesson.md): when a sound feels obnoxious.

## Impacts and hits
- [01 Combat audio as gameplay information](01%20Combat%20audio%20as%20gameplay%20information.md): the rule that every sound has a job.
- [02 Impact anatomy - transient, body, tail](02%20Impact%20anatomy%20transient%20body%20tail.md): when a hit feels weak, late or muddy.
- [03 Weight tiers matched to hitstop](03%20Weight%20tiers%20matched%20to%20hitstop.md): choosing T0 to T3 for a hit.
- [04 Outcome vocabulary - hit, whiff, block, parry](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md): making outcomes sound distinct.
- [05 Pitch and volume randomization](05%20Pitch%20and%20volume%20randomization.md): safe variation ranges by category.
- [06 Shuffle selection and anti-repeat](06%20Shuffle%20selection%20and%20anti-repeat.md): picking variants without repeats.
- [07 M1 string escalation without fatigue](07%20M1%20string%20escalation%20without%20fatigue.md): sound design for a 4-hit string.
- [08 Speed heroes versus heavy heroes](08%20Speed%20heroes%20versus%20heavy%20heroes.md): how body type changes sound.
- [09 Target material response families](09%20Target%20material%20response%20families.md): armour, monster and energy victims.
- [10 Shared core plus hero sweeteners](10%20Shared%20core%20plus%20hero%20sweeteners.md): giving 40+ heroes identity on a budget.
- [11 Audio sync with hitstop and confirmation](11%20Audio%20sync%20with%20hitstop%20and%20confirmation.md): predicted vs confirmed sounds and timing.
- [12 Silence and the pre-impact gap](12%20Silence%20and%20the%20pre-impact%20gap.md): making big hits land harder without extra loudness.
- [13 Choke and cut-off rules](13%20Choke%20and%20cut-off%20rules.md): stopping tails and loops from piling up.

## Whooshes, abilities and ultimates
- [14 Whoosh design for swings and dashes](14%20Whoosh%20design%20for%20swings%20and%20dashes.md): swings, spins, dashes, fly-bys.
- [15 Charge-up loops and releases](15%20Charge-up%20loops%20and%20releases.md): held charges with start/loop/release.
- [16 Projectiles, beams and travel loops](16%20Projectiles%20beams%20and%20travel%20loops.md): ranged attacks and emitter placement.
- [17 Grab and throw audio](17%20Grab%20and%20throw%20audio.md): reach, catch, hold, throw.
- [18 Traversal, flight and glide audio](18%20Traversal%20flight%20and%20glide%20audio.md): footsteps, landings, flight, Batman's glide.
- [19 G ultimate audio arc](19%20G%20ultimate%20audio%20arc.md): structuring a G from activation to handback.
- [20 Ultimate announcements for allies and victims](20%20Ultimate%20announcements%20for%20allies%20and%20victims.md): who hears which activation cue.
- [21 Threat telegraph cues](21%20Threat%20telegraph%20cues.md): warning families and lead times.
- [22 Status and buff loops](22%20Status%20and%20buff%20loops.md): buffs, stuns and glows without drones.
- [66 Anime SFX conventions](66%20Anime%20SFX%20conventions.md): power-ups, teleports, shouted techniques (weakest-sourced note).
- [67 Superhero power sound archetypes](67%20Superhero%20power%20sound%20archetypes.md): source materials per power type.

## UI and music
- [23 UI sound family and pitch grammar](23%20UI%20sound%20family%20and%20pitch%20grammar.md): an Inked Steel UI sound set.
- [24 UI sound levels, durations and tactility](24%20UI%20sound%20levels%20durations%20and%20tactility.md): production numbers for UI cues.
- [25 Reward and shop sounds without manipulation](25%20Reward%20and%20shop%20sounds%20without%20manipulation.md): honest pack-reveal audio.
- [26 Lobby music and loop craft](26%20Lobby%20music%20and%20loop%20craft.md): long-session loops.
- [27 Combat music with vertical layers](27%20Combat%20music%20with%20vertical%20layers.md): intensity stems on Roblox.
- [28 Horizontal resequencing and stingers on Roblox](28%20Horizontal%20resequencing%20and%20stingers%20on%20Roblox.md): bar-accurate section changes with Play(atTime).
- [29 Round flow music states](29%20Round%20flow%20music%20states.md): lobby, vote, countdown, match, result.
- [30 Music ducking for big moments](30%20Music%20ducking%20for%20big%20moments.md): duck depths and owned requests.

## Mix and loudness
- [31 Mix bus hierarchy for SMASH](31%20Mix%20bus%20hierarchy%20for%20SMASH.md): a proposed bus tree and player sliders.
- [32 Voice limits, priority and stealing](32%20Voice%20limits%20priority%20and%20stealing.md): concurrency caps per category.
- [33 Threat-weighted mixing](33%20Threat-weighted%20mixing.md): making the sounds that threaten you louder.
- [34 HDR audio and a Roblox approximation](34%20HDR%20audio%20and%20a%20Roblox%20approximation.md): auto-ducking by event loudness.
- [35 Sidechain ducking with AudioCompressor](35%20Sidechain%20ducking%20with%20AudioCompressor.md): wiring a sidechain in Roblox.
- [36 Loudness targets for a Roblox fighter](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md): LUFS and true-peak targets.
- [38 Loudness range across devices](38%20Loudness%20range%20across%20devices.md): dynamic range and a night mode.
- [40 Phone speaker and mono checks](40%20Phone%20speaker%20and%20mono%20checks.md): making sounds survive phones.
- [41 Distance rolloff curves for arenas](41%20Distance%20rolloff%20curves%20for%20arenas.md): falloff per category.
- [42 Self versus others perspective](42%20Self%20versus%20others%20perspective.md): how your own actions sound vs others'.
- [43 Map acoustics, reverb and occlusion](43%20Map%20acoustics%20reverb%20and%20occlusion.md): reverb per arena and acoustic simulation.

## Voice and subtitles
- [44 Voice line direction for heroes](44%20Voice%20line%20direction%20for%20heroes.md): writing and directing gameplay lines.
- [45 Bark system - triggers, cooldowns, pools](45%20Bark%20system%20triggers%20cooldowns%20pools.md): when lines play (actual values included).
- [46 Effort vocal sets for R6 fighters](46%20Effort%20vocal%20sets%20for%20R6%20fighters.md): grunts, pain and KO vocals.
- [48 Subtitles for voice lines](48%20Subtitles%20for%20voice%20lines.md): owner style and readability (with line-length counts).
- [49 Captions for important sounds](49%20Captions%20for%20important%20sounds.md): visual equivalents for critical cues.
- [50 Moderation-safe line writing](50%20Moderation-safe%20line%20writing.md): avoiding moderation trouble (with a word scan).
- [51 Voice processing for character types](51%20Voice%20processing%20for%20character%20types.md): robots, symbiotes, giants, radios.
- [52 Text-to-speech and speech-to-text limits](52%20Text-to-speech%20and%20speech-to-text%20limits.md): what Roblox TTS is good for.

## Roblox audio APIs and platform rules
- [53 Roblox modular audio graph](53%20Roblox%20modular%20audio%20graph.md): AudioPlayer, Emitter, Listener, Wire.
- [54 Roblox audio effects reference for combat](54%20Roblox%20audio%20effects%20reference%20for%20combat.md): every effect with a SMASH use.
- [55 Legacy Sound, SoundGroup and RollOffMode](55%20Legacy%20Sound%20SoundGroup%20and%20RollOffMode.md): the API SMASH uses now.
- [56 Scheduling, preload and readiness](56%20Scheduling%20preload%20and%20readiness.md): avoiding silent first hits.
- [57 Interaction groups and cutscene routing](57%20Interaction%20groups%20and%20cutscene%20routing.md): who hears cutscene audio.
- [58 AudioAnalyzer and GetWaveformAsync as meters](58%20AudioAnalyzer%20and%20GetWaveformAsync%20as%20meters.md): measuring in Studio.
- [59 Audio upload formats, limits and quotas](59%20Audio%20upload%20formats%20limits%20and%20quotas.md): upload rules.
- [60 Audio privacy and ownership](60%20Audio%20privacy%20and%20ownership.md): why sounds go silent in live servers.

## Legal, sourcing and AI
- [61 Signature sounds legal caution](61%20Signature%20sounds%20legal%20caution.md): evoking franchise sounds safely.
- [62 AI voice cloning risk review](62%20AI%20voice%20cloning%20risk%20review.md): ElevenLabs policy risks for the owner to weigh.
- [63 Free and licensed SFX sources](63%20Free%20and%20licensed%20SFX%20sources.md): Creator Store, Sonniss, Freesound, ElevenLabs.
- [64 AI SFX generators and licenses](64%20AI%20SFX%20generators%20and%20licenses.md): which AI outputs a monetised game can use.
- [65 Audio asset license ledger](65%20Audio%20asset%20license%20ledger.md): the per-asset record template.

## Background
- [68 Shipped game audio case studies](68%20Shipped%20game%20audio%20case%20studies.md): Overwatch, God of War, MK1, Spider-Man, Doom, SF6.
- [69 Audio design document for SMASH](69%20Audio%20design%20document%20for%20SMASH.md): proposed pillars and a feature-document format.

## Limits
- 15 web searches (the shared cap); after that, only link-following, official doc trees and local files.
- No video, game footage or SMASH build was listened to. All craft claims rest on text, apart from the loudness measurements and the code audit.
- No Studio, Blender, uploads, downloads, installs or purchases.
