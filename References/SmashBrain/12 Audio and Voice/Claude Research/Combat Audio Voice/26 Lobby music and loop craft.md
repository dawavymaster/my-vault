---
title: Lobby music and loop craft
tags: [research, audio, music, lobby, loops]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Lobby music and loop craft

**Purpose:** choose and loop lobby music (Hall of Justice lobby, hero select, shop) so it sets identity, survives long sessions and doesn't irritate.

## Mechanism
Lobby music is heard longest and attended to least. Two failure modes: it becomes invisible (static, no effect) or grating (an obvious loop point or a hooky melody heard 40 times). Interactive-music practice stretches a little material across many hours: Audiokinetic notes that one hour of composed music lasting thirty hours of play is not unusual, achieved by playing sections in varied order or recombining stems.

Loop craft basics:
- Loop on a musical boundary (end of a bar or phrase), with the tail of the last bar crossfaded into the start, so there is no click or rhythmic hiccup.
- Longer loops fatigue less: 2-4 minutes for a lobby rather than 30 seconds.
- Keep the busiest melody out of the lobby or let it appear only sometimes; pads, rhythm and texture survive repetition better.
- Lower the music under menus and voice (lobby music should sit well under UI and VO).

## Application to Smash Universe
- **Hall of Justice lobby (work queue item):** a heroic but restrained bed: brass/strings motif stated rarely, mostly rhythmic and harmonic texture; loops of 2-4 min. Variation via 2-3 sections played in shuffled order using `PlaybackRegion` on one long file, or separate files scheduled back-to-back with `Play(atTime)` ([28](28%20Horizontal%20resequencing%20and%20stingers%20on%20Roblox.md)).
- **Round countdown and map vote (15 s + 10 s):** handled as music states ([29](29%20Round%20flow%20music%20states.md)), not separate tracks that hard-cut.
- **Memory:** a decoded 4-stem, 1-minute stereo loop at 44.1 kHz costs about 40 MB in a web-audio context (practitioner figure); Roblox streams and transcodes differently, but long music files still cost memory and load time. Prefer one stereo lobby file or two stems over many stems.
- **Source and licence:** Roblox's licensed catalog (APM, Monstercat, Pro Sound Effects, Nettwerk, Position Music partners, per the 2022 announcement) or commissioned/owned music. Never a copyrighted film or anime theme ([61 Signature sounds legal caution](61%20Signature%20sounds%20legal%20caution.md)).

## Failure checklist
- [ ] Audible click or rhythmic hiccup at the loop point.
- [ ] A 30-second loop with a strong melody (grating within minutes).
- [ ] Lobby music louder than UI and VO.
- [ ] Music hard-cuts when entering a match.
- [ ] Copyrighted franchise theme uploaded.

## Sources
- [Wwise Help: Understanding interactive music](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=understanding_interactive_music): read (one hour of music for thirty hours of play; varied order).
- [abratabia: Dynamic game music](https://abratabia.com/web-game-audio/dynamic-game-music.php): read via fetch summary (memory figure, segment lengths).
- [Roblox DevForum: Upcoming changes to asset privacy for audio (2022)](https://devforum.roblox.com/t/1701697): read (licensed catalog partners).

## Evidence limits
The memory figure is from a web-audio context, not Roblox. Loop lengths are proposals.

## Next exercise
Pick a candidate lobby track; play it for 20 minutes while doing menu tasks and note the first moment it becomes annoying. That time is the loop's real lifespan.

Related: [Index](INDEX.md) · [27 Combat music](27%20Combat%20music%20with%20vertical%20layers.md) · [29 Round flow music states](29%20Round%20flow%20music%20states.md) · [Music state transitions and recovery](../../Development%20Studies/Audio/Music%20state%20transitions%20and%20recovery.md)
