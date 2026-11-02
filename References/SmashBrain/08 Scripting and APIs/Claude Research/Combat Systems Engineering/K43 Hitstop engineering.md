---
title: K43 Hitstop engineering
tags: [research, combat, hitstop, networking, presentation]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K43 Hitstop engineering

**Purpose:** where hitstop lives in a networked Roblox brawler: presentation-only freeze on clients, with server timings that already account for it. The animation craft is covered in track A; this note is the engineering contract.

## Mechanism

Hitstop is a very short pause on impact that sells weight; its frames sit outside startup/active/recovery counts. In an offline fighting game both characters and the game clock freeze. Online with an authoritative server and 16 players, freezing the server simulation per hit would stall everyone, so the practical split is:
- **Clients:** freeze the attacker's and victim's animation tracks (`AdjustSpeed(0)` then restore), hold particle emission, add a camera kick; duration 40 to 90 ms depending on hit weight.
- **Server:** do not pause; instead, the move data already includes the hitstop in its recovery and the victim's hitstun, so the attacker's next action and the victim's control return are correct after the client freeze.

Because remote viewers receive the hit cue late, their freeze happens later than the attacker's; that is fine since each client's freeze is local and short. The freeze must never delay a gameplay deadline on the client (HUD, input buffer) because those read server deadlines.

## Luau sketch (client)

```lua
--!strict
local function hitstop(tracks: { AnimationTrack }, duration: number)
	local speeds = {}
	for i, tr in tracks do speeds[i] = tr.Speed; tr:AdjustSpeed(0) end
	task.delay(duration, function()
		for i, tr in tracks do if tr.IsPlaying then tr:AdjustSpeed(speeds[i]) end end
	end)
end
```

Look tracks up live ([K06](K06%20Animation%20under%20server%20authority.md)); if a track was replaced during the freeze, skip it.

## Application to Smash Universe

- Owner direction: fast, punchy combat with short beats (vault note "Hit stop without hidden gameplay locks"). Keep client hitstop short and never server-side.
- Add the hitstop duration to the move data so the cue carries it and the server's recovery numbers are reviewed with it in mind.
- Camera shake follows the trauma model in track A and must respect the readability rules (nothing blocks the screen).

## Failure checklist
- Server `task.wait` inside hit resolution to "pause".
- Client freeze that also freezes the local input buffer or cooldown HUD.
- Freeze applied to every fighter on screen instead of the two involved.
- Track speeds not restored after respawn mid-freeze.

## Sources
- [Infil glossary: Hitstop](https://glossary.infil.net/) (read).
- [AnimationTrack reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) (read Length, markers; AdjustSpeed listed).
- [A05 Hitstop and hit vibration on rigid R6](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) and [EP06 Frame pacing across hitstop and effects](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md) (prior vault work, read headers).

## Evidence limits
Durations are typical ranges, not measured on Smash.

## Next exercise
Record the attacker client at 60 FPS with 0, 50 and 80 ms hitstop on the M1 finisher and review at normal speed with the owner.

Related: [K Combat Systems Engineering](INDEX.md) · [K52 Server timeline drives animation](K52%20Server%20timeline%20drives%20animation.md) · [Hit stop without hidden gameplay locks](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Hit%20stop%20without%20hidden%20gameplay%20locks.md)
