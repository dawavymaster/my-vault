---
title: Audio sync with hitstop and confirmation
tags: [research, audio, networking, hitstop, timing, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Audio sync with hitstop and confirmation

**Purpose:** decide *when* each combat sound starts on each client, so swings feel instant, hits are never falsely confirmed and the sound lines up with the freeze.

## Mechanism
Networked fighters split a move's audio into a predicted part and a confirmed part:
- **Predicted (attacker's client, immediately):** the whoosh, the attacker's effort vocal, cloth. These describe what the attacker *did*, which the attacker's client knows for certain.
- **Confirmed (after the server decides):** impact, block, parry, victim vocal. These describe the *outcome*, which only the server knows.

If the impact is predicted and the server then rejects the hit, the player heard a lie; that is worse than a few tens of milliseconds of delay. The existing vault note on predicted contact makes the same point for visuals.

Roblox's new audio API adds a precise tool: `AudioPlayer:Play(atTime)` and `:Stop(atTime)` accept a time on `SoundService:GetMixerTime()`, the audio engine's own clock, giving sample-accurate, frame-rate-independent starts. `Play` returns an action id that `AudioPlayer:Cancel(id)` can revoke if it has not happened yet. This allows "schedule the impact for the hitstop's first frame, cancel if the hit is rejected".

## Application to Smash Universe
Per-move timeline (attacker's client):
1. Input frame: start whoosh and effort immediately (local, 2D for self).
2. Server confirms contact (Hit remote): on every client, start the impact at once; if the client knows the freeze start time, schedule with `Play(GetMixerTime() + offset)` so the transient lands on the first frozen frame.
3. During the freeze: transient + body play; animation is held (Track A `AdjustSpeed(0)`).
4. Freeze release: the tail continues; no new audio event is needed.

Rules:
- Never start an impact from a hitbox touch on the client alone.
- The *victim's* client plays the impact when the confirmation arrives, from the attacker's position.
- If confirmation takes longer than ~150 ms (bad ping), skip the transient and play only body+tail, or skip entirely; a very late "click" reads as a bug.
- Hitstop never pauses audio. Sounds keep playing through the freeze (presentation-only freeze, per Track A).
- AudioPlayer `Play` from a server script replicates to clients; for combat, trigger on clients from the confirmed remote instead, so each client controls variant choice and timing.

## Failure checklist
- [ ] Impact plays on whiff because the client predicted contact.
- [ ] Impact plays twice (prediction and confirmation both fire it). See [Routing ownership and duplicate playback](../../Development%20Studies/Audio/Routing%20ownership%20and%20duplicate%20playback.md).
- [ ] Whoosh waits for the server (moves feel laggy).
- [ ] Audio is paused or slowed during hitstop.
- [ ] Very late impacts played at full transient.

## Sources
- [Roblox AudioPlayer API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml): read (Play/Stop atTime against GetMixerTime, Cancel with action id, replicates from server).
- [Roblox SoundService API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/SoundService.yaml): read (GetMixerTime).
- Vault: [Confirmed hits versus predicted contact](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Confirmed%20hits%20versus%20predicted%20contact.md), [Audio event timing and visual contact](../../Development%20Studies/Audio/Audio%20event%20timing%20and%20visual%20contact.md), [A05 Hitstop](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md).

## Evidence limits
The 150 ms cut-off is a proposal. `Play(atTime)` behaviour was read from the API reference, not tested in Studio.

## Next exercise
In an offline two-client test, log the frame of Hit-remote arrival, the AudioPlayer start (GetMixerTime) and the first frozen frame. Measure the gap at 0, 100 and 200 ms simulated latency.

Related: [Index](INDEX.md) · [56 Scheduling preload and readiness](56%20Scheduling%20preload%20and%20readiness.md) · [03 Weight tiers](03%20Weight%20tiers%20matched%20to%20hitstop.md) · [42 Self versus others](42%20Self%20versus%20others%20perspective.md)
