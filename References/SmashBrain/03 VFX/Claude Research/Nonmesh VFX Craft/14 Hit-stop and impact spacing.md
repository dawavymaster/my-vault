---
title: Hit-stop and impact spacing
tags: [vfx, combat-feel, hit-stop, timing, fighting-games]
date: 2026-10-25
---
# Hit-stop and impact spacing

## Purpose
Coordinate VFX with hit-stop (hit freeze) and multi-hit spacing so impacts register as separate, weighty events.

## Mechanism (own words)
- **Hit-stop:** a brief freeze of attacker and target when a hit connects. In fighting games, only the involved objects freeze while the stage keeps moving (Dustloop).
- A practitioner post reports common freezes of about 9, 11 and 13 frames for light, medium and heavy attacks in classic 2D fighters (at 60 fps: 0.15, 0.18, 0.22 s).
- Sakurai notes Street Fighter and Guilty Gear freeze noticeably on every hit, while Tekken and Virtua Fighter use little.
- Game Developer adds:
  - freeze on the most representative pose;
  - heavy weapons sometimes skip the freeze so the swing reads as cutting through;
  - at 30 fps, impacts under about 8 frames apart blur together and under about 5 read as one hit;
  - effects can separate hits 2-4 frames apart.
- Fighting-game VFX must match damage timing exactly (VFX Apprentice).

Battlegrounds-style Roblox games are faster and networked, so SMASH should use **shorter** freezes than 2D fighters and apply them locally.

## Roblox recipe
**Proposed SMASH hit-stop (client-side, attacker and victim rigs only):**
| Hit | Freeze | VFX during freeze |
|---|---|---|
| M1 1-3 | 0.04-0.05 s | core spark plays with TimeScale 1 (it pops during the freeze) |
| M1 finisher | 0.07 s | core + small ring |
| Heavy / haymaker | 0.10-0.12 s | core frozen at peak (TimeScale 0), released with the ring |
| Ultimate contact | 0.15-0.25 s | full punctuation ([note 09](09%20Anime%20impact%20frames%20and%20screen%20punctuation.md)) |

**Implementation sketch (client):**
```lua
-- freeze only the involved tracks and the hit effect; never the whole game
local function hitStop(tracks, emitters, dur)
	for _, t in tracks do t:AdjustSpeed(0) end
	for _, e in emitters do e.TimeScale = 0 end
	task.delay(dur, function()
		for _, t in tracks do t:AdjustSpeed(1) end
		for _, e in emitters do e.TimeScale = 1 end
	end)
end
```
Restore the original speeds rather than 1 if the tracks were authored at another speed. Make sure a cancel path restores them too.

**Multi-hit spacing:** for rapid combos (Flash punches), keep at least 0.07 s (4 frames at 60 fps) between distinct impact sparks. Faster than that, merge into one sustained flurry effect with a final distinct burst.

## Failure checklist
- A global time-scale freeze that halts UI and audio.
- Freeze length differing between attacker and victim clients by more than a frame (desync feel).
- VFX spawned after the freeze ends, so the hit flashes late.
- Sparks for hits under 0.07 s apart that blur into noise.
- Hit-stop adding to stun beyond approved values (G-only control denial and current M1 limits stay unchanged).

## Sources
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): read; freeze use, spacing numbers.
- [VFX Apprentice timing](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx): read; damage-timing match.
- Search-result summaries only: Dustloop BBTag "Esoterica" (only involved objects freeze), [Sonic Hurricane impact freeze post](https://sonichurricane.com/?p=1043) (9/11/13 frames), [Source Gaming on Sakurai's hitstop column](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/).
- Roblox ParticleEmitter.TimeScale (0-1, 0 freezes), local reference import.

## Evidence limits
The 9/11/13 figures are practitioner claims from a search snippet. SMASH durations are proposals and need playtesting with network latency. Gameplay timing changes need owner approval; this note doesn't authorize them.

## Next test
In a private test place, A/B M1 freeze at 0.0 / 0.04 / 0.07 s with the same VFX and ask the owner which feels best.

Related: [Track index](INDEX.md) · [Punch impact recipe](29%20Recipe%20punch%20impact.md) · [Anime impact frames](09%20Anime%20impact%20frames%20and%20screen%20punctuation.md)
