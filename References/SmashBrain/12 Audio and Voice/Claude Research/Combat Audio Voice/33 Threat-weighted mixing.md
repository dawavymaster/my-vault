---
title: Threat-weighted mixing
tags: [research, audio, mix, threat, readability]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Threat-weighted mixing

**Purpose:** make the sounds that matter to *this* player louder in *this* player's mix, so a crowded free-for-all stays readable.

## Mechanism
Overwatch gave every other player an "importance" value. The first version was based on how big the player appeared on screen; it was refined so that an enemy aiming at you earned more threat points than a nearer enemy who ignored you, and a path-length measure (how far an enemy must actually travel to reach you) made enemies behind walls more muffled and approaching enemies clearer. The mix followed Walter Murch's idea of "dense clarity": many sounds, but only a few in focus at a time.

God of War Ragnarok did the same in single-player: attacks targeting the player come into focus, other threats are deprioritised; the player is top priority, companions lower.

## Application to Smash Universe
Each client scores every other nearby player 0-1 each ~0.2 s:
- +0.4 if that player's current move targets or faces this player (from replicated move start and facing within ~30 degrees),
- +0.3 by closeness (1 at 0 studs, 0 at ~60 studs),
- +0.2 if that player recently hit this player (decays over ~3 s),
- +0.1 if that player is in a G activation.

Map score to gain on that player's sounds in *this* client's mix: score 0 -> -6 dB, score 1 -> +2 dB (smoothed with ~150 ms attack, ~600 ms release). Apply on the attacker's emitter rig via a per-attacker AudioFader before the emitter, or by scaling AudioPlayer.Volume.

Rules:
- Threat bus sounds (telegraphs) get the boost first.
- Never boost above the limiter's comfortable range; the goal is relative focus.
- Spectators (dead) hear a flatter mix.
- Keep the score local; never replicate it.

## Failure checklist
- [ ] Threat weighting so strong that unrelated nearby fights vanish entirely (lost awareness).
- [ ] Gain changes pump audibly (no smoothing).
- [ ] Score computed on the server and sent to clients.
- [ ] Your own sounds included in the weighting (they're already prioritised).
- [ ] Facing check uses the camera, not the character.

## Sources
- [PCGamesN: Overwatch GDC talk](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support): read via fetch summary (threat points, screen size, path length).
- Overwatch Wwise write-up (Audiokinetic blog): search-result summary only (Murch "dense clarity, clear density" inspiration, HDR tried first); fetch blocked.
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary.

## Evidence limits
Weights and gain range are proposals; Overwatch's actual values were in a video not accessed.

## Next exercise
Prototype the score with debug text above each bot showing its score; play a 4-bot fight and check whether the scores match who you feel is the threat.

Related: [Index](INDEX.md) · [34 HDR audio](34%20HDR%20audio%20and%20a%20Roblox%20approximation.md) · [21 Threat telegraph cues](21%20Threat%20telegraph%20cues.md) · [Combat cue priority and masking](../../Development%20Studies/Audio/Combat%20cue%20priority%20and%20masking.md)
