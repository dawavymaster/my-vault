---
title: Scheduling, preload and readiness
tags: [research, audio, roblox, loading, timing]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Scheduling, preload and readiness

**Purpose:** make sure combat sounds are loaded before they're needed and start on time, avoiding the "first hit is silent" problem.

## Mechanism
An audio asset must download and decode before it can play. On Roblox:
- `AudioPlayer.AutoLoad` loads `Asset` as soon as it is assigned; `IsReady` becomes true when loaded and buffered. Under extreme memory pressure Roblox may unload assets, making `IsReady` false again.
- Legacy `Sound.IsLoaded` and the `Loaded` event serve the same role.
- `ContentProvider:PreloadAsync` can preload a list of instances or content (general Roblox API; not re-read this session).
- `AudioPlayer:Play(atTime)` schedules sample-accurately on `SoundService:GetMixerTime()`; `Cancel(actionId)` revokes a pending action.
- `AudioPlayer:GetWaveformAsync(range, samples)` analyses an asset's waveform without playing it.
The 2022 audio privacy announcement warns that scripted events depending on a sound playing will not fire if the sound fails to load because of permissions; a missing asset is silent, not an error players can see.

## Application to Smash Universe
- **Preload per match:** at round start (during the 10 s vote and 15 s countdown, which is free loading time), preload the core combat set plus the sets for heroes present in the server. Late joiners preload on spawn.
- **Hero switching:** when a player picks a hero, preload that hero's signature and voice set.
- **Readiness check before scheduled music:** don't schedule a segment with `Play(atTime)` until its player `IsReady`; otherwise the start may be late.
- **Fallbacks:** if a sound isn't ready at trigger time, skip it (don't play late) for combat; for voice lines, skip and don't show the subtitle.
- **Logging:** in development builds, log any combat sound requested while not ready, with its asset ID; that list is the preload set to fix.
- The existing open issues list many cutscene sounds that are `nil` and play silence; keep those visible in [65 Audio asset license ledger](65%20Audio%20asset%20license%20ledger.md) rather than hidden.

## Failure checklist
- [ ] First M1 of the match silent (not preloaded).
- [ ] Voice subtitle shown while audio failed to load.
- [ ] Late sound played seconds after the event.
- [ ] Preloading every hero's set for every client (memory and bandwidth).
- [ ] Gameplay logic waiting on a sound's Ended event (never fires if load fails).

## Sources
- [Roblox AudioPlayer API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml): read (AutoLoad, IsReady, memory-pressure unload, Play atTime, Cancel, GetWaveformAsync).
- [Roblox DevForum: changes to asset privacy for audio (2022)](https://devforum.roblox.com/t/1701697): read (events won't fire if sounds fail to load).
- Vault: [Cold audio starts and loading priorities](../../Development%20Studies/Audio/Cold%20audio%20starts%20and%20loading%20priorities.md), [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md).

## Evidence limits
PreloadAsync behaviour with AudioPlayer assets was not verified this session.

## Next exercise
In a fresh client, log time-to-IsReady for 20 core combat assets with and without preloading during the countdown.

Related: [Index](INDEX.md) · [11 Audio sync](11%20Audio%20sync%20with%20hitstop%20and%20confirmation.md) · [60 Audio privacy and ownership](60%20Audio%20privacy%20and%20ownership.md) · [53 Roblox modular audio graph](53%20Roblox%20modular%20audio%20graph.md)
