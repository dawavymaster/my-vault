---
title: K38 Input buffering for M1 strings
tags: [research, combat, input, buffering, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K38 Input buffering for M1 strings

**Purpose:** an input buffer that makes M1 strings and post-stun actions come out reliably at any ping, without the "my character did something I pressed long ago" problem.

## Mechanism

A **buffer window** accepts an input slightly before the character can act and performs it on the first possible frame. Smash Bros. is a well-documented example: Brawl buffered for 10 frames at the end of most animations, Ultimate for 9 frames, with a priority order when several inputs are buffered (specials, then shield, attacks, jumps, movement), and Ultimate added **hold buffering** (an input still held when the window opens counts). The same wiki notes the downside: buffered inputs resolve in a changed situation (a jab near a ledge becomes an aerial), and unintended buffered actions are much more common online because of delay.

Implementation guidance from practitioners: store presses with timestamps in a small queue, drop entries older than the window, and consume the first matching entry when the character becomes free; a single boolean is a one-slot buffer that loses inputs.

**Where to buffer:** on the client, so the intent is sent the moment it is legal according to replicated deadlines, and also a little on the server, so an intent that arrives a few ms early (because the client's clock estimate is slightly ahead) waits instead of being rejected.

## Luau sketch

```lua
--!strict
-- Server: accept an M1 intent that arrives up to EARLY seconds before recovery ends, and run it then.
local EARLY = 0.12 -- about 7 frames at 60 FPS; tune between 0.08 and 0.15

local queued: { [Model]: { at: number, seq: number }? } = {}

local function onM1(char: Model, seq: number, now: number, freeAt: number)
	if now >= freeAt then return startM1(char, seq) end
	if freeAt - now <= EARLY then
		queued[char] = { at = freeAt, seq = seq } -- newest press replaces older one
		task.delay(freeAt - now, function()
			local q = queued[char]
			if q and q.seq == seq then queued[char] = nil; startM1(char, seq) end
		end)
	end -- else: too early, drop (prevents long-ago presses from firing)
end
```

The client keeps its own queue with the same window, measured with `os.clock()`, and sends when the replicated deadline (`GetServerTimeNow()`) passes.

## Application to Smash Universe

- The export spaces punches 0.37 s apart and silently rejects early presses. At 4G or 3G, a player mashing on rhythm loses hits because their press reaches the server just before `nextPunch`. A 0.1 s server buffer fixes that without changing the string's real speed.
- Do **not** buffer through the 1.1 s post-string pause: presses during it should be discarded so players do not start a new string they did not intend.
- Do not buffer abilities through hitstun by default (owner wants control to return fast, not abilities to fire on their own); buffer only Block and Q dash out of stun if testing shows it helps.

## Failure checklist
- Buffer window longer than about 0.2 s (actions fire long after intent).
- Buffer across a state the player did not expect (post-string pause, death, cinematic).
- Several buffered inputs all executing in sequence.
- Server buffer without a sequence check (an old queued punch fires after a newer one).

## Sources
- [SmashWiki: Buffer](https://www.ssbwiki.com/Buffer) (read: windows per game, priority, hold buffering, online downsides).
- [Infil glossary: Buffer Window](https://glossary.infil.net/) (read).
- [CritPoints: How to code fighting game motion inputs](https://critpoints.net/2025/02/05/how-to-code-fighting-game-motion-inputs/) (read; input history and per-step windows).
- Search-result summaries of a GameMaker buffer-bug post and a Godot forum thread (leads; not opened).

## Evidence limits
Window values untested on Roblox.

## Next exercise
Under the 4G preset, record 20 mashed strings with and without the 0.12 s server buffer and count dropped M1s.

Related: [K Combat Systems Engineering](INDEX.md) · [K39 Cancel windows and action priority](K39%20Cancel%20windows%20and%20action%20priority.md) · [Input buffering and unintended commitments](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Input%20buffering%20and%20unintended%20commitments.md)
